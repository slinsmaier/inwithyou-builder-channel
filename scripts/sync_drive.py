#!/usr/bin/env python3
"""
Archive rendered MP4 episodes, compilations, and 1280x720 thumbnails
for any series into Google Drive with retry-backoff on shared-proxy rate limits.

Usage:
    python3 scripts/sync_drive.py --series s02_ai_assisted_building --root-id 15dMT31uqHAZDlTipD6Rc48iLcPpa3Ajt
    python3 scripts/sync_drive.py --series s02_ai_assisted_building --root-id 15dMT31uqHAZDlTipD6Rc48iLcPpa3Ajt --videos-only
"""

import argparse
import json
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERIES_DIR = ROOT / "series"
BUILD_DIR = ROOT / "build"

SERIES_DRIVE_NAMES = {
    "s02_ai_assisted_building": "S02 - AI-Assisted Building & Context Engineering",
    "s03_infosec_compliance": "S03 - Corporate InfoSec, Privacy & Compliance",
    "s04_data_sql_literacy": "S04 - Data Modeling, SQL & Analytics Literacy",
    "s05_enterprise_integrations": "S05 - Enterprise Integrations & Glue",
    "s06_cloud_ops_finops": "S06 - Cloud Ops, Git, CI-CD & FinOps",
    "s07_production_ai_agents": "S07 - Production AI & Agentic Systems",
    "s08_build_it_right": "S08 - Build It Right Blueprints",
    "s09_the_arb_room": "S09 - The ARB Room",
    "s10_decode_engineering": "S10 - Decode Engineering",
    "s11_outage_autopsies": "S11 - Outage Autopsies & Postmortems",
    "s12_build_it_right_s2_agentic": "S12 - Build It Right S2 (Agentic & Vertical AI)",
    "s13_modern_data_bi_governance": "S13 - Modern Data Platforms, dbt & BI Governance",
    "s14_enterprise_ai_governance": "S14 - Enterprise AI Governance & Org Playbooks",
    "s15_corporate_builder_capstone": "S15 - The Corporate Builder Capstone",
    "s16_corporate_builder_field_clinics": "S16 - Corporate Builder Field Clinics",
}


def run_gdrive(args: list[str], retries: int = 8) -> str:
    for attempt in range(1, retries + 1):
        p = subprocess.run(["gdrive"] + args, capture_output=True, text=True)
        if p.returncode == 0:
            return p.stdout.strip()
        err = (p.stderr + "\n" + p.stdout).strip()
        err_low = err.lower()
        if any(k in err_low for k in ("rate_limit_exceeded", "ratelimitexceeded", "429", "http2", "connection lost", "connection reset", "eof", "503", "502", "timeout")):
            wait = min(45, 10 * attempt)
            print(f"  [DRIVE RETRY {attempt}/{retries}] transient error, sleeping {wait}s...", flush=True)
            time.sleep(wait)
            continue
        raise RuntimeError(err)
    raise RuntimeError(f"gdrive failed after {retries} retries: {args}")


def ensure_series_folder(root_id: str, series_name: str) -> str:
    label = SERIES_DRIVE_NAMES.get(series_name, series_name)
    out = run_gdrive(["readonly", "ls", root_id, "--json"])
    items = json.loads(out) if out else []
    for it in items:
        if it.get("name") == label and it.get("mimeType") == "application/vnd.google-apps.folder":
            return it["id"]
    run_gdrive(["mutate", "mkdir", label, "--parent", root_id])
    time.sleep(1.5)
    out2 = run_gdrive(["readonly", "ls", root_id, "--json"])
    for it in (json.loads(out2) if out2 else []):
        if it.get("name") == label and it.get("mimeType") == "application/vnd.google-apps.folder":
            return it["id"]
    raise RuntimeError(f"Created folder '{label}' not found under {root_id}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--series", required=True)
    parser.add_argument("--root-id", default="15dMT31uqHAZDlTipD6Rc48iLcPpa3Ajt", help="Parent InWithYou Builder Channel folder ID")
    parser.add_argument("--parent-id", help="Direct series folder ID (overrides --root-id auto-subfolder)")
    parser.add_argument("--videos-only", action="store_true", help="Upload only MP4 videos & compilations")
    parser.add_argument("--compilations-first", action="store_true", help="Upload stitched compilation MP4 first")
    args = parser.parse_args()

    sdir = SERIES_DIR / args.series
    state_p = sdir / "drive_archive.json"
    state = json.loads(state_p.read_text()) if state_p.exists() else {"folder_id": "", "files": {}}

    folder_id = args.parent_id or state.get("folder_id") or ensure_series_folder(args.root_id, args.series)
    state["folder_id"] = folder_id
    state_p.write_text(json.dumps(state, indent=2), encoding="utf-8")
    print(f"[DRIVE] Target folder for {args.series}: https://drive.google.com/drive/folders/{folder_id}", flush=True)

    targets: list[Path] = []
    subs = ("video",) if args.videos_only else ("video", "thumbnails", "audio")
    for sub in subs:
        d = BUILD_DIR / args.series / sub
        if not d.exists():
            continue
        exts = ("*.mp4",) if sub == "video" else ("*.png",) if sub == "thumbnails" else ("*.mp3",)
        for ext in exts:
            targets.extend(sorted(d.glob(ext)))

    if args.compilations_first:
        targets.sort(key=lambda p: (0 if "full_compilation" in p.name else 1, p.name))

    for f in targets:
        rel = f"{f.parent.name}/{f.name}"
        if rel in state["files"]:
            continue
        out = run_gdrive(["mutate", "upload", str(f), "--parent", folder_id, "--json"])
        try:
            fid = json.loads(out).get("id", out)
        except Exception:
            fid = out.splitlines()[-1] if out else "uploaded"
        state["files"][rel] = fid
        state_p.write_text(json.dumps(state, indent=2), encoding="utf-8")
        print(f"[DRIVE] Uploaded {rel} -> {fid}", flush=True)
        time.sleep(2.0)


if __name__ == "__main__":
    main()
