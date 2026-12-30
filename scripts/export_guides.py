#!/usr/bin/env python3
"""
Auto-generate Layer-2 Learner Study Guides & Drop-In Series AGENTS.md Packs
from validated episode JSON scripts.

Usage:
    python3 scripts/export_guides.py --series s02_ai_assisted_building
"""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERIES_DIR = ROOT / "series"
ANGLE_TAG_RE = re.compile(r"<[^>]+>")


def clean_spoken(s: str) -> str:
    return re.sub(r"\s+", " ", ANGLE_TAG_RE.sub("", s)).strip()


def build_ep_md(data: dict) -> str:
    ep = str(data["ep_num"]).zfill(2)
    lens = data["ai_builder_lens"]
    attr = data.get("attribution")
    lines = [
        f"# {data['series_id'].upper()} Ep {ep}: {data['title']}",
        "",
        f"> **Series:** {data['series_title']} ({data['phase']})  ",
        f"> **Mental Model:** {data['mental_model']}  ",
        f"> **Target Runtime:** ~{round(data['estimated_duration_sec'] / 60.0, 1)} min",
    ]
    if attr:
        lines.append(
            f"> **Open-Source Reference & Credit:** Distilled from [{attr['repo']}]({attr['repo_url']}) by **{attr['creator']}**"
        )
    lines.extend([
        "",
        "---",
        "",
        "## 1. The Workplace Incident",
        "",
        data["corporate_hook"],
        "",
        "## 2. AI Default Trap vs. Production Rule",
        "",
        f"- **AI Default Trap:** {lens['ai_default_trap']}",
        f"- **Production Rule:** {lens['production_fix']}",
        "",
        "### Copy-Paste Prompt to Probe Your AI Before Generating Code",
        "",
        "```text",
        lens["prompt_to_probe_ai"],
        "```",
        "",
        "### Architecture / InfoSec Review Question",
        "",
        f"> {lens['arb_infosec_question']}",
        "",
        "### Drop-In `AGENTS.md` Rule",
        "",
        f"- **{data['series_id'].upper()}-{ep}:** {lens['agent_rule']}",
        "",
    ])
    if attr:
        lines.append("### Open-Source Attribution & Canonical Implementations")
        lines.append("")
        lines.append(
            f"Patterns in this episode are adapted from the open-source repository **[{attr['repo']}]({attr['repo_url']})** created by **{attr['creator']}**."
        )
        for ref in attr.get("references", []):
            lines.append(f"- [{ref['name']}]({ref['url']}) — {ref['note']}")
        lines.append("")
    lines.extend([
        "---",
        "",
        "## 3. Clean Transcript (Clara & Sam)",
        "",
    ])
    for act in data["acts"]:
        lines.append(f"### Act {act['act_num']}: {act['label']}")
        lines.append("")
        for t in act["turns"]:
            lines.append(f"**{t['speaker']}:** {clean_spoken(t['text'])}")
            lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--series", required=True)
    args = parser.parse_args()

    sdir = SERIES_DIR / args.series
    docs_dir = sdir / "docs"
    docs_dir.mkdir(parents=True, exist_ok=True)
    files = sorted((sdir / "scripts").glob("ep*.json"))
    if not files:
        raise SystemExit("No scripts found.")

    rules = []
    index_rows = []
    first = json.loads(files[0].read_text(encoding="utf-8"))
    series_attrs = {}

    for f in files:
        d = json.loads(f.read_text(encoding="utf-8"))
        ep = str(d["ep_num"]).zfill(2)
        md_name = f"ep{ep}_{d['slug']}.md"
        (docs_dir / md_name).write_text(build_ep_md(d), encoding="utf-8")
        lens = d["ai_builder_lens"]
        rules.append(f"- [ ] **{d['series_id'].upper()}-{ep} ({d['title']}):** {lens['agent_rule']}")
        index_rows.append(f"| `{ep}` | [{d['title']}](docs/{md_name}) | {d['phase']} | {lens['arb_infosec_question']} |")
        if d.get("attribution"):
            a = d["attribution"]
            series_attrs[a["repo"]] = a

    attr_lines = []
    if series_attrs:
        attr_lines.append("")
        for a in series_attrs.values():
            attr_lines.append(
                f"> **Open-Source Attribution:** Architectural patterns and canonical reference implementations credited to **{a['creator']}** and [{a['repo']}]({a['repo_url']})."
            )

    agents_md = [
        f"# AGENTS.md — {first['series_title']} Guardrails Pack",
        "",
        f"Drop these rules into your project's `AGENTS.md`, `CLAUDE.md`, or `.cursorrules` so your coding agent probes you on every {first['series_title']} risk before writing code.",
        *attr_lines,
        "",
        "## Mandatory Pre-Flight Checklist",
        "",
        *rules,
        "",
    ]
    (sdir / "AGENTS.md").write_text("\n".join(agents_md), encoding="utf-8")

    readme_md = [
        f"# {first['series_title']}",
        "",
        f"**Mental Model:** {first['mental_model']}",
        *attr_lines,
        "",
        "| Ep | Lesson Guide | Phase | Review Board Check |",
        "| :---: | :--- | :--- | :--- |",
        *index_rows,
        "",
    ]
    (sdir / "README.md").write_text("\n".join(readme_md), encoding="utf-8")
    print(f"[GUIDES] Generated {len(files)} study guides + AGENTS.md + README.md in {sdir}")


if __name__ == "__main__":
    main()
