#!/usr/bin/env python3
"""
Multi-Series Cinema v3 1080p MP4 Renderer (InWithYou Builder Channel)
=====================================================================
High-throughput concat-demuxer 1920x1080 @ 24fps H.264/AAC renderer driving
`engine/cinema_v3_engine.html` via Playwright + ffmpeg (`-tune stillimage`).

Optimizations for 25-hour channel throughput:
  1. Single shared headless Chromium browser across all episodes in `--all`.
  2. Converts RGB -> yuv420p BEFORE `fps=24` duplication (2.5-3x faster, half the RAM).
  3. Parallel ffmpeg encoding across CPU workers (`--workers 2` default) with atomic
     `.tmp.mp4` -> rename so interrupted runs never leave corrupt outputs.

Usage:
    python3 scripts/render_video.py --series s02_ai_assisted_building --ep 01
    python3 scripts/render_video.py --series s02_ai_assisted_building --all --skip-existing
    python3 scripts/render_video.py --series s02_ai_assisted_building --stitch
"""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
import shutil
import subprocess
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


def encode_job(job: dict) -> Path:
    t0 = time.time()
    tmp_dir = Path(job["tmp_dir"])
    out_mp4 = Path(job["out_mp4"])
    tmp_mp4 = out_mp4.with_suffix(".tmp.mp4")
    try:
        subprocess.check_call([
            "ffmpeg", "-y",
            "-threads", str(job["threads"]),
            "-f", "concat", "-safe", "0", "-i", str(job["concat_txt"]),
            "-i", str(job["wav_path"]),
            "-vf", f"format=yuv420p,fps={job['fps']}",
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", "-preset", "ultrafast", "-tune", "stillimage",
            "-g", str(job["fps"] * 10), "-crf", "20",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-movflags", "+faststart", "-shortest", str(tmp_mp4),
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        tmp_mp4.replace(out_mp4)
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)
        tmp_mp4.unlink(missing_ok=True)

    sz_mb = out_mp4.stat().st_size / (1024 * 1024)
    dur = job["dur"]
    print(
        f"[VIDEO] {job['series_name']}/{out_mp4.name} -> {dur:.1f}s ({dur/60:.2f}m), "
        f"{sz_mb:.2f} MB ({job['n_pngs']} PNGs, {job['n_segs']} segs, enc {time.time()-t0:.1f}s)",
        flush=True,
    )
    return out_mp4


def render_batch(series_name: str, targets: list[Path], theme: str = "light", fps: int = 24, workers: int = 2) -> None:
    if not targets:
        return
    exe = find_browser()
    launch_kwargs = {"args": ["--no-sandbox", "--disable-setuid-sandbox", "--disable-dev-shm-usage", "--disable-gpu"]}
    if exe:
        launch_kwargs["executable_path"] = exe

    threads_per_job = max(1, (os.cpu_count() or 4) // max(1, workers))
    futures = []

    with ThreadPoolExecutor(max_workers=workers) as pool:
        with sync_playwright() as p:
            browser = p.chromium.launch(**launch_kwargs)
            page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
            page.goto(f"file://{ENGINE_HTML.resolve()}?video=1&theme={theme}", wait_until="load")
            page.evaluate("() => Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 3000))])")

            for script_path in targets:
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

                tdir = Path(tempfile.mkdtemp(prefix=f"vid_{stem}_"))
                state_files: dict[tuple[int, str], Path] = {}

                page.evaluate("spec => window.LOAD_SCENE(spec)", scene_spec)
                page.wait_for_timeout(80)
                for beat_idx, speaker in unique_states:
                    page.evaluate("([b, s]) => window.setBeat(b, s)", [beat_idx, speaker])
                    page.wait_for_timeout(160)
                    png_path = tdir / f"b{beat_idx:02d}_{speaker}.png"
                    page.screenshot(path=str(png_path), type="png")
                    state_files[(beat_idx, speaker)] = png_path

                lines = []
                for beat_idx, speaker, seg_dur in segments:
                    fp = state_files[(beat_idx, speaker)]
                    lines.append(f"file '{fp}'")
                    lines.append(f"duration {seg_dur:.3f}")
                last_fp = state_files[(segments[-1][0], segments[-1][1])]
                lines.append(f"file '{last_fp}'")
                concat_txt = tdir / "slides.txt"
                concat_txt.write_text("\n".join(lines), encoding="utf-8")

                job = {
                    "series_name": series_name,
                    "tmp_dir": str(tdir),
                    "concat_txt": str(concat_txt),
                    "wav_path": str(wav_path),
                    "out_mp4": str(out_mp4),
                    "dur": dur,
                    "fps": fps,
                    "threads": threads_per_job,
                    "n_pngs": len(unique_states),
                    "n_segs": len(segments),
                }
                futures.append(pool.submit(encode_job, job))

            browser.close()

        for fut in as_completed(futures):
            fut.result()


def stitch_series(series_name: str) -> Path:
    vid_dir = BUILD_DIR / series_name / "video"
    mp4s = sorted(vid_dir.glob("ep[0-9][0-9]_*_v3_1080p.mp4"))
    if not mp4s:
        raise FileNotFoundError(f"No episode MP4s in {vid_dir}")
    out_full = vid_dir / f"{series_name}_full_compilation_1080p.mp4"
    tmp_full = out_full.with_suffix(".tmp.mp4")
    list_file = vid_dir / "_concat.txt"
    list_file.write_text("\n".join(f"file '{m.resolve()}'" for m in mp4s), encoding="utf-8")
    subprocess.check_call([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
        "-c", "copy", "-movflags", "+faststart", str(tmp_full),
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    tmp_full.replace(out_full)
    list_file.unlink(missing_ok=True)
    dur = ffprobe_duration(out_full)
    print(f"[STITCH] {out_full.name} -> {len(mp4s)} eps, {dur/60:.2f} min ({dur/3600:.2f} h)", flush=True)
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
    parser.add_argument("--workers", type=int, default=2)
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

    todo = []
    for t in targets:
        out_mp4 = BUILD_DIR / args.series / "video" / f"{t.stem}_v3_1080p.mp4"
        if args.skip_existing and out_mp4.exists() and out_mp4.stat().st_size > 100000:
            print(f"[SKIP VIDEO] {out_mp4.name} already exists", flush=True)
            continue
        todo.append(t)

    render_batch(args.series, todo, theme=args.theme, fps=args.fps, workers=args.workers)


if __name__ == "__main__":
    main()
