#!/usr/bin/env python3
"""Run all deterministic Zero-GPU labs in labs/lab*.py and write verification JSON."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

LABS_DIR = Path(__file__).resolve().parent
REPO_ROOT = LABS_DIR.parent
OUT_PATH = REPO_ROOT / "data" / "exports" / "lab-verification-results.json"


def main() -> int:
    lab_files = sorted(LABS_DIR.glob("lab*.py"))
    results = []
    for path in lab_files:
        spec = importlib.util.spec_from_file_location(path.stem, path)
        if spec is None or spec.loader is None:
            raise RuntimeError(f"Cannot load lab module: {path}")
        mod = importlib.util.module_from_spec(spec)
        sys.modules[path.stem] = mod
        spec.loader.exec_module(mod)
        res = mod.simulate()
        results.append(res)

    payload = {
        "repo": REPO_ROOT.name,
        "labs_run": len(results),
        "status": "passed" if results else "empty",
        "results": results,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {len(results)} labs -> {OUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
