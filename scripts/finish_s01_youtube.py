#!/usr/bin/env python3
"""
Finish uploading Series 01 (Mod 10..21 + 75-Min Compilation) to YouTube
into playlist PLAjQhtx44Yr0 (compilation stays outside playlist per Course rules).
Resumes idempotently if daily upload cap is hit.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

GUIDE = Path("/home/antigravity/slinsmaier/System-arch-non-eng/docs/YOUTUBE_COURSE_PUBLISHING_GUIDE.md")
YT_CLI = Path.home() / ".gemini" / "skills" / "youtube-studio" / "scripts" / "yt_studio.py"
PLAYLIST_ID = "PLAjQhtx44Yr0"
STATE_FILE = Path("/home/antigravity/slinsmaier/inwithyou-builder-channel/series/s01_youtube_state.json")

DRIVE_FILES = {
    "10": ("12Renf6Uz8DXNK2FKFbF54kYIS7rCO-n0", "14UokWWItLZgfixz2C2A1YebX2NSQbKIV"),
    "11": ("1Eu8H9d_799_zTHiCkF5LBsrpHCyjxvEq", "1S0xvOOC9zMbzWUHeGgwDMiHW5Hrxv2zf"),
    "12": ("12XrxU6X_q9RsobexUgiI0USKKdoNxPqx", "1x7XbEQVUZ2XVprudShZQuGukbPAzBP7O"),
    "13": ("1l_QcmxkJbxkVRg5XIm02JzZ86m0GG-WC", "1unRkJoSIs1RMMwrV8houjPQczvgXnbhQ"),
    "14": ("1zzpqAp3S6WZ7E-rSxZQjh48dOD8r_Fyq", "1iF07d6NX5ChcdUDoFiSmS1lvak8eYMzO"),
    "15": ("1Lf3ie3v3BppLZCTI4tgNnBgOHUeXmG-U", "1d6KP9EBXEZrq8NwinlE1Vr9UqipjPWy1"),
    "16": ("12latWMYRZqUr8mckOTkGATdvELsFnppx", "15J-ogW5rtbG_O1tbqXvawoklq45IeGeI"),
    "17": ("1Jw8cS7ETdgDlB8j2BnJFrqzhWKYvX1SR", "1bMEkcrnBe8xGIFuITIPsSpVlJ81KS0ug"),
    "18": ("17STXztzVC3jBCcoC9M0Z716Llo7zQLPL", "1ceqnmM9decLPvdnTjy7mGjzCIbsbHs6A"),
    "19": ("1hQwc-l7gRwvNrhHPJSYEyKl5iRMDM3fM", "1bAeiVZfEEyjtcxII5FGlnj2D3G94WJti"),
    "20": ("1e6Si6d3XcGyp4aMNRRzYyf5rQlyuRVFt", "11HRqd1HDaj6zMDctnxGbNwFFDlkG5pgx"),
    "21": ("1KMJ26q687csjud__yUdtbRTkmy8rlxdB", "1-S-sqJb3WCyAKa2kU4Qv1WmR3jfAQ-3-"),
    "full": ("1Gmg5JPtpqCGdOfb5ZbGNfriWbnYEWrGb", "1pd3rGKQzttLpaMxdddot2XI51Pn8lt-0"),
}


def yt_env():
    env = os.environ.copy()
    if env.get("YOUTUBE_OWN_V2_TOKEN"):
        env["YOUTUBE_ACCESS_TOKEN"] = env["YOUTUBE_OWN_V2_TOKEN"]
    return env


def parse_guide():
    txt = GUIDE.read_text(encoding="utf-8")
    meta = {}

    # Full compilation
    m_full = re.search(
        r"### Ready-to-Paste Metadata for the 1-Video Full Course Compilation.*?"
        r"\*\*YouTube Title[^*]*\*\*\s*\n\s*`([^`]+)`.*?"
        r"```text\n(.*?)\n```.*?"
        r"\*\*Tags:\*\*\s*\n`([^`]+)`",
        txt, re.S
    )
    if m_full:
        desc = m_full.group(2).replace(
            "https://github.com/slinsmaier/System-arch-non-eng/blob/main/AGENTS.md",
            "https://inwithyou.com/architecture/AGENTS.md"
        )
        meta["full"] = {"title": m_full.group(1).strip(), "description": desc.strip(), "tags": m_full.group(3).strip()}

    # Individual modules
    blocks = re.split(r"\n### Mod (\d{2}): ", txt)
    for i in range(1, len(blocks), 2):
        mod_num = blocks[i]
        body = blocks[i + 1]
        mt = re.search(r"\*\*YouTube Title[^*]*\*\*\s*\n\s*`([^`]+)`", body)
        md = re.search(r"```text\n(.*?)\n```", body, re.S)
        mtags = re.search(r"\*\*Tags:\*\*\s*\n`([^`]+)`", body)
        if mt and md and mtags:
            desc = md.group(1).strip()
            desc = desc.replace(
                "https://github.com/slinsmaier/System-arch-non-eng/blob/main/docs/modules/",
                "https://inwithyou.com/architecture/docs/"
            ).replace(
                "https://github.com/slinsmaier/System-arch-non-eng/blob/main/AGENTS.md",
                "https://inwithyou.com/architecture/AGENTS.md"
            )
            meta[mod_num] = {"title": mt.group(1).strip(), "description": desc, "tags": mtags.group(1).strip()}
    return meta


def run_yt(args):
    p = subprocess.run(["python3", str(YT_CLI)] + args, env=yt_env(), capture_output=True, text=True)
    out = p.stdout.strip() or p.stderr.strip()
    try:
        parsed = json.loads(out)
    except Exception:
        parsed = {"raw": out}
    if p.returncode != 0:
        raise RuntimeError(json.dumps(parsed)[:500])
    return parsed


def main():
    meta = parse_guide()
    state = json.loads(STATE_FILE.read_text()) if STATE_FILE.exists() else {"playlist_id": PLAYLIST_ID, "uploaded": {}}

    # Check already in playlist so we never duplicate
    pl_items = run_yt(["playlists", "items", PLAYLIST_ID])
    existing_titles = {it["title"] for it in pl_items}

    order = [str(n) for n in range(10, 22)] + ["full"]
    with tempfile.TemporaryDirectory() as tmp:
        tdir = Path(tmp)
        for key in order:
            if key in state["uploaded"]:
                continue
            info = meta[key]
            if info["title"] in existing_titles:
                print(f"[SKIP] Already in playlist: {info['title']}")
                continue

            vid_drive, thumb_drive = DRIVE_FILES[key]
            mp4 = tdir / f"mod_{key}.mp4"
            png = tdir / f"thumb_{key}.png"
            desc_f = tdir / f"desc_{key}.txt"
            desc_f.write_text(info["description"], encoding="utf-8")

            print(f"[DOWN] Mod {key} from Drive...", flush=True)
            for fid, dest in ((vid_drive, mp4), (thumb_drive, png)):
                for attempt in range(1, 6):
                    r = subprocess.run(["gdrive", "readonly", "download", fid, "--out", str(dest)], capture_output=True, text=True)
                    if r.returncode == 0 and dest.exists() and dest.stat().st_size > 1000:
                        break
                    wait_s = 12 * attempt
                    print(f"  [RETRY {attempt}/5] Drive rate limit on {key}, sleeping {wait_s}s...", flush=True)
                    time.sleep(wait_s)
                else:
                    raise RuntimeError(f"Failed downloading {fid} for Mod {key}")

            print(f"[UP] Uploading {info['title']}...", flush=True)
            try:
                res = run_yt([
                    "videos", "upload", str(mp4),
                    "--title", info["title"],
                    "--description-file", str(desc_f),
                    "--tags", info["tags"],
                    "--category", "27",
                    "--privacy", "unlisted",
                    "--thumbnail", str(png),
                ])
            except Exception as exc:
                print(f"[HALT] Upload stopped on Mod {key}: {exc}", flush=True)
                break

            vid_id = res.get("video_id") or (res.get("video") or {}).get("video_id")
            if key != "full":
                try:
                    run_yt(["playlists", "add-item", PLAYLIST_ID, vid_id, "--position", str(int(key))])
                except Exception as exc:
                    print(f"[WARN] Playlist insert issue for {vid_id}: {exc}", flush=True)

            state["uploaded"][key] = {"video_id": vid_id, "title": info["title"], "url": f"https://www.youtube.com/watch?v={vid_id}"}
            STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
            STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")
            print(f"[OK] Mod {key} -> https://www.youtube.com/watch?v={vid_id}", flush=True)
            mp4.unlink(missing_ok=True)
            png.unlink(missing_ok=True)
            time.sleep(1.0)


if __name__ == "__main__":
    main()
