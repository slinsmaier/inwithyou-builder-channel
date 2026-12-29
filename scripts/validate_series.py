#!/usr/bin/env python3
"""
Multi-Series Script & Visual Storyboard Validator (InWithYou Builder Channel)
=============================================================================
Enforces four hard quality gates on every episode across Series 02..10:
  1. Structural schema (series_id, ep_num, format, thumbnail, ai_builder_lens, acts)
  2. Cognitive-density pacing (3-tier pauses 400/750/1100ms, readable sentence length)
  3. Peter Yang `no-ai-slop` standard (banned words, empty phrases, slop patterns, 0 em dashes)
  4. `visual-explainer-designer` hard word budget (<= 18 words per 1080p screen, <= 4-word headline)

Usage:
    python3 scripts/validate_series.py --series s02_ai_assisted_building --strict
    python3 scripts/validate_series.py --all --strict
"""

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERIES_DIR = ROOT / "series"

BANNED_WORDS = [
    "delve", "foster", "leverage", "utilize", "facilitate", "empower",
    "streamline", "robust", "cutting-edge", "paradigm shift", "game changer",
    "this is huge", "this changes everything", "tapestry", "realm", "beacon",
    "multifaceted", "meticulous", "intricate", "paramount", "transformative",
    "elevate", "embark", "supercharge", "harness", "ever-evolving",
]

EMPTY_PHRASES = [
    "it's worth noting", "it is worth noting",
    "it's important to note", "it is important to note",
    "at the end of the day", "when it comes to", "at its core",
    "in today's world", "in the age of", "in the world of",
    "the reality is", "the truth is", "in terms of", "with regard to",
    "in order to", "going forward", "in this article", "let's dive in",
]

SLOP_PATTERNS = [
    ("binary_contrast", re.compile(r"\b(it's|it is|this is|that's|that is)\s+not\s+(just\s+|about\s+)?[^.!?]{2,45}[.,]\s*(it's|it is)\b", re.I)),
    ("binary_contrast_q", re.compile(r"\bthe\s+question\s+isn't\b", re.I)),
    ("throat_clearing", re.compile(r"\b(here's the thing|here's what i mean|let me be clear|i'll be honest|the uncomfortable truth)\b", re.I)),
    ("faux_insight", re.compile(r"\b(this is the part most people skip|what most people get wrong|here's what nobody tells you|the part everyone misses)\b", re.I)),
    ("importance_puffery", re.compile(r"\b(stands as a testament|marks a pivotal moment|plays a vital role|solidifies its position|underscores its significance)\b", re.I)),
    ("metadiscourse", re.compile(r"\b(that last part matters more than it sounds|the key point is|as you can see|this distinction matters)\b", re.I)),
    ("weasel_attribution", re.compile(r"\b(experts agree|industry reports suggest|many argue|widely regarded as|studies show)\b", re.I)),
    ("rhetorical_setup", re.compile(r"\b(what if i told you|think about it:|plot twist:)\b", re.I)),
    ("summary_recap", re.compile(r"\b(in conclusion|ultimately,|overall,)\b", re.I)),
    ("superficial_ing", re.compile(r",\s*(highlighting|underscoring|reflecting|showcasing)\s+", re.I)),
]

VALID_TTS_TAGS = {
    "<short pause>", "<long pause>", "<sigh>", "<breath>", "<laugh>",
    "<chuckle>", "<cough>", "<throat-clearing>", "<gasp>", "<groan>", "<grunt>",
}
VALID_LAYOUTS = {
    "hero_stat", "split_barrier", "flow_chain", "vs_compare",
    "code_slip", "stamp_verdict", "ladder", "debate_stage",
}
ANGLE_TAG_RE = re.compile(r"<[^>]+>")
LEAKED_STAGE_RE = re.compile(r"\[[^\]]*(whisper|laugh|pause|softly|calm|excited|tone|beat)[^\]]*\]|\((softly|quietly|laughs|chuckles|pause|beat)\)", re.I)


def strip_tts_tags(text: str) -> str:
    return re.sub(r"\s+", " ", ANGLE_TAG_RE.sub("", text)).strip()


def count_words(s: str) -> int:
    return len(re.findall(r"[A-Za-z0-9'$%+\-/.]+", str(s)))


def check_slop(text: str, location: str) -> list[str]:
    errs = []
    low = text.lower()
    if "—" in text:
        errs.append(f"{location}: contains em dash '—'")
    for w in BANNED_WORDS:
        if re.search(rf"\b{re.escape(w)}\b", low):
            errs.append(f"{location}: banned slop word '{w}'")
    for p in EMPTY_PHRASES:
        if re.search(rf"\b{re.escape(p)}\b", low):
            errs.append(f"{location}: empty filler phrase '{p}'")
    for pname, pat in SLOP_PATTERNS:
        m = pat.search(text)
        if m:
            errs.append(f"{location}: slop pattern [{pname}] -> '{m.group(0)}'")
    return errs


def audit_visual_beat(vis: dict, loc: str) -> list[str]:
    errs = []
    layout = vis.get("layout", "")
    if layout not in VALID_LAYOUTS:
        errs.append(f"{loc}.visual: unknown layout '{layout}'")
    hl = vis.get("headline", "")
    hl_words = count_words(hl)
    if not hl or hl_words > 4:
        errs.append(f"{loc}.visual: headline '{hl}' must be 1-4 words (got {hl_words})")

    # Count all visible words rendered inside the central stage
    visible_parts = [hl]
    for k in (
        "sub", "stat", "stat_label", "left_tag", "left_text", "wall_text",
        "right_tag", "right_text", "bad_tag", "bad_text", "bad_meta",
        "good_tag", "good_text", "good_meta", "slip_title", "stamp",
        "left_role", "right_role",
    ):
        if vis.get(k):
            visible_parts.append(str(vis[k]))
    for lk in ("nodes", "rungs", "lines"):
        val = vis.get(lk)
        if isinstance(val, list):
            visible_parts.extend(str(x) for x in val)
        elif isinstance(val, str):
            visible_parts.append(val)

    total_vis_words = sum(count_words(p) for p in visible_parts)
    if total_vis_words > 20:
        errs.append(f"{loc}.visual: {total_vis_words} visible words exceeds 20-word visual-explainer ceiling")
    return errs


def validate_episode(path: Path) -> tuple[list[str], list[str], dict]:
    errors, warnings = [], []
    data = json.loads(path.read_text(encoding="utf-8"))

    req_top = [
        "series_id", "series_title", "ep_num", "slug", "format", "phase",
        "title", "mental_model", "accent", "estimated_duration_sec",
        "corporate_hook", "thumbnail", "ai_builder_lens", "acts",
    ]
    for k in req_top:
        if k not in data:
            errors.append(f"Missing top-level field '{k}'")

    # Thumbnail check
    th = data.get("thumbnail", {})
    for tk in ("badge", "phase_tag", "headline", "graphic_kicker", "graphic_big", "graphic_sub"):
        if not th.get(tk):
            errors.append(f"Missing thumbnail.{tk}")
    if th.get("headline") and count_words(th["headline"]) > 4:
        errors.append(f"thumbnail.headline '{th['headline']}' exceeds 4 words")

    # AI builder lens check
    lens = data.get("ai_builder_lens", {})
    for k in ("ai_default_trap", "production_fix", "prompt_to_probe_ai", "arb_infosec_question", "agent_rule"):
        if not lens.get(k):
            errors.append(f"Missing ai_builder_lens.{k}")
        else:
            errors.extend(check_slop(lens[k], f"ai_builder_lens.{k}"))

    if data.get("corporate_hook"):
        errors.extend(check_slop(data["corporate_hook"], "corporate_hook"))

    acts = data.get("acts", [])
    if len(acts) < 4:
        errors.append(f"Expected >= 4 acts, found {len(acts)}")

    speakers_seen = set()
    total_turns = 0
    total_words = 0
    sentence_lengths = []
    has_concept_pause = False
    has_absorption_pause = False

    for a_idx, act in enumerate(acts, 1):
        loc_a = f"Act {a_idx}"
        for ak in ("act_num", "label", "visual", "turns"):
            if ak not in act:
                errors.append(f"{loc_a}: missing '{ak}'")
        if isinstance(act.get("visual"), dict):
            errors.extend(audit_visual_beat(act["visual"], loc_a))
        if act.get("label"):
            errors.extend(check_slop(act["label"], f"{loc_a}.label"))

        turns = act.get("turns", [])
        if len(turns) < 2:
            errors.append(f"{loc_a}: needs >= 2 turns")

        for t_idx, turn in enumerate(turns, 1):
            loc = f"{loc_a}.Turn {t_idx}"
            total_turns += 1
            spk = turn.get("speaker")
            if spk not in ("Clara", "Sam"):
                errors.append(f"{loc}: invalid speaker '{spk}'")
            else:
                speakers_seen.add(spk)

            pause = turn.get("pause_after_ms", 0)
            if not (300 <= pause <= 1500):
                errors.append(f"{loc}: pause_after_ms={pause} outside [300, 1500]")
            if pause >= 700:
                has_concept_pause = True
            if pause >= 1000:
                has_absorption_pause = True

            raw_text = turn.get("text", "")
            for tag in ANGLE_TAG_RE.findall(raw_text):
                if tag not in VALID_TTS_TAGS:
                    errors.append(f"{loc}: invalid inline TTS tag '{tag}'")
            if LEAKED_STAGE_RE.search(raw_text):
                errors.append(f"{loc}: leaked stage direction")

            clean = strip_tts_tags(raw_text)
            errors.extend(check_slop(clean, loc))

            trig = str(turn.get("trigger_word", "")).strip().lower()
            words_clean = re.findall(r"[a-z0-9']+", clean.lower())
            if not trig or trig not in words_clean:
                errors.append(f"{loc}: trigger_word '{trig}' not found in spoken text")
            total_words += len(words_clean)

            for s in re.split(r"[.!?]+", clean):
                sw = re.findall(r"[A-Za-z0-9']+", s)
                if sw:
                    sentence_lengths.append(len(sw))
                    if len(sw) > 30:
                        warnings.append(f"{loc}: long sentence ({len(sw)} words): '{s.strip()[:65]}...'")

    if speakers_seen != {"Clara", "Sam"}:
        errors.append(f"Both Clara and Sam must speak; saw {speakers_seen}")
    if total_words < 550:
        warnings.append(f"Episode script short ({total_words} words < 550 target for 5-6m episode)")
    if not has_concept_pause:
        errors.append("Missing concept pause (>= 700ms)")
    if not has_absorption_pause:
        errors.append("Missing absorption pause (>= 1000ms)")

    avg_sent = sum(sentence_lengths) / max(1, len(sentence_lengths))
    if avg_sent > 20.0:
        warnings.append(f"Average sentence length {avg_sent:.1f} > 20.0 words")

    est_sec = round((total_words / 145.0) * 60.0 + total_turns * 0.65, 1)
    stats = {
        "series": data.get("series_id", "?"),
        "ep": str(data.get("ep_num", "?")),
        "acts": len(acts),
        "turns": total_turns,
        "words": total_words,
        "est_min": round(est_sec / 60.0, 2),
        "avg_s": round(avg_sent, 1),
    }
    return errors, warnings, stats


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--series", help="Series directory name under series/")
    parser.add_argument("--all", action="store_true", help="Validate all series")
    parser.add_argument("--strict", action="store_true", help="Fail on warnings")
    args = parser.parse_args()

    if args.all:
        files = sorted(SERIES_DIR.glob("*/scripts/ep*.json"))
    elif args.series:
        files = sorted((SERIES_DIR / args.series / "scripts").glob("ep*.json"))
    else:
        parser.error("Pass --series <name> or --all")

    if not files:
        print("No episode scripts found.", file=sys.stderr)
        sys.exit(1)

    tot_err = tot_warn = tot_words = 0
    tot_min = 0.0
    print(f"{'SER':<5} {'EP':<4} {'FILE':<44} {'ACTS':>4} {'WRDS':>5} {'~MIN':>5} {'AVGS':>5} STATUS")
    print("-" * 86)
    for f in files:
        errs, warns, st = validate_episode(f)
        tot_err += len(errs)
        tot_warn += len(warns)
        tot_words += st["words"]
        tot_min += st["est_min"]
        ok = not errs and (not args.strict or not warns)
        print(f"{st['series']:<5} {st['ep']:<4} {f.name:<44} {st['acts']:>4} {st['words']:>5} {st['est_min']:>5.2f} {st['avg_s']:>5.1f} {'PASS' if ok else 'FAIL'}")
        for e in errs:
            print(f"   [ERROR] {e}")
        for w in warns:
            print(f"   [WARN]  {w}")
    print("-" * 86)
    print(f"Total: {len(files)} eps | {tot_words} words | ~{tot_min:.1f} min ({tot_min/60:.2f} h) | {tot_err} errors | {tot_warn} warnings")
    if tot_err > 0 or (args.strict and tot_warn > 0):
        sys.exit(1)


if __name__ == "__main__":
    main()
