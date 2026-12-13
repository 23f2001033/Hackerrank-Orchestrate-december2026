"""One chat interface for Groq, Gemini and OpenAI, with a response cache, a usage log and pacing.

All three providers are called through their OpenAI-compatible chat-completions endpoints, so
tool calling and message formats are the same everywhere. Every call (cached or not) is written
to the usage log so `usage_report.md` can be built from the run that produced `output.csv`.
"""
from __future__ import annotations

import hashlib
import json
import os
import threading
import time
from collections import deque
from dataclasses import dataclass, field
from pathlib import Path

import requests

from .config import CACHE_DIR, load_env

load_env()

PROVIDERS = {
    "groq": {"base": "https://api.groq.com/openai/v1", "key": "GROQ_API_KEY"},
    "gemini": {"base": "https://generativelanguage.googleapis.com/v1beta/openai", "key": "GEMINI_API_KEY"},
    "openai": {"base": "https://api.openai.com/v1", "key": "OPENAI_API_KEY"},
}

# Published free-tier limits (Groq docs, checked 2026-12-13). Gemini free-tier limits are not
# published; conservative defaults are used and can be overridden with LLM_PACE_<PROVIDER>.
DEFAULT_PACE = {
    "groq": {"rpm": 28, "tpm": 7600, "max_request_tokens": 8000},
    "gemini": {"rpm": 10, "tpm": 200000, "max_request_tokens": 900000},
    "openai": {"rpm": 400, "tpm": 180000, "max_request_tokens": 120000},
}

# USD per 1M tokens: (input, cached input, output). Standard tier, short context, from the official
# OpenAI pricing page (checked 2026-12-13). Free-tier Groq and Gemini calls cost 0.
PRICES: dict[str, tuple[float, float, float]] = {
    "openai:gpt-6-luna": (0.10, 0.01, 0.50),
    "openai:gpt-5.4-nano": (0.20, 0.02, 1.25),
    "openai:gpt-6.1-terra": (1.00, 0.05, 5.00),
}
SPEND_LEDGER = CACHE_DIR / "spend_ledger.jsonl"


def call_cost(spec: str, usage: dict) -> float:
    price = PRICES.get(spec)
    if not price:
        return 0.0
    cached = usage.get("cached_input_tokens", 0) or 0
    fresh = max(0, (usage.get("input_tokens", 0) or 0) - cached)
    return (fresh * price[0] + cached * price[1] + (usage.get("output_tokens", 0) or 0) * price[2]) / 1e6


class SpendGuard:
    """Hard stop on paid spend, shared by every run: the ledger survives restarts."""

    def __init__(self, cap_usd: float | None = None):
        self.cap = float(cap_usd if cap_usd is not None else os.environ.get("LLM_SPEND_CAP_USD", "4.50"))
        self.lock = threading.Lock()
        self.total = 0.0
        if SPEND_LEDGER.is_file():
            for line in SPEND_LEDGER.read_text(encoding="utf-8").splitlines():
                try:
                    self.total += json.loads(line)["usd"]
                except (ValueError, KeyError):
                    pass

    def check(self, spec: str) -> None:
        if spec in PRICES and self.total >= self.cap:
            raise LLMError(f"spend cap reached: ${self.total:.4f} of ${self.cap:.2f}")

    def add(self, spec: str, usd: float, meta: dict | None) -> None:
        if usd <= 0:
            return
        with self.lock:
            self.total += usd
            SPEND_LEDGER.parent.mkdir(parents=True, exist_ok=True)
            with SPEND_LEDGER.open("a", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps({"ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "model": spec,
                                    "usd": round(usd, 6), **(meta or {})}) + "\n")


class LLMError(RuntimeError):
    pass


@dataclass
class ModelSpec:
    provider: str
    model: str

    @classmethod
    def parse(cls, spec: str) -> "ModelSpec":
        provider, _, model = spec.partition(":")
        if provider not in PROVIDERS or not model:
            raise ValueError(f"model spec must look like 'groq:openai/gpt-oss-120b', got {spec!r}")
        return cls(provider, model)

    def __str__(self) -> str:
        return f"{self.provider}:{self.model}"


class Pacer:
    """Sliding one-minute window on requests and estimated tokens, per provider+model."""

    def __init__(self, rpm: int, tpm: int):
        self.rpm, self.tpm = rpm, tpm
        self.events: deque[tuple[float, int]] = deque()
        self.lock = threading.Lock()

    def wait(self, tokens: int) -> None:
        while True:
            with self.lock:
                now = time.time()
                while self.events and now - self.events[0][0] > 60:
                    self.events.popleft()
                used = sum(t for _, t in self.events)
                if len(self.events) < self.rpm and used + tokens <= self.tpm:
                    self.events.append((now, tokens))
                    return
                sleep = max(0.5, 60 - (now - self.events[0][0])) if self.events else 1
            time.sleep(min(sleep, 5))

    def correct(self, estimated: int, actual: int) -> None:
        with self.lock:
            for i in range(len(self.events) - 1, -1, -1):
                ts, tok = self.events[i]
                if tok == estimated:
                    self.events[i] = (ts, actual)
                    break


def estimate_tokens(payload: dict) -> int:
    return int(len(json.dumps(payload, ensure_ascii=False)) / 3.6) + int(payload.get("max_tokens") or 0)


@dataclass
class UsageLog:
    path: Path
    run_id: str
    lock: threading.Lock = field(default_factory=threading.Lock)

    def write(self, record: dict) -> None:
        record = {"run_id": self.run_id, **record}
        with self.lock:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open("a", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps(record, ensure_ascii=False) + "\n")


class LLMClient:
    def __init__(self, usage: UsageLog | None = None, cache_dir: Path = CACHE_DIR / "llm",
                 use_cache: bool = True, max_retries: int = 8):
        self.usage, self.cache_dir, self.use_cache, self.max_retries = usage, cache_dir, use_cache, max_retries
        self.pacers: dict[str, Pacer] = {}
        self.session = requests.Session()
        self.spend = SpendGuard()

    def _pacer(self, spec: ModelSpec) -> Pacer:
        key = str(spec)
        if key not in self.pacers:
            pace = dict(DEFAULT_PACE[spec.provider])
            override = os.environ.get(f"LLM_PACE_{spec.provider.upper()}")  # e.g. "rpm=15,tpm=250000"
            if override:
                for part in override.split(","):
                    k, _, v = part.partition("=")
                    pace[k.strip()] = int(v)
            self.pacers[key] = Pacer(pace["rpm"], pace["tpm"])
        return self.pacers[key]

    def chat(self, model: str | ModelSpec, messages: list[dict], *, tools: list[dict] | None = None,
             tool_choice: str | dict | None = None, temperature: float | None = 0, max_tokens: int = 4000,
             response_format: dict | None = None, reasoning_effort: str | None = None,
             meta: dict | None = None) -> dict:
        """Return {"message": assistant message dict (chat format), "usage": {...}, "cached": bool}.

        OpenAI models are called through the Responses API (it allows reasoning together with function
        tools); Groq and Gemini through chat completions. Callers always see chat-format messages.
        """
        spec = model if isinstance(model, ModelSpec) else ModelSpec.parse(model)
        use_responses = spec.provider == "openai"
        if use_responses:
            payload = _responses_payload(spec.model, messages, tools, max_tokens, reasoning_effort, response_format)
            path = "/responses"
        else:
            payload = {"model": spec.model, "messages": messages, "max_tokens": max_tokens}
            if temperature is not None:
                payload["temperature"] = temperature
            if tools:
                payload["tools"] = tools
                if tool_choice:
                    payload["tool_choice"] = tool_choice
            if response_format:
                payload["response_format"] = response_format
            if reasoning_effort:
                payload["reasoning_effort"] = reasoning_effort
            path = "/chat/completions"

        key = hashlib.sha256(json.dumps({"p": spec.provider, "path": path, **payload}, sort_keys=True,
                                        ensure_ascii=False).encode("utf-8")).hexdigest()
        cpath = self.cache_dir / key[:2] / f"{key}.json"
        if self.use_cache and cpath.is_file():
            data = json.loads(cpath.read_text(encoding="utf-8"))
            self._log(spec, data["usage"], data.get("latency_s", 0), True, meta, key)
            return {"message": data["message"], "usage": data["usage"], "cached": True}

        self.spend.check(str(spec))
        est = estimate_tokens({**payload, "max_tokens": max_tokens})
        limit = DEFAULT_PACE[spec.provider]["max_request_tokens"]
        if est > limit:
            raise LLMError(f"request of ~{est} tokens exceeds the {limit}-token cap for {spec}")
        api_key = os.environ.get(PROVIDERS[spec.provider]["key"])
        if not api_key:
            raise LLMError(f"{PROVIDERS[spec.provider]['key']} is not set")
        url = PROVIDERS[spec.provider]["base"] + path
        headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json",
                   "User-Agent": "campaign-allocation-agent/1.0"}

        last_err = None
        for attempt in range(self.max_retries):
            self._pacer(spec).wait(est)
            t0 = time.time()
            try:
                r = self.session.post(url, headers=headers, json=payload, timeout=600)
            except requests.RequestException as e:
                last_err = f"network: {e}"
                time.sleep(min(60, 2 ** attempt))
                continue
            latency = time.time() - t0
            if r.status_code == 200:
                body = r.json()
                message, usage = _parse_responses(body) if use_responses else _parse_chat(body)
                usage["cost_usd"] = round(call_cost(str(spec), usage), 6)
                self._pacer(spec).correct(est, usage["input_tokens"] + usage["output_tokens"])
                cpath.parent.mkdir(parents=True, exist_ok=True)
                cpath.write_text(json.dumps({"model": str(spec), "message": message, "usage": usage,
                                             "latency_s": round(latency, 2)}, ensure_ascii=False),
                                 encoding="utf-8")
                self.spend.add(str(spec), usage["cost_usd"],
                               {k: v for k, v in (meta or {}).items() if k in ("case_id", "role")})
                self._log(spec, usage, latency, False, meta, key)
                return {"message": message, "usage": usage, "cached": False}
            last_err = f"HTTP {r.status_code}: {r.text[:400]}"
            if r.status_code in (429, 500, 502, 503, 504):
                wait = r.headers.get("retry-after")
                time.sleep(min(120, float(wait) if wait else 2 ** attempt + 1))
                continue
            break  # 400/401/404/413: retrying will not help
        self._log(spec, {"input_tokens": 0, "output_tokens": 0, "error": last_err}, 0, False, meta, key)
        raise LLMError(f"{spec} failed: {last_err}")

    def _log(self, spec: ModelSpec, usage: dict, latency: float, cached: bool, meta: dict | None, key: str):
        if self.usage:
            self.usage.write({"ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "provider": spec.provider,
                              "model": spec.model, "cached": cached, "latency_s": round(latency, 2),
                              "cache_key": key, **(meta or {}), **usage})


# ---------------------------------------------------------------- API adapters
def _parse_chat(body: dict) -> tuple[dict, dict]:
    choice = (body.get("choices") or [{}])[0]
    message = choice.get("message") or {}
    message.setdefault("role", "assistant")
    u = body.get("usage") or {}
    return message, {
        "input_tokens": u.get("prompt_tokens", 0),
        "output_tokens": u.get("completion_tokens", 0),
        "reasoning_tokens": (u.get("completion_tokens_details") or {}).get("reasoning_tokens", 0),
        "cached_input_tokens": (u.get("prompt_tokens_details") or {}).get("cached_tokens", 0),
        "finish_reason": choice.get("finish_reason"),
    }


def _responses_payload(model: str, messages: list[dict], tools: list[dict] | None, max_tokens: int,
                       reasoning_effort: str | None, response_format: dict | None) -> dict:
    """Chat-format history -> Responses API request (stateless: reasoning items travel encrypted)."""
    instructions, items = [], []
    for m in messages:
        role = m.get("role")
        if role == "system":
            instructions.append(m.get("content") or "")
        elif role == "user":
            items.append({"role": "user", "content": m.get("content") or ""})
        elif role == "assistant":
            raw = m.get("responses_output")
            if raw:
                items.extend(raw)
            else:
                if m.get("content"):
                    items.append({"role": "assistant", "content": m["content"]})
                for tc in m.get("tool_calls") or []:
                    items.append({"type": "function_call", "call_id": tc["id"], "name": tc["function"]["name"],
                                  "arguments": tc["function"].get("arguments") or "{}"})
        elif role == "tool":
            items.append({"type": "function_call_output", "call_id": m.get("tool_call_id", ""),
                          "output": m.get("content") or ""})
    payload: dict = {"model": model, "input": items, "max_output_tokens": max_tokens, "store": False,
                     "include": ["reasoning.encrypted_content"]}
    if instructions:
        payload["instructions"] = "\n\n".join(instructions)
    if tools:
        payload["tools"] = [{"type": "function", "name": t["function"]["name"],
                             "description": t["function"].get("description", ""),
                             "parameters": t["function"].get("parameters", {"type": "object", "properties": {}})}
                            for t in tools]
    if reasoning_effort:
        payload["reasoning"] = {"effort": reasoning_effort}
    if response_format and response_format.get("type") == "json_schema":
        js = response_format["json_schema"]
        payload["text"] = {"format": {"type": "json_schema", "name": js.get("name", "output"),
                                      "schema": js["schema"], "strict": js.get("strict", False)}}
    elif response_format and response_format.get("type") == "json_object":
        payload["text"] = {"format": {"type": "json_object"}}
    return payload


def _parse_responses(body: dict) -> tuple[dict, dict]:
    output = body.get("output") or []
    texts, calls, keep = [], [], []
    for it in output:
        t = it.get("type")
        if t == "message":
            for c in it.get("content") or []:
                if c.get("type") == "output_text":
                    texts.append(c.get("text", ""))
            keep.append({k: v for k, v in it.items() if k in ("type", "role", "content")})
        elif t == "function_call":
            calls.append({"id": it.get("call_id"), "type": "function",
                          "function": {"name": it.get("name"), "arguments": it.get("arguments") or "{}"}})
            keep.append({k: v for k, v in it.items() if k in ("type", "call_id", "name", "arguments")})
        elif t == "reasoning":
            keep.append({k: v for k, v in it.items() if k in ("type", "id", "encrypted_content", "summary")})
    message = {"role": "assistant", "content": "\n".join(texts), "responses_output": keep}
    if calls:
        message["tool_calls"] = calls
    u = body.get("usage") or {}
    usage = {
        "input_tokens": u.get("input_tokens", 0),
        "output_tokens": u.get("output_tokens", 0),
        "reasoning_tokens": (u.get("output_tokens_details") or {}).get("reasoning_tokens", 0),
        "cached_input_tokens": (u.get("input_tokens_details") or {}).get("cached_tokens", 0),
        "finish_reason": body.get("status") if body.get("status") != "completed" else
        ("tool_calls" if calls else "stop"),
    }
    return message, usage
