"""Build the creative catalogue: a vision model describes every ad image and video once.

Output: code/creative/creative_catalogue.json, keyed by media path as written in ads.media_path.
Each video gets a timeline measured from the start of the original file, so any excerpt window
reported in video_segment_metrics can be read off it. The model describes; it does not judge
compliance (the agent does that per case). Resumable: files already described are skipped.

Usage: python code/creative/build_catalogue.py [--model gemini-3.5-flash] [--limit N]
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent.config import CATALOGUE_PATH, DATASET_DIR, RUNS_DIR, load_env  # noqa: E402
from agent.data import get_dataset  # noqa: E402
from agent.llm import UsageLog  # noqa: E402

PROMPT = """You are cataloguing an advertising creative so analysts can check it against placement rules later.
Describe only what is observable. Do not judge quality or compliance. Transcribe on-screen text exactly,
keeping the original language and spelling. Return JSON with these keys:

- kind: "image" or "video"
- summary: two sentences on what the ad shows and its message
- timeline: for a video, consecutive segments covering the whole file, each about 1 second (use "MM:SS-MM:SS",
  measured from the start of this file) with: t, visual (what is on screen: live-action people, animation,
  graphic or text card, product shot, phone/app screen and what the screen shows), on_screen_text (exact,
  or ""), audio (speech transcript, music, sound effects, or "silent"). For an image, return [].
- on_screen_text: all text visible anywhere (exact)
- language: language(s) of the text and of any speech
- people: who appears (live performer, presenter, animated character, none) and when
- brand_elements: logos, brand names, notable brand colours (name the colour, e.g. logo colour), product names
- details: anything else a reviewer might check: first frame contents, calls to action shown, app screens
  and what feature they show, prices or offers, QR codes, end card.
"""


_S = {"type": "STRING"}
SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "kind": {"type": "STRING", "enum": ["image", "video"]},
        "summary": _S,
        "timeline": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
            "t": _S, "visual": _S, "on_screen_text": _S, "audio": _S},
            "required": ["t", "visual", "on_screen_text", "audio"]}},
        "on_screen_text": _S, "language": _S, "people": _S, "brand_elements": _S, "details": _S,
    },
    "required": ["kind", "summary", "timeline", "on_screen_text", "language", "people", "brand_elements", "details"],
}


def probe(path: Path) -> dict:
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height",
                              "-of", "json", str(path)], capture_output=True, text=True, timeout=60).stdout
        j = json.loads(out)
        streams = j.get("streams", [])
        video = next((s for s in streams if s.get("codec_type") == "video"), {})
        return {"duration_s": round(float(j.get("format", {}).get("duration", 0) or 0), 2),
                "has_audio_stream": any(s.get("codec_type") == "audio" for s in streams),
                "width": video.get("width"), "height": video.get("height")}
    except Exception:
        return {}


class DailyQuota(RuntimeError):
    pass


def describe(path: Path, model: str, key: str) -> tuple[dict, dict]:
    mime = "video/mp4" if path.suffix.lower() == ".mp4" else "image/jpeg"
    body = {"contents": [{"parts": [{"inline_data": {"mime_type": mime,
                                                     "data": base64.b64encode(path.read_bytes()).decode()}},
                                    {"text": PROMPT}]}],
            "generationConfig": {"temperature": 0, "responseMimeType": "application/json", "maxOutputTokens": 12000,
                                 "responseSchema": SCHEMA}}
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    for attempt in range(8):
        r = requests.post(url, headers={"x-goog-api-key": key, "Content-Type": "application/json",
                                        "User-Agent": "campaign-allocation-agent/1.0"}, json=body, timeout=300)
        if r.status_code == 200:
            j = r.json()
            text = "".join(p.get("text", "") for p in j["candidates"][0]["content"]["parts"])
            return json.loads(text), j.get("usageMetadata", {})
        if r.status_code == 429 and "PerDay" in r.text:
            raise DailyQuota(f"{model}: daily free-tier quota used up")
        if r.status_code in (429, 500, 503):
            wait = 20 * (attempt + 1)
            print(f"  {r.status_code}; waiting {wait}s", flush=True)
            time.sleep(wait)
            continue
        raise RuntimeError(f"HTTP {r.status_code}: {r.text[:300]}")
    raise RuntimeError("gave up after retries")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="gemini-3.5-flash,gemini-3.1-flash-lite,gemini-3.5-flash-lite,gemini-3.8-flash",
                    help="comma-separated models; the next one is used when a daily quota runs out")
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()
    load_env()
    key = os.environ["GEMINI_API_KEY"]
    ds = get_dataset()
    paths = sorted({p.strip() for mp in ds.t["ads"].media_path.dropna()
                    for p in str(mp).replace("\r", "").split("\n") if p.strip()})
    cat = json.loads(CATALOGUE_PATH.read_text(encoding="utf-8")) if CATALOGUE_PATH.is_file() else {}
    usage = UsageLog(RUNS_DIR / "catalogue" / "usage.jsonl", "catalogue")
    todo = [p for p in paths if p not in cat][: args.limit or None]
    models = [m.strip() for m in args.model.split(",") if m.strip()]
    print(f"{len(paths)} media files, {len(cat)} done, {len(todo)} to describe with {models}", flush=True)
    for i, rel in enumerate(todo, 1):
        path = DATASET_DIR / rel
        t0 = time.time()
        desc = None
        while models and desc is None:
            try:
                desc, um = describe(path, models[0], key)
            except DailyQuota as e:
                print(f"  {e}; switching model", flush=True)
                models.pop(0)
            except Exception as e:
                print(f"[{i}/{len(todo)}] {rel} FAILED: {e}", flush=True)
                break
        if not models:
            print("all models out of daily quota; rerun later to resume", flush=True)
            break
        if desc is None:
            continue
        entry = {**desc, **probe(path), "model": models[0]}
        if entry.get("kind") != "video":
            entry.pop("duration_s", None)
        cat[rel] = entry
        CATALOGUE_PATH.write_text(json.dumps(cat, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
        usage.write({"ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "provider": "gemini",
                     "model": models[0], "role": "creative_catalogue", "case_id": None, "media": rel,
                     "cached": False, "latency_s": round(time.time() - t0, 2),
                     "input_tokens": um.get("promptTokenCount", 0),
                     "output_tokens": um.get("candidatesTokenCount", 0) + um.get("thoughtsTokenCount", 0),
                     "reasoning_tokens": um.get("thoughtsTokenCount", 0)})
        print(f"[{i}/{len(todo)}] {rel} ok {time.time() - t0:.1f}s in={um.get('promptTokenCount')}", flush=True)
    print("catalogue entries:", len(cat))


if __name__ == "__main__":
    main()
