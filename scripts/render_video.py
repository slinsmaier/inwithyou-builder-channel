#!/usr/bin/env python3
"""
Multi-Series Cinema v3 1080p MP4 Renderer (InWithYou Builder Channel)
=====================================================================
Ultra-fast concat-demuxer 1920x1080 @ 24fps H.264/AAC renderer driving
`engine/cinema_v3_engine.html` via Playwright + ffmpeg (`-tune stillimage`).

Captures each unique (beat_idx, speaker) frame ONCE as lossless PNG, then uses
ffmpeg's native concat demuxer with exact turn/act durations. Renders a full
5-minute 1080p episode in ~4-6 seconds with razor-sharp typography.

Usage:
    python3 scripts/render_video.py --series s02_ai_assisted_building --ep 01
    python3 scripts/render_video.py --series s02_ai_assisted_building --all --skip-existing
    python3 scripts/render_video.py --series s02_ai_assisted_building --stitch
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SERIES_DIR = ROOT / "series"
BUILD_DIR = ROOT / "build"
ENGINE_HTML = ROOT / "engine" / "cinema_v3_engine.html"


def find_browser() -> str | None:
    for c in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"):
        if os.path.exists(c):
            return c
    return shutil.which("google-chrome") or shutil.which("chromium")


def ffprobe_duration(path: Path) -> float:
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path),
    ]).decode().strip()
    return float(out)


def build_scene_spec(data: dict) -> dict:
    beats = []
    for act in data["acts"]:
        vis = dict(act["visual"])
        vis.setdefault("kicker", act.get("label", data.get("mental_model", "")))
        beats.append(vis)
    return {
        "ep_badge": f"{data['series_id'].upper()} · EP {str(data['ep_num']).zfill(2)}",
        "series_label": data["series_title"],
        "mental_model": data["mental_model"],
        "accent": data.get("accent", "teal"),
        "clara_label": data.get("clara_label", "CLARA · PRINCIPAL ARCHITECT"),
        "sam_label": data.get("sam_label", "SAM · CORPORATE BUILDER"),
        "beats": beats,
    }


def compute_segments(dur: float, act_starts: list[float], turns: list[dict]) -> list[tuple[int, str, float]]:
    """Return ordered list of (beat_idx, speaker, segment_duration_sec)."""
    # Collect all sorted transition timestamps
    cuts = {0.0, dur}
    for s in act_starts:
        if 0.0 < s < dur:
            cuts.add(round(float(s), 3))
    for t in turns:
        ts = round(float(t["start"]), 3)
        if 0.0 < ts < dur:
            cuts.add(ts)
    times = sorted(cuts)

    raw_segs = []
    for i in range(len(times) - 1):
        t_start = times[i]
        t_end = times[i + 1]
        seg_dur = t_end - t_start
        if seg_dur <= 0.005:
            continue
        t_mid = t_start + 0.002
        beat_idx = 0
        for ai, a_s in enumerate(act_starts):
            if t_mid >= a_s:
                beat_idx = ai
        speaker = turns[0]["speaker"] if turns else "Clara"
        for tr in turns:
            if t_mid >= tr["start"]:
                speaker = tr["speaker"]
        if raw_segs and raw_segs[-1][0] == beat_idx and raw_segs[-1][1] == speaker:
            b0, s0, d0 = raw_segs[-1]
            raw_segs[-1] = (b0, s0, d0 + seg_dur)
        else:
            raw_segs.append((beat_idx, speaker, seg_dur))
    return raw_segs


def render_episode(series_name: str, script_path: Path, theme: str = "light", fps: int = 24) -> Path:
    t0 = time.time()
    data = json.loads(script_path.read_text(encoding="utf-8"))
    ep_num = str(data["ep_num"]).zfill(2)
    slug = data["slug"]
    stem = f"ep{ep_num}_{slug}"

    wav_path = BUILD_DIR / series_name / "audio" / f"{stem}.wav"
    cue_path = SERIES_DIR / series_name / "cues" / f"ep{ep_num}_cues.json"
    out_mp4 = BUILD_DIR / series_name / "video" / f"{stem}_v3_1080p.mp4"
    out_mp4.parent.mkdir(parents=True, exist_ok=True)

    if not wav_path.exists() or not cue_path.exists():
        raise FileNotFoundError(f"Run build_audio.py first; missing {wav_path} or {cue_path}")

    cue_data = json.loads(cue_path.read_text(encoding="utf-8"))
    dur = ffprobe_duration(wav_path)
    scene_spec = build_scene_spec(data)
    segments = compute_segments(dur, cue_data["act_starts"], cue_data["turns"])
    unique_states = sorted({(b, s) for b, s, _ in segments})

    exe = find_browser()
    launch_kwargs = {"args": ["--no-sandbox", "--disable-setuid-sandbox", "--disable-dev-shm-usage", "--disable-gpu"]}
    if exe:
        launch_kwargs["executable_path"] = exe

    with tempfile.TemporaryDirectory() as tmp:
        tdir = Path(tmp)
        state_files: dict[tuple[int, str], Path] = {}

        with sync_playwright() as p:
            browser = p.chromium.launch(**launch_kwargs)
            page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
            page.goto(f"file://{ENGINE_HTML.resolve()}?video=1&theme={theme}", wait_until="domcontentloaded")
            page.evaluate("spec => window.LOAD_SCENE(spec)", scene_spec)
            page.wait_for_timeout(150)

            for beat_idx, speaker in unique_states:
                page.evaluate("([b, s]) => window.setBeat(b, s)", [beat_idx, speaker])
                page.wait_for_timeout(360)
                png_path = tdir / f"b{beat_idx:02d}_{speaker}.png"
                page.screenshot(path=str(png_path), type="png")
                state_files[(beat_idx, speaker)] = png_path
            browser.close()

        lines = []
        for beat_idx, speaker, seg_dur in segments:
            fp = state_files[(beat_idx, speaker)]
            lines.append(f"file '{fp}'")
            lines.append(f"duration {seg_dur:.3f}")
        # Repeat final file per ffmpeg concat demuxer spec
        last_fp = state_files[(segments[-1][0], segments[-1][1])]
        lines.append(f"file '{last_fp}'")
        concat_txt = tdir / "slides.txt"
        concat_txt.write_text("\n".join(lines), encoding="utf-8")

        subprocess.check_call([
            "ffmpeg", "-y",
            "-f", "concat", "-safe", "0", "-i", str(concat_txt),
            "-i", str(wav_path),
            "-vf", f"fps={fps},format=yuv420p",
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", "-preset", "ultrafast", "-tune", "stillimage", "-crf", "19",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-movflags", "+faststart", "-shortest", str(out_mp4),
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    sz_mb = out_mp4.stat().st_size / (1024 * 1024)
    print(
        f"[VIDEO] {series_name}/{out_mp4.name} -> {dur:.1f}s ({dur/60:.2f}m), "
        f"{sz_mb:.2f} MB ({len(unique_states)} PNGs, {len(segments)} segs in {time.time()-t0:.1f}s)",
        flush=True,
    )
    return out_mp4


def stitch_series(series_name: str) -> Path:
    vid_dir = BUILD_DIR / series_name / "video"
    mp4s = sorted(vid_dir.glob("ep[0-9][0-9]_*_v3_1080p.mp4"))
    if not mp4s:
        raise FileNotFoundError(f"No episode MP4s in {vid_dir}")
    out_full = vid_dir / f"{series_name}_full_compilation_1080p.mp4"
    list_file = vid_dir / "_concat.txt"
    list_file.write_text("\n".join(f"file '{m.resolve()}'" for m in mp4s), encoding="utf-8")
    subprocess.check_call([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart", str(out_full),
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    list_file.unlink(missing_ok=True)
    dur = ffprobe_duration(out_full)
    print(f"[STITCH] {out_full.name} -> {len(mp4s)} eps, {dur/60:.2f} min ({dur/3600:.2f} h)")
    return out_full


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--series", required=True)
    parser.add_argument("--ep", help="Episode number (e.g. 01)")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--stitch", action="store_true")
    parser.add_argument("--skip-existing", action="store_true")
    parser.add_argument("--theme", choices=("light", "dark"), default="light")
    parser.add_argument("--fps", type=int, default=24)
    args = parser.parse_args()

    if args.stitch:
        stitch_series(args.series)
        return

    scripts_dir = SERIES_DIR / args.series / "scripts"
    if args.all:
        targets = sorted(scripts_dir.glob("ep*.json"))
    elif args.ep:
        ep = str(args.ep).zfill(2)
        targets = sorted(scripts_dir.glob(f"ep{ep}*.json"))
    else:
        parser.error("Pass --ep, --all, or --stitch")

    for t in targets:
        out_mp4 = BUILD_DIR / args.series / "video" / f"{t.stem}_v3_1080p.mp4"
        if args.skip_existing and out_mp4.exists() and out_mp4.stat().st_size > 50000:
            print(f"[SKIP VIDEO] {out_mp4.name} already exists", flush=True)
            continue
        render_episode(args.series, t, theme=args.theme, fps=args.fps)


if __name__ == "__main__":
    main()
