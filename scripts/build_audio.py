#!/usr/bin/env python3
"""
Multi-Series Content Voice Audio & Word-Cue Pipeline (InWithYou Builder Channel)
================================================================================
Locked Content Voice (High-Reliability Neural Pair):
  - Clara (Principal Architect): en-US-AvaMultilingualNeural
  - Sam (Corporate Builder):     en-US-BrianMultilingualNeural

Synthesizes segments concurrently (Semaphore=4), applies deterministic 3-tier
cognitive-density pauses (400 / 750 / 1100ms), enterprise pronunciation rules,
broadcast loudness normalization (-16 LUFS), and emits mastered WAV + 96kbps MP3
+ exact cue sheets (`series/<series>/cues/`).
"""

import argparse
import asyncio
import json
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
SERIES_DIR = ROOT / "series"
BUILD_DIR = ROOT / "build"

VOICE_CLARA = "en-US-AvaMultilingualNeural"
VOICE_SAM = "en-US-BrianMultilingualNeural"
VOICE_FALLBACKS = {
    VOICE_CLARA: [VOICE_CLARA, "en-US-AvaNeural", "en-US-EmmaMultilingualNeural"],
    VOICE_SAM: [VOICE_SAM, "en-US-BrianNeural", "en-US-GuyNeural"],
}

ANGLE_TAG_RE = re.compile(r"<[^>]+>")
PAUSE_SPLIT_RE = re.compile(r"(<short pause>|<long pause>)", re.IGNORECASE)

PRONUNCIATION_MAP = [
    (re.compile(r"\bInfoSec\b", re.IGNORECASE), "info seck"),
    (re.compile(r"\bFinOps\b", re.IGNORECASE), "fin ops"),
    (re.compile(r"\bAuthN\b"), "Auth-N"),
    (re.compile(r"\bAuthZ\b"), "Auth-Z"),
    (re.compile(r"\bRBAC\b"), "R-back"),
    (re.compile(r"\bSCIM\b"), "skim"),
    (re.compile(r"\bSOC2\b|\bSOC 2\b"), "sock two"),
    (re.compile(r"\bGDPR\b"), "G-D-P-R"),
    (re.compile(r"\bPII\b"), "P-I-I"),
    (re.compile(r"\bPRDs\b"), "P-R-Ds"),
    (re.compile(r"\bPRD\b"), "P-R-D"),
    (re.compile(r"\bPRs\b"), "P-Rs"),
    (re.compile(r"\bCI/CD\b"), "C-I C-D"),
    (re.compile(r"\bMCP\b"), "M-C-P"),
    (re.compile(r"\bRAG\b"), "rag"),
    (re.compile(r"\bLLM\b"), "L-L-M"),
    (re.compile(r"\bLLMs\b"), "L-L-Ms"),
    (re.compile(r"\bAGENTS\.md\b"), "agents dot M-D"),
    (re.compile(r"\bCLAUDE\.md\b"), "Claude dot M-D"),
    (re.compile(r"\bSPEC\.md\b"), "spec dot M-D"),
    (re.compile(r"\bPROGRESS\.md\b"), "progress dot M-D"),
    (re.compile(r"\bJSONB\b"), "JSON-B"),
    (re.compile(r"\bJSON\b"), "jay-sahn"),
    (re.compile(r"\bSQL\b"), "sequel"),
    (re.compile(r"\bIDOR\b"), "I-D-O-R"),
    (re.compile(r"\bHttpOnly\b"), "HTTP-Only"),
    (re.compile(r"\bSameSite\b"), "Same-Site"),
    (re.compile(r"\bDevTools\b"), "Dev Tools"),
    (re.compile(r"\bOAuth\b"), "oh-auth"),
    (re.compile(r"\bSSO\b"), "S-S-O"),
    (re.compile(r"\bJWT\b"), "J-W-T"),
    (re.compile(r"\bJWTs\b"), "J-W-Ts"),
    (re.compile(r"\bAPI\b"), "A-P-I"),
    (re.compile(r"\bAPIs\b"), "A-P-Is"),
    (re.compile(r"\bERP\b"), "E-R-P"),
    (re.compile(r"\bCRM\b"), "C-R-M"),
    (re.compile(r"\bARB\b"), "A-R-B"),
    (re.compile(r"\bSLA\b"), "S-L-A"),
    (re.compile(r"\bSLOs\b"), "S-L-Os"),
    (re.compile(r"\bSLO\b"), "S-L-O"),
]


def prep_tts_text(text: str) -> str:
    s = ANGLE_TAG_RE.sub("", text)
    s = re.sub(r"\s+", " ", s).strip()
    for pat, repl in PRONUNCIATION_MAP:
        s = pat.sub(repl, s)
    return s


def ffprobe_duration(path: Path) -> float:
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path),
    ]).decode().strip()
    return float(out)


def make_silence_wav(ms: int, out_wav: Path, sr: int = 24000) -> None:
    subprocess.check_call([
        "ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r={sr}:cl=mono",
        "-t", f"{ms / 1000.0:.3f}", "-c:a", "pcm_s16le", str(out_wav),
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


async def synth_segment_mp3(text: str, voice: str, out_mp3: Path, sem: asyncio.Semaphore, retries: int = 3) -> None:
    candidates = VOICE_FALLBACKS.get(voice, [voice])
    last_exc = None
    async with sem:
        for cand in candidates:
            for attempt in range(1, retries + 1):
                try:
                    comm = edge_tts.Communicate(text=text, voice=cand, rate="+0%")
                    await asyncio.wait_for(comm.save(str(out_mp3)), timeout=18.0)
                    if out_mp3.exists() and out_mp3.stat().st_size > 200:
                        return
                except Exception as exc:
                    last_exc = exc
                    print(f"  [TTS RETRY] {cand} attempt {attempt}: {type(exc).__name__}", flush=True)
                    await asyncio.sleep(0.6 * attempt)
    raise last_exc or RuntimeError(f"Failed TTS for {voice}")


def mp3_to_wav(mp3_path: Path, wav_path: Path, sr: int = 24000) -> None:
    subprocess.check_call([
        "ffmpeg", "-y", "-i", str(mp3_path),
        "-ac", "1", "-ar", str(sr), "-c:a", "pcm_s16le", str(wav_path),
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


async def synthesize_episode(series_name: str, script_path: Path) -> dict:
    t0 = time.time()
    data = json.loads(script_path.read_text(encoding="utf-8"))
    ep_num = str(data["ep_num"]).zfill(2)
    slug = data["slug"]
    out_audio_dir = BUILD_DIR / series_name / "audio"
    out_cues_dir = SERIES_DIR / series_name / "cues"
    out_audio_dir.mkdir(parents=True, exist_ok=True)
    out_cues_dir.mkdir(parents=True, exist_ok=True)

    stem = f"ep{ep_num}_{slug}"
    final_wav = out_audio_dir / f"{stem}.wav"
    final_mp3 = out_audio_dir / f"{stem}.mp3"
    cue_path = out_cues_dir / f"ep{ep_num}_cues.json"

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        plan = []  # list of dicts: kind ('silence'|'speech'), act_num, turn_idx, ...
        seg_idx = 0

        # Lead-in silence
        plan.append({"kind": "silence", "ms": 350, "wav": tmp_dir / "lead.wav", "meta": None})

        for act in data["acts"]:
            act_num = int(act["act_num"])
            for t_i, turn in enumerate(act["turns"]):
                spk = turn["speaker"]
                voice = VOICE_CLARA if spk == "Clara" else VOICE_SAM
                parts = PAUSE_SPLIT_RE.split(turn["text"])
                is_first = True
                for part in parts:
                    part_low = part.strip().lower()
                    if not part_low:
                        continue
                    if part_low == "<short pause>":
                        plan.append({"kind": "silence", "ms": 420, "wav": tmp_dir / f"seg_{seg_idx:04d}.wav", "meta": None})
                        seg_idx += 1
                    elif part_low == "<long pause>":
                        plan.append({"kind": "silence", "ms": 850, "wav": tmp_dir / f"seg_{seg_idx:04d}.wav", "meta": None})
                        seg_idx += 1
                    else:
                        spoken = prep_tts_text(part)
                        if not spoken:
                            continue
                        plan.append({
                            "kind": "speech",
                            "text": spoken,
                            "voice": voice,
                            "mp3": tmp_dir / f"seg_{seg_idx:04d}.mp3",
                            "wav": tmp_dir / f"seg_{seg_idx:04d}.wav",
                            "meta": {
                                "act_num": act_num,
                                "turn_key": f"{act_num}:{t_i}",
                                "is_turn_start": is_first,
                                "speaker": spk,
                                "trigger_word": turn.get("trigger_word", ""),
                                "pause_after_ms": int(turn.get("pause_after_ms", 400)),
                            },
                        })
                        is_first = False
                        seg_idx += 1

                pause_ms = int(turn.get("pause_after_ms", 400))
                plan.append({"kind": "silence", "ms": pause_ms, "wav": tmp_dir / f"seg_{seg_idx:04d}.wav", "meta": None})
                seg_idx += 1

        plan.append({"kind": "silence", "ms": 600, "wav": tmp_dir / "tail.wav", "meta": None})

        # Synthesize speech segments gently (2-way avoids Edge TTS burst throttling)
        sem = asyncio.Semaphore(2)
        tasks = [
            synth_segment_mp3(item["text"], item["voice"], item["mp3"], sem)
            for item in plan if item["kind"] == "speech"
        ]
        await asyncio.gather(*tasks)

        # Convert MP3s & generate silences, measuring exact timings
        concat_files = []
        cursor_sec = 0.0
        act_starts_map = {}
        turns_map = {}
        turn_order = []

        for item in plan:
            if item["kind"] == "silence":
                make_silence_wav(item["ms"], item["wav"])
                dur = item["ms"] / 1000.0
            else:
                mp3_to_wav(item["mp3"], item["wav"])
                dur = ffprobe_duration(item["wav"])
                m = item["meta"]
                if m["act_num"] not in act_starts_map:
                    act_starts_map[m["act_num"]] = round(cursor_sec, 3)
                tk = m["turn_key"]
                if tk not in turns_map:
                    turns_map[tk] = {
                        "act_num": m["act_num"],
                        "speaker": m["speaker"],
                        "trigger_word": m["trigger_word"],
                        "start": round(cursor_sec, 3),
                        "end": round(cursor_sec + dur, 3),
                        "pause_after_ms": m["pause_after_ms"],
                    }
                    turn_order.append(tk)
                else:
                    turns_map[tk]["end"] = round(cursor_sec + dur, 3)
            concat_files.append(item["wav"])
            cursor_sec += dur

        list_txt = tmp_dir / "concat.txt"
        list_txt.write_text("\n".join(f"file '{p}'" for p in concat_files), encoding="utf-8")
        raw_wav = tmp_dir / "raw.wav"
        subprocess.check_call([
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_txt),
            "-c:a", "pcm_s16le", str(raw_wav),
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        subprocess.check_call([
            "ffmpeg", "-y", "-i", str(raw_wav),
            "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
            "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", str(final_wav),
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        subprocess.check_call([
            "ffmpeg", "-y", "-i", str(final_wav),
            "-c:a", "libmp3lame", "-b:a", "96k", str(final_mp3),
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    actual_dur = round(ffprobe_duration(final_wav), 3)
    act_starts = [act_starts_map.get(int(a["act_num"]), 0.0) for a in data["acts"]]
    cue_obj = {
        "series_id": data["series_id"],
        "ep_num": ep_num,
        "slug": slug,
        "title": data["title"],
        "voices": {"Clara": VOICE_CLARA, "Sam": VOICE_SAM},
        "duration_sec": actual_dur,
        "act_starts": act_starts,
        "acts": [
            {"act_num": a["act_num"], "label": a["label"], "start_sec": act_starts[i]}
            for i, a in enumerate(data["acts"])
        ],
        "turns": [turns_map[tk] for tk in turn_order],
    }
    cue_path.write_text(json.dumps(cue_obj, indent=2), encoding="utf-8")
    print(f"[AUDIO] {series_name}/{stem} -> {actual_dur:.1f}s ({actual_dur/60:.2f}m) in {time.time()-t0:.1f}s", flush=True)
    return cue_obj


async def main_async(args) -> None:
    scripts_dir = SERIES_DIR / args.series / "scripts"
    if args.all:
        targets = sorted(scripts_dir.glob("ep*.json"))
    else:
        ep = str(args.ep).zfill(2)
        targets = sorted(scripts_dir.glob(f"ep{ep}*.json"))
    if not targets:
        print(f"No matching scripts in {scripts_dir}", file=sys.stderr)
        sys.exit(1)
    for t in targets:
        ep = t.name[2:4]
        out_wav = BUILD_DIR / args.series / "audio" / f"{t.stem}.wav"
        cue_p = SERIES_DIR / args.series / "cues" / f"ep{ep}_cues.json"
        if args.skip_existing and out_wav.exists() and cue_p.exists():
            print(f"[SKIP AUDIO] {t.stem} already exists", flush=True)
            continue
        await synthesize_episode(args.series, t)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--series", required=True)
    parser.add_argument("--ep", help="Episode number (e.g. 01)")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--skip-existing", action="store_true")
    args = parser.parse_args()
    if not args.all and not args.ep:
        parser.error("Provide --ep <num> or --all")
    asyncio.run(main_async(args))


if __name__ == "__main__":
    main()
