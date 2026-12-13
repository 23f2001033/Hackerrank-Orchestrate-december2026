"""Paths, environment loading and model settings shared by the agent, evaluator and tools."""
from __future__ import annotations

import os
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = CODE_DIR.parent
DATASET_DIR = Path(os.environ.get("CAMPAIGN_DATASET_DIR", REPO_ROOT / "dataset"))
CACHE_DIR = Path(os.environ.get("CAMPAIGN_CACHE_DIR", CODE_DIR / ".cache"))
TRACE_DIR = CODE_DIR / "traces"
RUNS_DIR = CODE_DIR / "runs"
PROMPT_DIR = CODE_DIR / "agent" / "prompts"
CATALOGUE_PATH = CODE_DIR / "creative" / "creative_catalogue.json"
OUTPUT_PATH = Path(os.environ.get("CAMPAIGN_OUTPUT_PATH", REPO_ROOT / "output.csv"))


def load_env() -> list[Path]:
    """Load KEY=VALUE lines from .env files. Values are never logged.

    Search order (first file wins for a key): code/.env, repo root .env, the folder above the
    repo. A key set in a .env file overrides the same variable in the shell, so a stale shell
    key cannot shadow the one the user configured for this project.
    """
    loaded, seen = [], set()
    for path in (CODE_DIR / ".env", REPO_ROOT / ".env", REPO_ROOT.parent / ".env"):
        if not path.is_file():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key, value = key.strip(), value.strip().strip('"').strip("'")
            if key and value and key not in seen:
                os.environ[key] = value
                seen.add(key)
        loaded.append(path)
    return loaded
