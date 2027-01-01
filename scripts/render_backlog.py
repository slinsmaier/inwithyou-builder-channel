#!/usr/bin/env python3
"""
Auto-Catchup Backlog Renderer & Drive Archiver (InWithYou Builder Channel)
==========================================================================
Scans all series under series/s*_*, detects validated episodes missing mastered
audio or 1080p Cinema v3 MP4s, and runs audio synthesis -> 1080p rendering ->
lossless series stitching (when full series count reached) -> Google Drive sync.

Usage:
    python3 scripts/render_backlog.py --status
    python3 scripts/render_backlog.py --series s04_data_sql_literacy --stitch --sync-drive
    python3 scripts/render_backlog.py --all --sync-drive
"""

import argparse
import json
import socket
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERIES_DIR = ROOT / "series"
BUILD_DIR = ROOT / "build"

FULL_COUNTS = {
    "s02_ai_assisted_building": 20,
    "s03_infosec_compliance": 20,
    "s04_data_sql_literacy": 18,
    "s05_enterprise_integrations": 18,
    "s06_cloud_ops_finops": 18,
    "s07_production_ai_agents": 22,
    "s08_build_it_right": 16,
    "s09_the_arb_room": 14,
    "s10_decode_engineering": 18,
    "s11_outage_autopsies": 16,
    "s12_build_it_right_s2_agentic": 16,
    "s13_modern_data_bi_governance": 18,
    "s14_enterprise_ai_governance": 22,
    "s15_corporate_builder_capstone": 36,
    "s16_corporate_builder_field_clinics": 28,
}


def can_reach_tts() -> bool:
    try:
        socket.getaddrinfo("speech.platform.bing.com", 443)
        return True
    except OSError:
        return False


def scan_backlog(target_series: str | None = None) -> dict[str, dict]:
    out = {}
    for sdir in sorted(SERIES_DIR.glob("s*_*")):
        if not sdir.is_dir():
            continue
        if target_series and sdir.name != target_series:
            continue
        scripts = sorted((sdir / "scripts").glob("ep*.json"))
        missing_audio, missing_video = [], []
        for sp in scripts:
            d = json.loads(sp.read_text(encoding="utf-8"))
            ep = str(d["ep_num"]).zfill(2)
            slug = d["slug"]
            cue = sdir / "cues" / f"ep{ep}_cues.json"
            mp3 = BUILD_DIR / sdir.name / "audio" / f"ep{ep}_{slug}.mp3"
            mp4 = BUILD_DIR / sdir.name / "video" / f"ep{ep}_{slug}_v3_1080p.mp4"
            if not (cue.exists() and mp3.exists() and mp3.stat().st_size > 20000):
                missing_audio.append(ep)
            if not (mp4.exists() and mp4.stat().st_size > 50000):
                missing_video.append(ep)
        out[sdir.name] = {
            "total": len(scripts),
            "missing_audio": missing_audio,
            "missing_video": missing_video,
            "full_target": FULL_COUNTS.get(sdir.name),
        }
    return out


def run(cmd: list[str]) -> None:
    print(f"+ {' '.join(cmd)}", flush=True)
    subprocess.run(cmd, cwd=ROOT, check=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--series", help="Render backlog for one series")
    parser.add_argument("--all", action="store_true", help="Render backlog across all series")
    parser.add_argument("--status", action="store_true", help="Show pending audio/video backlog only")
    parser.add_argument("--stitch", action="store_true", help="Stitch full compilation if series is complete")
    parser.add_argument("--sync-drive", action="store_true", help="Archive newly rendered MP4s to Google Drive")
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()

    backlog = scan_backlog(args.series if not args.all else None)
    print("=== BACKLOG STATUS ===")
    for sname, info in backlog.items():
        print(
            f"  {sname:<30} | scripted={info['total']:>2} | "
            f"pending_audio={len(info['missing_audio']):>2} | pending_video={len(info['missing_video']):>2}"
        )
    if args.status:
        return

    if any(info["missing_audio"] for info in backlog.values()) and not can_reach_tts():
        print("[BLOCKED] speech.platform.bing.com unreachable (enable Turbo or add to allowed_hosts).", file=sys.stderr)
        sys.exit(2)

    for sname, info in backlog.items():
        if info["missing_audio"]:
            run(["python3", "scripts/build_audio.py", "--series", sname, "--all", "--skip-existing"])
        if info["missing_video"] or info["missing_audio"]:
            run([
                "python3", "scripts/render_video.py", "--series", sname,
                "--all", "--skip-existing", "--workers", str(args.workers),
            ])
        if args.stitch and info["full_target"] and info["total"] >= info["full_target"]:
            run(["python3", "scripts/render_video.py", "--series", sname, "--stitch"])
        if args.sync_drive:
            run([
                "python3", "scripts/sync_drive.py", "--series", sname,
                "--videos-only", "--compilations-first",
            ])

    run(["python3", "scripts/scoreboard.py"])


if __name__ == "__main__":
    main()
