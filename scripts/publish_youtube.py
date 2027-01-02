#!/usr/bin/env python3
"""
Idempotent YouTube Studio Publisher (InWithYou Builder Channel)
===============================================================
Uses `YOUTUBE_OWN_V2_TOKEN` (falling back to `YOUTUBE_ACCESS_TOKEN`) via
`~/.gemini/skills/youtube-studio/scripts/yt_studio.py` to:
  1. Create/reuse a series playlist
  2. Upload unlisted 1080p MP4s with chapter-rich descriptions, tags, Category 27
  3. Attach custom 1280x720 PNG thumbnails
  4. Insert videos in exact order into the playlist
  5. Record uploaded IDs in `series/<series>/youtube_published.json` so runs
     resume cleanly if YouTube's channel daily upload cap is hit.

Usage:
    python3 scripts/publish_youtube.py --series s02_ai_assisted_building --privacy unlisted
"""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERIES_DIR = ROOT / "series"
BUILD_DIR = ROOT / "build"
YT_CLI = Path.home() / ".gemini" / "skills" / "youtube-studio" / "scripts" / "yt_studio.py"


def yt_env() -> dict:
    env = os.environ.copy()
    if env.get("YOUTUBE_OWN_V2_TOKEN"):
        env["YOUTUBE_ACCESS_TOKEN"] = env["YOUTUBE_OWN_V2_TOKEN"]
    return env


def run_yt(args: list[str]) -> dict:
    proc = subprocess.run(
        ["python3", str(YT_CLI)] + args,
        env=yt_env(), capture_output=True, text=True,
    )
    out = proc.stdout.strip() or proc.stderr.strip()
    try:
        parsed = json.loads(out)
    except Exception:
        parsed = {"raw": out}
    if proc.returncode != 0:
        raise RuntimeError(f"yt_studio failed ({proc.returncode}): {json.dumps(parsed)[:400]}")
    return parsed


def fmt_ts(sec: float) -> str:
    s = max(0, int(round(sec)))
    h, rem = divmod(s, 3600)
    m, sec_i = divmod(rem, 60)
    return f"{h}:{m:02d}:{sec_i:02d}" if h > 0 else f"{m}:{sec_i:02d}"


def sanitize_yt_text(text: str) -> str:
    """YouTube Data API v3 rejects raw '<' and '>' in titles/descriptions (invalidDescription)."""
    return (
        text.replace("->", "→")
        .replace("<-", "←")
        .replace("<=", "≤")
        .replace(">=", "≥")
        .replace("<", "[")
        .replace(">", "]")
    )


def build_description(data: dict, cue_data: dict) -> str:
    chapters = []
    for i, act in enumerate(cue_data.get("acts", [])):
        ts = "0:00" if i == 0 else fmt_ts(act["start_sec"])
        chapters.append(f"{ts} {act['label']}")
    chap_block = "\n".join(chapters)
    ep = str(data["ep_num"]).zfill(2)
    attr = data.get("attribution")
    credit_block = ""
    if attr:
        refs = "\n".join(f"- {r['name']}: {r['url']}" for r in attr.get("references", []))
        credit_block = f"""

OPEN-SOURCE CREDITS & REFERENCE REPOSITORY
Architectural patterns inspired by {attr['repo']} created by {attr['creator']}:
- Repository: {attr['repo_url']}
{refs}"""
    raw = f"""{data['corporate_hook']}

In Episode {ep} of {data['series_title']}, Clara (Principal Architect) and Sam (Corporate Builder) walk through {data['title']} using the physical mental model: {data['mental_model']}.

FREE BUILDER RESOURCES
- InWithYou Studio Hub: https://inwithyou.com/
- Series Repo, Study Guides & Drop-In AGENTS.md Rules: https://github.com/slinsmaier/inwithyou-builder-channel{credit_block}

CHAPTERS
{chap_block}

AI CODING GUARDRAIL FROM THIS EPISODE
{data['ai_builder_lens']['agent_rule']}

Part of the free InWithYou Corporate Builder Channel ({data['series_title']})."""
    return sanitize_yt_text(raw)[:4900]


def upload_compilation(series_name: str, state: dict, state_path: Path, existing_map: dict, privacy: str) -> bool:
    """Upload full-series stitched compilation MP4 using catalog/youtube_publishing_kit metadata."""
    if state.get("compilation", {}).get("video_id"):
        print(f"[YT COMP SKIP] {series_name}: already uploaded -> {state['compilation']['url']}", flush=True)
        return False

    comp_mp4 = BUILD_DIR / series_name / "video" / f"{series_name}_full_compilation_1080p.mp4"
    if not comp_mp4.exists() or comp_mp4.stat().st_size < 100000:
        print(f"[SKIP COMP] {series_name}: compilation MP4 not stitched yet ({comp_mp4.name})", flush=True)
        return False

    kit_path = ROOT / "catalog" / "youtube_publishing_kit" / f"{series_name}_youtube_kit.json"
    if not kit_path.exists():
        raise RuntimeError(f"Missing YouTube kit {kit_path}. Run `python3 scripts/build_distribution_kit.py` first.")

    kit = json.loads(kit_path.read_text(encoding="utf-8"))
    comp_meta = kit["compilation"]
    yt_title = sanitize_yt_text(comp_meta["title"])[:98]

    if yt_title in existing_map:
        vid = existing_map[yt_title]
        state["compilation"] = {"video_id": vid, "title": yt_title, "url": f"https://www.youtube.com/watch?v={vid}"}
        state_path.write_text(json.dumps(state, indent=2), encoding="utf-8")
        print(f"[YT COMP REUSED] {series_name} -> https://www.youtube.com/watch?v={vid}", flush=True)
        return False

    desc_file = BUILD_DIR / series_name / f"{series_name}_compilation_desc.txt"
    desc_file.write_text(sanitize_yt_text(comp_meta["description"])[:4950], encoding="utf-8")
    tags = ",".join(comp_meta.get("tags", ["inwithyou", "corporate builders", "full course"]))
    thumb = BUILD_DIR / series_name / "thumbnails" / f"{series_name}_full_compilation.png"

    cmd = [
        "videos", "upload", str(comp_mp4),
        "--title", yt_title,
        "--description-file", str(desc_file),
        "--tags", tags,
        "--category", "27",
        "--privacy", privacy,
    ]
    if thumb.exists():
        cmd += ["--thumbnail", str(thumb)]

    res = run_yt(cmd)
    vid = res.get("video_id") or (res.get("video") or {}).get("video_id")
    if not vid:
        raise RuntimeError(f"Could not extract video_id from compilation upload: {json.dumps(res)[:300]}")

    if state.get("playlist_id"):
        try:
            run_yt(["playlists", "add-item", "--position", "0", "--", state["playlist_id"], vid])
        except Exception as exc:
            print(f"[YT WARN] Playlist add-item warning for compilation {vid}: {exc}", flush=True)

    state["compilation"] = {"video_id": vid, "title": yt_title, "url": f"https://www.youtube.com/watch?v={vid}"}
    state_path.write_text(json.dumps(state, indent=2), encoding="utf-8")
    print(f"[YT COMP UPLOADED] {series_name} -> https://www.youtube.com/watch?v={vid}", flush=True)
    return True


def ensure_playlist(sdir: Path, state: dict, state_path: Path, first_data: dict, playlist_title: str | None, privacy: str) -> None:
    pl_title = playlist_title or f"{first_data['series_title']} (Free Corporate Builder Course)"
    if state.get("playlist_id"):
        return
    existing_pls = run_yt(["playlists", "list", "--max", "50"])
    matched = next((p["playlist_id"] for p in existing_pls if p.get("title") == pl_title), None) if isinstance(existing_pls, list) else None
    if matched:
        state["playlist_id"] = matched
    else:
        res = run_yt([
            "playlists", "create",
            "--title", pl_title,
            "--description", f"Free enablement series for non-technical corporate builders: {first_data['series_title']}. Companion guides & AGENTS.md rules at https://github.com/slinsmaier/inwithyou-builder-channel",
            "--privacy", privacy,
        ])
        state["playlist_id"] = res["playlist_id"]
    state_path.write_text(json.dumps(state, indent=2), encoding="utf-8")
    print(f"[YT] Playlist {state['playlist_id']}: {pl_title}", flush=True)


def fetch_existing_videos() -> dict:
    existing_map = {}
    try:
        vlist = run_yt(["videos", "list", "--max", "50"])
        vids = vlist.get("videos", vlist) if isinstance(vlist, dict) else vlist
        for v in vids:
            if isinstance(v, dict) and v.get("title") and v.get("video_id"):
                existing_map[v["title"]] = v["video_id"]
    except Exception:
        pass
    return existing_map


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--series", help="Single series directory name under series/")
    parser.add_argument("--playlist-title", help="Playlist title if creating new")
    parser.add_argument("--privacy", choices=("unlisted", "private", "public"), default="unlisted")
    parser.add_argument("--max-uploads", type=int, default=22)
    parser.add_argument("--compilation-only", action="store_true", help="Upload only the stitched full-series compilation cut")
    parser.add_argument("--compilations-first", action="store_true", help="Upload the stitched full-series compilation cut before individual episodes")
    parser.add_argument("--all-compilations", action="store_true", help="Upload all ready stitched full-series compilations across S02-S16")
    args = parser.parse_args()

    if not args.series and not args.all_compilations:
        parser.error("Specify --series <name> or --all-compilations")

    existing_map = fetch_existing_videos()
    uploaded = 0

    if args.all_compilations:
        for sdir in sorted(SERIES_DIR.glob("s*_*")):
            if not sdir.is_dir() or uploaded >= args.max_uploads:
                continue
            scripts = sorted((sdir / "scripts").glob("ep*.json"))
            if not scripts:
                continue
            state_path = sdir / "youtube_published.json"
            state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {"playlist_id": None, "videos": {}}
            first_data = json.loads(scripts[0].read_text(encoding="utf-8"))
            try:
                ensure_playlist(sdir, state, state_path, first_data, None, args.privacy)
                if upload_compilation(sdir.name, state, state_path, existing_map, args.privacy):
                    uploaded += 1
            except Exception as exc:
                print(f"[YT STOP] Compilation upload halted on {sdir.name}: {exc}", flush=True)
                break
        return

    sdir = SERIES_DIR / args.series
    state_path = sdir / "youtube_published.json"
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {"playlist_id": None, "videos": {}}

    scripts = sorted((sdir / "scripts").glob("ep*.json"))
    if not scripts:
        print("No scripts found.", file=sys.stderr)
        sys.exit(1)

    first_data = json.loads(scripts[0].read_text(encoding="utf-8"))
    ensure_playlist(sdir, state, state_path, first_data, args.playlist_title, args.privacy)

    if args.compilation_only or args.compilations_first:
        try:
            if upload_compilation(args.series, state, state_path, existing_map, args.privacy):
                uploaded += 1
        except Exception as exc:
            print(f"[YT STOP] Compilation upload halted on {args.series}: {exc}", flush=True)
            return
        if args.compilation_only:
            return

    for sp in scripts:
        if uploaded >= args.max_uploads:
            break
        data = json.loads(sp.read_text(encoding="utf-8"))
        ep = str(data["ep_num"]).zfill(2)
        if ep in state["videos"]:
            continue
        stem = f"ep{ep}_{data['slug']}"
        mp4 = BUILD_DIR / args.series / "video" / f"{stem}_v3_1080p.mp4"
        thumb = BUILD_DIR / args.series / "thumbnails" / f"{stem}.png"
        cue_path = sdir / "cues" / f"ep{ep}_cues.json"
        if not mp4.exists() or not cue_path.exists():
            print(f"[SKIP] {stem}: missing mp4 or cues", flush=True)
            continue

        yt_title = sanitize_yt_text(data.get("youtube_title") or f"{data['series_id'].upper()} Ep {ep}: {data['title']}")[:98]
        if yt_title in existing_map:
            vid = existing_map[yt_title]
            state["videos"][ep] = {"video_id": vid, "title": yt_title, "url": f"https://www.youtube.com/watch?v={vid}"}
            state_path.write_text(json.dumps(state, indent=2), encoding="utf-8")
            print(f"[YT REUSED] {stem} -> https://www.youtube.com/watch?v={vid}", flush=True)
            continue

        cue_data = json.loads(cue_path.read_text(encoding="utf-8"))
        desc = build_description(data, cue_data)
        desc_file = BUILD_DIR / args.series / f"{stem}_desc.txt"
        desc_file.write_text(desc, encoding="utf-8")

        tags = ",".join(data.get("tags", ["non technical builders", "AI coding", "enterprise software", "inwithyou"]))

        cmd = [
            "videos", "upload", str(mp4),
            "--title", yt_title,
            "--description-file", str(desc_file),
            "--tags", tags,
            "--category", "27",
            "--privacy", args.privacy,
        ]
        if thumb.exists():
            cmd += ["--thumbnail", str(thumb)]

        try:
            res = run_yt(cmd)
        except Exception as exc:
            print(f"[YT STOP] Upload halted on {stem}: {exc}", flush=True)
            break

        vid = res.get("video_id") or (res.get("video") or {}).get("video_id")
        if not vid:
            raise RuntimeError(f"Could not extract video_id from upload response: {json.dumps(res)[:300]}")
        pos = int(ep) - 1
        try:
            run_yt(["playlists", "add-item", "--position", str(max(0, pos)), "--", state["playlist_id"], vid])
        except Exception as exc:
            print(f"[YT WARN] Playlist add-item warning for {vid}: {exc}", flush=True)

        state["videos"][ep] = {"video_id": vid, "title": yt_title, "url": f"https://www.youtube.com/watch?v={vid}"}
        state_path.write_text(json.dumps(state, indent=2), encoding="utf-8")
        print(f"[YT UPLOADED] {stem} -> https://www.youtube.com/watch?v={vid}", flush=True)
        uploaded += 1


if __name__ == "__main__":
    main()
