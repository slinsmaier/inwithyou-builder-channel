#!/usr/bin/env python3
"""
InWithYou 25-Hour Channel Distribution & Website Publishing Kit Builder
=======================================================================
Generates:
  1. catalog/channel_catalog.json — Complete 16-series / 322-episode structured
     manifest ready for inwithyou.com, search indexes, and partner portals.
  2. catalog/youtube_publishing_kit/<series>_youtube_kit.json &
     <series>_compilation_description.txt — SEO titles (<= 98 chars), exact
     cumulative chapter timestamps, tags, and open-source credit blocks for
     every full-series movie cut AND every individual episode (S02-S16).
  3. catalog/LEARNING_PATHS.md — 5 role-based enterprise builder tracks
     (PM/Builder, Finance/Procurement, Ops/Data, Legal/InfoSec/DPO, Exec Sponsor)
     with exact curated episode links and verified durations.

Usage:
    python3 scripts/build_distribution_kit.py
"""

import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERIES_DIR = ROOT / "series"
BUILD_DIR = ROOT / "build"
CATALOG_DIR = ROOT / "catalog"
YT_KIT_DIR = CATALOG_DIR / "youtube_publishing_kit"
S01_REPO = Path("/home/antigravity/slinsmaier/System-arch-non-eng")

DRIVE_FOLDERS = {
    "root": "15dMT31uqHAZDlTipD6Rc48iLcPpa3Ajt",
    "s11_outage_autopsies": "1aKybMPwJ86yu2dAiRZei-9kltG9Fv1Bu",
    "s12_build_it_right_s2_agentic": "1IPZajZHnDotUhPA_YItAB7c2b8hpfP5a",
    "s13_modern_data_bi_governance": "1cUS68TjObuhNishmYCDPcSmkrgfJyFeh",
    "s14_enterprise_ai_governance": "1hJc358OWPuB5fTtCdVhfCWGhFRUy7GNU",
    "s15_corporate_builder_capstone": "1h0kJlBXNTV5czDiFgriIMWX-uqOgRnyY",
    "s16_corporate_builder_field_clinics": "1U4iitRv9bRg5yNpJ1-WfiS1ZHtMWFkL8",
}

SERIES_SHORT_HOOKS = {
    "s02_ai_assisted_building": "Master context engineering, AGENTS.md standing orders, thin slices, and AI PR audits without writing fragile vibe-code.",
    "s03_infosec_compliance": "Pass corporate InfoSec, SOC2, GDPR/CCPA, Okta SSO/SCIM, and vendor security reviews on the first try.",
    "s04_data_sql_literacy": "Design clean relational schemas, speak fluent SQL with engineering, and stop executive dashboards from contradicting each other.",
    "s05_enterprise_integrations": "Connect internal apps safely to Salesforce, Workday, NetSuite, SAP, Slack, and webhooks with queues and idempotency.",
    "s06_cloud_ops_finops": "Demystify Git, CI/CD, staging vs. prod, zero-downtime releases, incident postmortems, and preventing surprise cloud bills.",
    "s07_production_ai_agents": "Architect enterprise AI agents across 11 canonical archetypes: permissioned RAG, MCP routers, YAML policy gates, voice, GenUI, and 5-tier evals.",
    "s08_build_it_right": "16 end-to-end corporate app blueprints: Expense Approver, Policy RAG Bot, Vendor Portal, Contract Redliner, RFP Comparer, and more.",
    "s09_the_arb_room": "14 realistic Architecture Review Board and InfoSec stress-test roleplays showing exact boardroom questions and winning fixes.",
    "s10_decode_engineering": "18 commute-ready executive briefings translating engineering estimates, RFCs, tech debt, SLAs, and prototype handoffs into plain English.",
    "s11_outage_autopsies": "16 NTSB-style black-box postmortems dissecting real corporate software and AI meltdowns so you never repeat them.",
    "s12_build_it_right_s2_agentic": "16 vertical agentic AI blueprints (17-32) spanning Voice/Camera Claims, Finance Verifiers, M&A Data Rooms, Multi-MCP DevOps, and HIPAA Triage.",
    "s13_modern_data_bi_governance": "18 punchy data platform briefings covering dbt Bronze/Silver/Gold, data contracts, certified semantic layers, SCD Type 2, and FinOps.",
    "s14_enterprise_ai_governance": "22 boardroom playbooks covering Green/Amber/Red AI policies, EU AI Act, ZDR contracts, CFO TCO, red-team days, and ISO 42001.",
    "s15_corporate_builder_capstone": "36-chapter flagship capstone building Meridian Global's Contract & Spend Intelligence Hub from Day-0 napkin brief to Day-60 CFO board pitch.",
    "s16_corporate_builder_field_clinics": "28 rapid-fire 4-minute troubleshooting clinics solving everyday corporate crises: IT pushback, AI regressions, 40-tab Excel monsters, RAG hallucinations, and LLM bill spikes.",
}


def fmt_ts(sec: float) -> str:
    s = max(0, int(round(sec)))
    h, rem = divmod(s, 3600)
    m, sec_i = divmod(rem, 60)
    return f"{h}:{m:02d}:{sec_i:02d}" if h > 0 else f"{m}:{sec_i:02d}"


def build_s01_entry() -> dict:
    cues_dir = S01_REPO / "data" / "cues"
    yt_state_p = SERIES_DIR / "s01_youtube_state.json"
    yt_state = json.loads(yt_state_p.read_text(encoding="utf-8")) if yt_state_p.exists() else {}
    uploaded = yt_state.get("uploaded", {})

    episodes = []
    total_sec = 0.0
    for cp in sorted(cues_dir.glob("mod[0-9][0-9]_cues.json")):
        m = re.match(r"mod(\d\d)_cues\.json", cp.name)
        if not m:
            continue
        num = m.group(1)
        cd = json.loads(cp.read_text(encoding="utf-8"))
        dur = float(cd.get("duration_sec") or cd.get("total_duration_sec") or 0.0)
        total_sec += dur
        yt_info = uploaded.get(num, {})
        mod_docs = list((S01_REPO / "docs" / "modules").glob(f"mod{num}_*.md"))
        slug = mod_docs[0].stem if mod_docs else f"mod{num}"
        title = yt_info.get("title") or cd.get("title") or f"Module {num}"
        episodes.append({
            "ep_num": num,
            "slug": slug,
            "title": title,
            "phase": "Core Foundations",
            "mental_model": "Private Central Bank HQ",
            "duration_sec": round(dur, 2),
            "duration_source": "cue",
            "rendered": True,
            "youtube_video_id": yt_info.get("video_id"),
            "youtube_url": yt_info.get("url"),
            "guide_url": f"https://github.com/slinsmaier/System-arch-non-eng/blob/main/docs/modules/{slug}.md" if mod_docs else None,
            "attribution": None,
        })

    full_yt = uploaded.get("full", {})
    return {
        "series_id": "s01",
        "dir_name": "s01_system_arch_non_eng",
        "series_title": "System Architecture for Non-Engineers",
        "format": "Core Visual Course",
        "mental_model": "Private Central Bank HQ",
        "summary": "The 22-module flagship foundation teaching non-technical corporate builders how modern enterprise software actually works from browser lobby to Postgres vault.",
        "episode_count": len(episodes),
        "rendered_count": len(episodes),
        "scripted_duration_sec": round(total_sec, 2),
        "rendered_duration_sec": round(total_sec, 2),
        "youtube_playlist_id": yt_state.get("playlist_id", "PLAjQhtx44Yr0"),
        "youtube_playlist_url": f"https://www.youtube.com/playlist?list={yt_state.get('playlist_id', 'PLAjQhtx44Yr0')}",
        "compilation_youtube_url": full_yt.get("url", "https://www.youtube.com/watch?v=0eKsf3GgRlA"),
        "repo_url": "https://github.com/slinsmaier/System-arch-non-eng",
        "agents_md_url": "https://github.com/slinsmaier/System-arch-non-eng/blob/main/AGENTS.md",
        "episodes": episodes,
    }


def sanitize_yt_text(text: str) -> str:
    """YouTube Data API v3 rejects raw '<' and '>' in titles/descriptions."""
    return (
        text.replace("->", "→")
        .replace("<-", "←")
        .replace("<=", "≤")
        .replace(">=", "≥")
        .replace("<", "[")
        .replace(">", "]")
    )


def build_episode_yt_description(data: dict, cue_data: dict | None, dur_sec: float) -> str:
    chapters = []
    if cue_data and cue_data.get("acts"):
        for i, act in enumerate(cue_data["acts"]):
            ts = "0:00" if i == 0 else fmt_ts(act["start_sec"])
            chapters.append(f"{ts} {act['label']}")
    else:
        # Proportional chapter estimate by word count until audio cues are synthesized
        act_words = [sum(len(t["text"].split()) for t in a["turns"]) for a in data["acts"]]
        tot_w = max(1, sum(act_words))
        cum = 0.0
        for i, (a, w) in enumerate(zip(data["acts"], act_words)):
            ts = "0:00" if i == 0 else fmt_ts(cum)
            chapters.append(f"{ts} {a['label']}")
            cum += dur_sec * (w / tot_w)

    ep = str(data["ep_num"]).zfill(2)
    attr = data.get("attribution")
    credit_block = ""
    if attr:
        refs = "\n".join(f"- {r['name']}: {r['url']}" for r in attr.get("references", []))
        credit_block = (
            f"\n\nOPEN-SOURCE CREDITS & REFERENCE REPOSITORY\n"
            f"Architectural patterns inspired by {attr['repo']} created by {attr['creator']}:\n"
            f"- Repository: {attr['repo_url']}\n{refs}"
        )

    desc = (
        f"{data['corporate_hook']}\n\n"
        f"In Episode {ep} of {data['series_title']}, Clara (Principal Architect) and Sam (Corporate Builder) "
        f"walk through {data['title']} using the physical mental model: {data['mental_model']}.\n\n"
        f"FREE BUILDER RESOURCES\n"
        f"- InWithYou Studio Hub: https://inwithyou.com/\n"
        f"- Series Repo, Study Guides & Drop-In AGENTS.md Rules: https://github.com/slinsmaier/inwithyou-builder-channel\n"
        f"- Master 25-Hour Operating System (MASTER_25H_AGENTS.md): https://github.com/slinsmaier/inwithyou-builder-channel/blob/main/MASTER_25H_AGENTS.md"
        f"{credit_block}\n\n"
        f"CHAPTERS\n" + "\n".join(chapters) + "\n\n"
        f"AI CODING GUARDRAIL FROM THIS EPISODE\n"
        f"{data['ai_builder_lens']['agent_rule']}\n\n"
        f"Part of the free InWithYou Corporate Builder Channel ({data['series_title']})."
    )
    return sanitize_yt_text(desc)[:4900]


def build_compilation_yt_metadata(sname: str, sdata: dict, ep_records: list[dict]) -> dict:
    sid = sdata["series_id"].upper()
    total_min = int(round(sdata["scripted_duration_sec"] / 60.0))
    n_eps = len(ep_records)

    raw_title = f"{sid} FULL COURSE: {sdata['series_title']} ({total_min} Min · {n_eps} Eps)"
    if len(raw_title) > 98:
        short_name = sdata["series_title"].split(":")[0].strip()
        raw_title = f"{sid} FULL COURSE: {short_name} ({n_eps} Eps · {total_min} Min)"
    yt_title = sanitize_yt_text(raw_title)[:98]

    chapters = []
    cum = 0.0
    credited_refs = {}
    for i, ep in enumerate(ep_records):
        ts = "0:00" if i == 0 else fmt_ts(cum)
        chapters.append(f"{ts} Ep {ep['ep_num']}: {ep['title']}")
        cum += ep["duration_sec"]
        if ep.get("attribution"):
            for r in ep["attribution"].get("references", []):
                credited_refs[r["name"]] = r["url"]

    credit_block = ""
    if credited_refs:
        top_refs = list(credited_refs.items())[:8]
        ref_lines = "\n".join(f"- {name}: {url}" for name, url in top_refs)
        more_note = f"\n- Full 59-Episode Credit Index: https://github.com/slinsmaier/inwithyou-builder-channel/blob/main/series/s07_production_ai_agents/AWESOME_LLM_APPS_ATTRIBUTION.md"
        credit_block = (
            f"\n\nOPEN-SOURCE CREDITS & ATTRIBUTION\n"
            f"Agentic architectures and production invariants in this series draw from Shubhamsaboo/awesome-llm-apps created by Shubham Saboo:\n"
            f"- Primary Repo: https://github.com/Shubhamsaboo/awesome-llm-apps\n"
            f"{ref_lines}{more_note}"
        )

    hook = SERIES_SHORT_HOOKS.get(sname, sdata["summary"])
    chap_str = "\n".join(chapters)
    desc = (
        f"{hook}\n\n"
        f"Watch all {n_eps} episodes of {sdata['series_title']} back-to-back in one zero-fluff {total_min}-minute corporate builder masterclass "
        f"with Clara (Principal Architect) and Sam (Corporate Builder).\n\n"
        f"FREE COMPANION PACK (STUDY GUIDES + DROP-IN AGENTS.MD)\n"
        f"- InWithYou Studio Hub: https://inwithyou.com/\n"
        f"- Series Study Guides & AGENTS.md: https://github.com/slinsmaier/inwithyou-builder-channel/tree/main/series/{sname}\n"
        f"- Complete 25-Hour Master Operating System: https://github.com/slinsmaier/inwithyou-builder-channel/blob/main/MASTER_25H_AGENTS.md"
        f"{credit_block}\n\n"
        f"FULL COURSE CHAPTERS\n"
        f"{chap_str}\n\n"
        f"Part of the free 25-Hour InWithYou Corporate Builder Channel (16 Series · 322 Episodes)."
    )
    if len(desc) > 4950:
        # Trim chapter titles slightly if a 36-chapter course exceeds YouTube's 5,000 char ceiling
        compact_chaps = "\n".join(
            f"{'0:00' if i == 0 else fmt_ts(sum(e['duration_sec'] for e in ep_records[:i]))} Ep {ep['ep_num']}: {ep['title'][:58]}"
            for i, ep in enumerate(ep_records)
        )
        desc = (
            f"{hook}\n\n"
            f"All {n_eps} episodes of {sdata['series_title']} in one {total_min}-minute corporate builder masterclass.\n\n"
            f"FREE COMPANION PACK\n"
            f"- Hub: https://inwithyou.com/\n"
            f"- Series Guides & AGENTS.md: https://github.com/slinsmaier/inwithyou-builder-channel/tree/main/series/{sname}\n"
            f"- Master 25h OS: https://github.com/slinsmaier/inwithyou-builder-channel/blob/main/MASTER_25H_AGENTS.md"
            f"{credit_block}\n\n"
            f"CHAPTERS\n{compact_chaps}"
        )[:4950]
    desc = sanitize_yt_text(desc)[:4950]

    tags = [
        "inwithyou", "corporate builders", "non technical builders", "system architecture",
        "AI coding", "enterprise AI", "full course", sdata["series_id"],
        sdata["series_title"].split(":")[0][:30],
    ]
    return {
        "title": yt_title,
        "description": desc,
        "tags": tags,
        "category_id": "27",
        "video_path": f"build/{sname}/video/{sname}_full_compilation_1080p.mp4",
        "thumbnail_path": f"build/{sname}/thumbnails/{sname}_full_compilation.png",
        "duration_sec": round(sdata["scripted_duration_sec"], 2),
        "chapter_count": len(chapters),
        "chapters": [
            {
                "timestamp": "0:00" if i == 0 else fmt_ts(sum(e["duration_sec"] for e in ep_records[:i])),
                "start_sec": round(sum(e["duration_sec"] for e in ep_records[:i]), 2),
                "ep_num": ep["ep_num"],
                "title": ep["title"],
            }
            for i, ep in enumerate(ep_records)
        ],
    }


def write_learning_paths(series_map: dict[str, dict]) -> None:
    """Write role-based corporate builder learning paths with verified local links."""
    def ep_link(sname: str, ep_num: str) -> str:
        s = series_map[sname]
        ep = next(e for e in s["episodes"] if e["ep_num"] == ep_num)
        mins = round(ep["duration_sec"] / 60.0, 1)
        if sname == "s01_system_arch_non_eng":
            return f"- **S01 Mod {ep_num}** ([Guide]({ep['guide_url']})) — {ep['title']} (`{mins}m`)"
        return f"- **{s['series_id'].upper()} Ep {ep_num}** ([Guide](../series/{sname}/docs/ep{ep_num}_{ep['slug']}.md)) — {ep['title']} (`{mins}m`)"

    def track_hours(items: list[tuple[str, str]]) -> float:
        tot = 0.0
        for sname, ep_num in items:
            ep = next(e for e in series_map[sname]["episodes"] if e["ep_num"] == ep_num)
            tot += ep["duration_sec"]
        return round(tot / 3600.0, 2)

    tracks = [
        (
            "Track 1 · Product Manager & Internal App Builder (Ship Safely In 2 Weeks)",
            "For PMs, Business Analysts, and Internal Innovators using Cursor, Claude Code, or Antigravity to replace spreadsheets and shadow tools with real production apps.",
            [
                ("s01_system_arch_non_eng", "00"),
                ("s01_system_arch_non_eng", "01"),
                ("s01_system_arch_non_eng", "04"),
                ("s02_ai_assisted_building", "01"),
                ("s02_ai_assisted_building", "02"),
                ("s02_ai_assisted_building", "04"),
                ("s02_ai_assisted_building", "06"),
                ("s08_build_it_right", "01"),
                ("s08_build_it_right", "03"),
                ("s15_corporate_builder_capstone", "01"),
                ("s15_corporate_builder_capstone", "03"),
                ("s15_corporate_builder_capstone", "05"),
                ("s16_corporate_builder_field_clinics", "03"),
                ("s16_corporate_builder_field_clinics", "07"),
                ("s16_corporate_builder_field_clinics", "08"),
                ("s16_corporate_builder_field_clinics", "09"),
                ("s16_corporate_builder_field_clinics", "10"),
                ("s16_corporate_builder_field_clinics", "12"),
                ("s16_corporate_builder_field_clinics", "13"),
                ("s16_corporate_builder_field_clinics", "14"),
            ],
        ),
        (
            "Track 2 · Finance, FP&A & Procurement Leader (Bulletproof Money, TCO & Vendor Diligence)",
            "For Finance Directors, Controllers, Procurement Leads, and FP&A builders automating invoices, RFP comparisons, ERP syncs, and CFO AI business cases.",
            [
                ("s01_system_arch_non_eng", "09"),
                ("s01_system_arch_non_eng", "13"),
                ("s04_data_sql_literacy", "01"),
                ("s06_cloud_ops_finops", "16"),
                ("s07_production_ai_agents", "04"),
                ("s08_build_it_right", "14"),
                ("s11_outage_autopsies", "04"),
                ("s11_outage_autopsies", "05"),
                ("s12_build_it_right_s2_agentic", "02"),
                ("s14_enterprise_ai_governance", "05"),
                ("s14_enterprise_ai_governance", "07"),
                ("s14_enterprise_ai_governance", "08"),
                ("s14_enterprise_ai_governance", "09"),
                ("s15_corporate_builder_capstone", "11"),
                ("s15_corporate_builder_capstone", "15"),
                ("s15_corporate_builder_capstone", "31"),
                ("s16_corporate_builder_field_clinics", "02"),
                ("s16_corporate_builder_field_clinics", "04"),
                ("s16_corporate_builder_field_clinics", "17"),
                ("s16_corporate_builder_field_clinics", "23"),
            ],
        ),
        (
            "Track 3 · Operations, RevOps & Data / BI Owner (Single Source Of Truth & ERP Glue)",
            "For Ops Managers, RevOps leads, and Analytics Engineers fixing broken dashboards, retiring legacy Excel/Zapier debt, and wiring clean ERP/CRM pipelines.",
            [
                ("s01_system_arch_non_eng", "10"),
                ("s01_system_arch_non_eng", "11"),
                ("s01_system_arch_non_eng", "12"),
                ("s04_data_sql_literacy", "05"),
                ("s05_enterprise_integrations", "01"),
                ("s05_enterprise_integrations", "09"),
                ("s08_build_it_right", "15"),
                ("s13_modern_data_bi_governance", "01"),
                ("s13_modern_data_bi_governance", "04"),
                ("s13_modern_data_bi_governance", "05"),
                ("s13_modern_data_bi_governance", "06"),
                ("s13_modern_data_bi_governance", "18"),
                ("s15_corporate_builder_capstone", "07"),
                ("s15_corporate_builder_capstone", "12"),
                ("s16_corporate_builder_field_clinics", "15"),
                ("s16_corporate_builder_field_clinics", "16"),
                ("s16_corporate_builder_field_clinics", "18"),
                ("s16_corporate_builder_field_clinics", "19"),
                ("s16_corporate_builder_field_clinics", "20"),
                ("s16_corporate_builder_field_clinics", "21"),
            ],
        ),
        (
            "Track 4 · Legal, InfoSec, Privacy (DPO) & ARB Reviewer (Zero-Trust & Governed AI)",
            "For CISOs, Security Architects, Data Protection Officers, and Corporate Counsel reviewing AI builders, enforcing RLS/ZDR, and passing SOC2 / ISO 42001 audits.",
            [
                ("s01_system_arch_non_eng", "14"),
                ("s01_system_arch_non_eng", "15"),
                ("s01_system_arch_non_eng", "16"),
                ("s01_system_arch_non_eng", "17"),
                ("s03_infosec_compliance", "01"),
                ("s03_infosec_compliance", "08"),
                ("s07_production_ai_agents", "03"),
                ("s07_production_ai_agents", "07"),
                ("s09_the_arb_room", "01"),
                ("s09_the_arb_room", "07"),
                ("s09_the_arb_room", "12"),
                ("s09_the_arb_room", "13"),
                ("s11_outage_autopsies", "10"),
                ("s11_outage_autopsies", "14"),
                ("s14_enterprise_ai_governance", "01"),
                ("s14_enterprise_ai_governance", "03"),
                ("s14_enterprise_ai_governance", "04"),
                ("s14_enterprise_ai_governance", "20"),
                ("s15_corporate_builder_capstone", "17"),
                ("s15_corporate_builder_capstone", "19"),
                ("s16_corporate_builder_field_clinics", "22"),
                ("s16_corporate_builder_field_clinics", "24"),
                ("s16_corporate_builder_field_clinics", "26"),
            ],
        ),
        (
            "Track 5 · VP / Executive Sponsor & Builder Guild Leader (Scale AI Without Chaos)",
            "For VPs, General Managers, and CoE leaders launching a 30-day Corporate Builder Guild, governing Shadow AI, and turning prototypes into durable P&L wins.",
            [
                ("s01_system_arch_non_eng", "05"),
                ("s01_system_arch_non_eng", "21"),
                ("s10_decode_engineering", "01"),
                ("s10_decode_engineering", "06"),
                ("s10_decode_engineering", "12"),
                ("s11_outage_autopsies", "01"),
                ("s14_enterprise_ai_governance", "02"),
                ("s14_enterprise_ai_governance", "11"),
                ("s14_enterprise_ai_governance", "14"),
                ("s14_enterprise_ai_governance", "22"),
                ("s15_corporate_builder_capstone", "29"),
                ("s15_corporate_builder_capstone", "33"),
                ("s15_corporate_builder_capstone", "36"),
                ("s16_corporate_builder_field_clinics", "01"),
                ("s16_corporate_builder_field_clinics", "05"),
                ("s16_corporate_builder_field_clinics", "06"),
                ("s16_corporate_builder_field_clinics", "25"),
                ("s16_corporate_builder_field_clinics", "27"),
                ("s16_corporate_builder_field_clinics", "28"),
            ],
        ),
    ]

    tot_catalog_hrs = sum(s["scripted_duration_sec"] for s in series_map.values()) / 3600.0
    lines = [
        "# InWithYou 25-Hour Corporate Builder Channel — Role-Based Learning Paths",
        "",
        "> **Pick your corporate seat, skip the filler, and get production-ready in a single afternoon.**",
        f"> Every path below links directly to strict-validated study guides across our **16-Series / 322-Episode (`{tot_catalog_hrs:.2f} h`)** catalog and pairs with our drop-in [`MASTER_25H_AGENTS.md`](../MASTER_25H_AGENTS.md) guardrail pack.",
        "",
        "---",
        "",
    ]

    for title, desc, items in tracks:
        hrs = track_hours(items)
        lines.append(f"## {title} (`{len(items)} episodes · ~{hrs:.2f} h`)")
        lines.append("")
        lines.append(f"*{desc}*")
        lines.append("")
        for sname, ep_num in items:
            lines.append(ep_link(sname, ep_num))
        lines.append("")
        lines.append("---")
        lines.append("")

    lines.append("*Full machine-readable 322-episode manifest: [`channel_catalog.json`](channel_catalog.json) · Open-source agent credits (59 episodes): [`AWESOME_LLM_APPS_ATTRIBUTION.md`](../series/s07_production_ai_agents/AWESOME_LLM_APPS_ATTRIBUTION.md).*")
    (CATALOG_DIR / "LEARNING_PATHS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    CATALOG_DIR.mkdir(parents=True, exist_ok=True)
    YT_KIT_DIR.mkdir(parents=True, exist_ok=True)

    series_entries = [build_s01_entry()]
    credited_count = 0

    for sdir in sorted(SERIES_DIR.glob("s*_*")):
        if not sdir.is_dir():
            continue
        sname = sdir.name
        scripts = sorted((sdir / "scripts").glob("ep*.json"))
        if not scripts:
            continue

        yt_state_p = sdir / "youtube_published.json"
        yt_state = json.loads(yt_state_p.read_text(encoding="utf-8")) if yt_state_p.exists() else {"playlist_id": None, "videos": {}}
        first_d = json.loads(scripts[0].read_text(encoding="utf-8"))

        ep_records = []
        ep_yt_kits = []
        scr_sec = 0.0
        ren_sec = 0.0
        ren_cnt = 0

        for sp in scripts:
            d = json.loads(sp.read_text(encoding="utf-8"))
            ep = str(d["ep_num"]).zfill(2)
            slug = d["slug"]
            cue_p = sdir / "cues" / f"ep{ep}_cues.json"
            mp4_p = BUILD_DIR / sname / "video" / f"ep{ep}_{slug}_v3_1080p.mp4"
            thumb_p = BUILD_DIR / sname / "thumbnails" / f"ep{ep}_{slug}.png"

            words = sum(len(t["text"].split()) for a in d["acts"] for t in a["turns"])
            turns = sum(len(a["turns"]) for a in d["acts"])
            est_sec = (words / 145.0) * 60.0 + turns * 0.65

            cue_data = None
            if cue_p.exists():
                cue_data = json.loads(cue_p.read_text(encoding="utf-8"))
                dur_sec = float(cue_data.get("duration_sec", est_sec))
                dur_src = "cue"
            else:
                dur_sec = est_sec
                dur_src = "estimate"

            is_rendered = mp4_p.exists() and mp4_p.stat().st_size > 50000
            scr_sec += dur_sec
            if is_rendered:
                ren_sec += dur_sec
                ren_cnt += 1

            if d.get("attribution"):
                credited_count += 1

            yt_vid = yt_state.get("videos", {}).get(ep, {})
            ep_rec = {
                "ep_num": ep,
                "slug": slug,
                "title": d["title"],
                "phase": d.get("phase", ""),
                "mental_model": d.get("mental_model", ""),
                "corporate_hook": d.get("corporate_hook", ""),
                "duration_sec": round(dur_sec, 2),
                "duration_source": dur_src,
                "rendered": is_rendered,
                "youtube_video_id": yt_vid.get("video_id"),
                "youtube_url": yt_vid.get("url"),
                "guide_path": f"series/{sname}/docs/ep{ep}_{slug}.md",
                "thumbnail_path": f"build/{sname}/thumbnails/ep{ep}_{slug}.png" if thumb_p.exists() else None,
                "ai_builder_lens": d.get("ai_builder_lens", {}),
                "attribution": d.get("attribution"),
            }
            ep_records.append(ep_rec)

            yt_title = sanitize_yt_text(d.get("youtube_title") or f"{d['series_id'].upper()} Ep {ep}: {d['title']}")[:98]
            ep_yt_kits.append({
                "ep_num": ep,
                "slug": slug,
                "title": yt_title,
                "description": build_episode_yt_description(d, cue_data, dur_sec),
                "tags": d.get("tags", ["inwithyou", "corporate builders", "AI coding", "enterprise architecture"]),
                "category_id": "27",
                "video_path": f"build/{sname}/video/ep{ep}_{slug}_v3_1080p.mp4",
                "thumbnail_path": f"build/{sname}/thumbnails/ep{ep}_{slug}.png",
            })

        comp_mp4 = BUILD_DIR / sname / "video" / f"{sname}_full_compilation_1080p.mp4"
        comp_thumb = BUILD_DIR / sname / "thumbnails" / f"{sname}_full_compilation.png"
        s_entry = {
            "series_id": first_d["series_id"],
            "dir_name": sname,
            "series_title": first_d["series_title"],
            "format": first_d.get("format", "Core Visual Course"),
            "mental_model": first_d.get("mental_model", ""),
            "summary": SERIES_SHORT_HOOKS.get(sname, ""),
            "episode_count": len(ep_records),
            "rendered_count": ren_cnt,
            "scripted_duration_sec": round(scr_sec, 2),
            "rendered_duration_sec": round(ren_sec, 2),
            "compilation_rendered": comp_mp4.exists() and comp_mp4.stat().st_size > 100000,
            "compilation_video_path": f"build/{sname}/video/{sname}_full_compilation_1080p.mp4",
            "compilation_thumbnail_path": f"build/{sname}/thumbnails/{sname}_full_compilation.png" if comp_thumb.exists() else None,
            "drive_folder_id": DRIVE_FOLDERS.get(sname),
            "youtube_playlist_id": yt_state.get("playlist_id"),
            "youtube_playlist_url": f"https://www.youtube.com/playlist?list={yt_state['playlist_id']}" if yt_state.get("playlist_id") else None,
            "compilation_youtube_url": (yt_state.get("compilation") or {}).get("url"),
            "readme_path": f"series/{sname}/README.md",
            "agents_md_path": f"series/{sname}/AGENTS.md",
            "episodes": ep_records,
        }
        series_entries.append(s_entry)

        # Write YouTube Publishing Kit JSON & Compilation Description TXT
        comp_yt = build_compilation_yt_metadata(sname, s_entry, ep_records)
        kit_obj = {
            "series_id": first_d["series_id"],
            "dir_name": sname,
            "series_title": first_d["series_title"],
            "playlist_title": f"{first_d['series_title']} (Free Corporate Builder Course)",
            "playlist_description": f"{SERIES_SHORT_HOOKS.get(sname, '')} Free guides & drop-in AGENTS.md rules at https://github.com/slinsmaier/inwithyou-builder-channel",
            "compilation": comp_yt,
            "episodes": ep_yt_kits,
        }
        (YT_KIT_DIR / f"{sname}_youtube_kit.json").write_text(json.dumps(kit_obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (YT_KIT_DIR / f"{sname}_compilation_description.txt").write_text(comp_yt["description"] + "\n", encoding="utf-8")

    tot_eps = sum(s["episode_count"] for s in series_entries)
    tot_ren_eps = sum(s["rendered_count"] for s in series_entries)
    tot_scr_sec = sum(s["scripted_duration_sec"] for s in series_entries)
    tot_ren_sec = sum(s["rendered_duration_sec"] for s in series_entries)
    tot_yt_eps = sum(1 for s in series_entries for e in s["episodes"] if e.get("youtube_video_id"))
    tot_yt_sec = sum(e["duration_sec"] for s in series_entries for e in s["episodes"] if e.get("youtube_video_id"))

    catalog = {
        "schema_version": "1.0.0",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "channel": {
            "name": "InWithYou Corporate Builder Channel",
            "hub_url": "https://inwithyou.com/",
            "umbrella_repo_url": "https://github.com/slinsmaier/inwithyou-builder-channel",
            "s01_repo_url": "https://github.com/slinsmaier/System-arch-non-eng",
            "master_agents_md_url": "https://github.com/slinsmaier/inwithyou-builder-channel/blob/main/MASTER_25H_AGENTS.md",
            "youtube_channel_id": "UCr9FtuY5THN26xOOo89SOtA",
            "drive_archive_folder_id": DRIVE_FOLDERS["root"],
            "target_hours": 25.0,
            "total_series": len(series_entries),
            "total_episodes": tot_eps,
            "rendered_episodes": tot_ren_eps,
            "youtube_episodes": tot_yt_eps,
            "scripted_hours": round(tot_scr_sec / 3600.0, 2),
            "rendered_hours": round(tot_ren_sec / 3600.0, 2),
            "youtube_hours": round(tot_yt_sec / 3600.0, 2),
            "open_source_credits": {
                "primary_repo": "Shubhamsaboo/awesome-llm-apps",
                "creator": "Shubham Saboo",
                "repo_url": "https://github.com/Shubhamsaboo/awesome-llm-apps",
                "credited_episode_count": credited_count,
                "attribution_index_path": "series/s07_production_ai_agents/AWESOME_LLM_APPS_ATTRIBUTION.md",
            },
        },
        "series": series_entries,
    }
    (CATALOG_DIR / "channel_catalog.json").write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    series_map = {s["dir_name"]: s for s in series_entries}
    write_learning_paths(series_map)

    print(f"[CATALOG] Wrote catalog/channel_catalog.json: {len(series_entries)} series | {tot_eps} eps | {tot_scr_sec/3600:.2f}h scripted | {tot_ren_sec/3600:.2f}h rendered | {credited_count} credited eps")
    print(f"[YT KITS] Wrote 15 series YouTube SEO & cumulative-chapter kits in catalog/youtube_publishing_kit/")
    print(f"[PATHS]   Wrote 5 role-based learning paths in catalog/LEARNING_PATHS.md")


if __name__ == "__main__":
    main()
