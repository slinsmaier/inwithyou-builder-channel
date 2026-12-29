#!/usr/bin/env python3
"""
Archive rendered MP4 episodes, mastered MP3s, and 1280x720 thumbnails
for any series into Google Drive with retry-backoff on rate limits.

Usage:
    python3 scripts/sync_drive.py --series s02_ai_assisted_building --parent-id <DRIVE_FOLDER_ID>
"""

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERIES_DIR = ROOT / "series"
BUILD_DIR = ROOT / "build"


def run_gdrive(args: list[str], retries: int = 5) -> str:
    for attempt in range(1, retries + 1):
        p = subprocess.run(["gdrive"] + args, capture_output=True, text=True)
        if p.returncode == 0:
            return p.stdout.strip()
        if "RATE_LIMIT_EXCEEDED" in p.stderr or "rateLimitExceeded" in p.stderr:
            wait = 12 * attempt
            print(f"  [DRIVE RETRY {attempt}/{retries}] rate limit, sleeping {wait}s...", flush=True)
            time.sleep(wait)
            continue
        raise RuntimeError(p.stderr.strip() or p.stdout.strip())
    raise RuntimeError(f"gdrive failed after {retries} retries: {args}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--series", required=True)
    parser.add_argument("--parent-id", required=True, help="Target Google Drive folder ID")
    args = parser.parse_args()

    sdir = SERIES_DIR / args.series
    state_p = sdir / "drive_archive.json"
    state = json.loads(state_p.read_text()) if state_p.exists() else {"folder_id": args.parent_id, "files": {}}

    targets = []
    for sub in ("video", "audio", "thumbnails"):
        d = BUILD_DIR / args.series / sub
        if d.exists():
            for ext in ("*.mp4", "*.mp3", "*.png"):
                targets.extend(sorted(d.glob(ext)))

    for f in targets:
        rel = f"{f.parent.name}/{f.name}"
        if rel in state["files"]:
            continue
        out = run_gdrive(["mutate", "upload", str(f), "--parent", args.parent_id, "--json"])
        try:
            fid = json.loads(out).get("id", out)
        except Exception:
            fid = out
        state["files"][rel] = fid
        state_p.write_text(json.dumps(state, indent=2), encoding="utf-8")
        print(f"[DRIVE] Uploaded {rel} -> {fid}", flush=True)
        time.sleep(1.0)


if __name__ == "__main__":
    main()
