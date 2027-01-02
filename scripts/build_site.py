#!/usr/bin/env python3
"""
InWithYou 25-Hour Corporate Builder Channel — Static Web Hub Generator
======================================================================
Generates a zero-dependency, self-contained `site/index.html` directly from:
  - catalog/channel_catalog.json (all 16 series, 322 episodes, exact durations,
    YouTube links, Drive folders, AI Builder Lens, and 59 open-source credits)
  - MASTER_25H_AGENTS.md (complete drop-in 7-pillar corporate AI guardrail OS)

Designed in the authentic InWithYou Editorial Paper / Forest Cinema system
(Fraunces + Inter + IBM Plex Mono), ready to deploy straight to
https://inwithyou.com/channel/ via Cloudflare Pages or GitHub Pages.

Usage:
    python3 scripts/build_site.py
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "catalog" / "channel_catalog.json"
LEARNING_PATHS_PATH = ROOT / "catalog" / "LEARNING_PATHS.md"
MASTER_AGENTS_PATH = ROOT / "MASTER_25H_AGENTS.md"
SITE_DIR = ROOT / "site"
OUT_HTML = SITE_DIR / "index.html"

ROLE_TRACKS = [
    {
        "id": "pm_builder",
        "label": "PM & Internal Builder",
        "tagline": "Ship safe internal apps in 2 weeks using AI coding tools without breaking production.",
        "items": [
            ("s01", "00"), ("s01", "01"), ("s01", "04"),
            ("s02", "01"), ("s02", "02"), ("s02", "04"), ("s02", "06"),
            ("s08", "01"), ("s08", "03"),
            ("s15", "01"), ("s15", "03"), ("s15", "05"),
            ("s16", "03"), ("s16", "07"), ("s16", "08"), ("s16", "09"),
            ("s16", "10"), ("s16", "12"), ("s16", "13"), ("s16", "14"),
        ],
    },
    {
        "id": "finance_proc",
        "label": "Finance & Procurement",
        "tagline": "Bulletproof cent math, 5-line CFO AI budgets, vendor diligence, and retiring Excel monsters.",
        "items": [
            ("s01", "09"), ("s01", "13"),
            ("s04", "01"), ("s06", "16"), ("s07", "04"), ("s08", "14"),
            ("s11", "04"), ("s11", "05"), ("s12", "02"),
            ("s14", "05"), ("s14", "07"), ("s14", "08"), ("s14", "09"),
            ("s15", "11"), ("s15", "15"), ("s15", "31"),
            ("s16", "02"), ("s16", "04"), ("s16", "17"), ("s16", "23"),
        ],
    },
    {
        "id": "ops_data",
        "label": "Ops, RevOps & Data",
        "tagline": "Fix conflicting dashboards, wire legacy ERPs safely, and build one certified semantic layer.",
        "items": [
            ("s01", "10"), ("s01", "11"), ("s01", "12"),
            ("s04", "05"), ("s05", "01"), ("s05", "09"), ("s08", "15"),
            ("s13", "01"), ("s13", "04"), ("s13", "05"), ("s13", "06"), ("s13", "18"),
            ("s15", "07"), ("s15", "12"),
            ("s16", "15"), ("s16", "16"), ("s16", "18"), ("s16", "19"), ("s16", "20"), ("s16", "21"),
        ],
    },
    {
        "id": "infosec_legal",
        "label": "Legal, InfoSec & DPO",
        "tagline": "Enforce Okta SSO, Postgres FORCE RLS, ZDR contracts, pre-LLM PII redaction, and ISO 42001.",
        "items": [
            ("s01", "14"), ("s01", "15"), ("s01", "16"), ("s01", "17"),
            ("s03", "01"), ("s03", "08"), ("s07", "03"), ("s07", "07"),
            ("s09", "01"), ("s09", "07"), ("s09", "12"), ("s09", "13"),
            ("s11", "10"), ("s11", "14"),
            ("s14", "01"), ("s14", "03"), ("s14", "04"), ("s14", "20"),
            ("s15", "17"), ("s15", "19"),
            ("s16", "22"), ("s16", "24"), ("s16", "26"),
        ],
    },
    {
        "id": "exec_sponsor",
        "label": "VP & Executive Sponsor",
        "tagline": "Decode engineering estimates, govern Shadow AI with amnesty, and launch a 30-day Builder Guild.",
        "items": [
            ("s01", "05"), ("s01", "21"),
            ("s10", "01"), ("s10", "06"), ("s10", "12"),
            ("s11", "01"),
            ("s14", "02"), ("s14", "11"), ("s14", "14"), ("s14", "22"),
            ("s15", "29"), ("s15", "33"), ("s15", "36"),
            ("s16", "01"), ("s16", "05"), ("s16", "06"), ("s16", "25"), ("s16", "27"), ("s16", "28"),
        ],
    },
]


def safe_json_for_script(obj: object) -> str:
    """Serialize JSON safely for inline <script type="application/json"> tags."""
    raw = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return raw.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


SERIES_DISPLAY_META = {
    "s01": ("Core Visual Course", "Private Central Bank HQ"),
    "s02": ("Core Visual Course", "Architect's Drafting Table & General Contractor"),
    "s03": ("Core Visual Course", "Airport Customs & Cleared Checkpoints"),
    "s04": ("Core Visual Course", "National Archive & Shipping Manifests"),
    "s05": ("Core Visual Course", "Armored Postal Network & Customs Slips"),
    "s06": ("Core Visual Course", "Commercial Airport Ops & ATC"),
    "s07": ("Core Visual Course", "Supervised Junior Analyst Floor"),
    "s08": ("Applied Blueprints", "16 End-to-End Corporate App Walkthroughs"),
    "s09": ("Boardroom Debate", "Live Mock ARB & InfoSec Stress-Test"),
    "s10": ("Executive Briefings", "City Planner's Master Atlas"),
    "s11": ("Forensic Autopsies", "NTSB Aviation Black-Box Crash Investigation"),
    "s12": ("Agentic Blueprints", "16 Vertical Production AI App Builds"),
    "s13": ("Data Track", "Municipal Water Treatment & Metered Grid"),
    "s14": ("Executive Governance", "Corporate Boardroom & Regulatory Counsel"),
    "s15": ("Flagship Capstone", "Skyscraper Build: Bedrock Survey to Ribbon Cutting"),
    "s16": ("Field Clinics", "Emergency Field Trauma Clinic & Playbook Cards"),
}


def build_compact_payload(catalog: dict, master_agents: str) -> dict:
    repo_base = "https://github.com/slinsmaier/inwithyou-builder-channel/blob/main/"
    series_out = []
    for s in catalog["series"]:
        sid = s["series_id"]
        sname = s["dir_name"]
        eps_out = []
        for e in s["episodes"]:
            if sid == "s01":
                guide_url = e.get("guide_url") or "https://github.com/slinsmaier/System-arch-non-eng/tree/main/docs/modules"
            else:
                guide_url = repo_base + e["guide_path"] if e.get("guide_path") else None
            lens = e.get("ai_builder_lens") or {}
            attr = e.get("attribution")
            attr_compact = None
            if attr:
                attr_compact = {
                    "creator": attr.get("creator", "Shubham Saboo"),
                    "repo": attr.get("repo", "Shubhamsaboo/awesome-llm-apps"),
                    "repo_url": attr.get("repo_url", "https://github.com/Shubhamsaboo/awesome-llm-apps"),
                    "refs": [{"n": r["name"], "u": r["url"], "d": r.get("note", "")} for r in attr.get("references", [])],
                }
            eps_out.append({
                "id": f"{sid}-{e['ep_num']}",
                "sid": sid,
                "num": e["ep_num"],
                "t": e["title"],
                "ph": e.get("phase", ""),
                "mm": e.get("mental_model", ""),
                "hk": e.get("corporate_hook", ""),
                "sec": e["duration_sec"],
                "yt": e.get("youtube_url"),
                "gu": guide_url,
                "ln": {
                    "tr": lens.get("ai_default_trap", ""),
                    "fx": lens.get("production_fix", ""),
                    "pr": lens.get("prompt_to_probe_ai", ""),
                    "ar": lens.get("arb_infosec_question", ""),
                    "rl": lens.get("agent_rule", ""),
                } if lens else None,
                "at": attr_compact,
            })

        drive_url = (
            f"https://drive.google.com/drive/folders/{s['drive_folder_id']}"
            if s.get("drive_folder_id")
            else f"https://drive.google.com/drive/folders/{catalog['channel']['drive_archive_folder_id']}"
        )
        disp_fmt, disp_mm = SERIES_DISPLAY_META.get(sid, (s["format"], s["mental_model"]))
        series_out.append({
            "sid": sid,
            "dir": sname,
            "title": s["series_title"],
            "fmt": disp_fmt,
            "mm": disp_mm,
            "sum": s["summary"],
            "cnt": s["episode_count"],
            "rcnt": s["rendered_count"],
            "sec": s["scripted_duration_sec"],
            "pl": s.get("youtube_playlist_url"),
            "comp_yt": s.get("compilation_youtube_url"),
            "drive": drive_url,
            "readme": s.get("repo_url") if sid == "s01" else (repo_base + s["readme_path"]),
            "agents": s.get("agents_md_url") if sid == "s01" else (repo_base + s["agents_md_path"]),
            "eps": eps_out,
        })

    return {
        "channel": catalog["channel"],
        "generated_at": catalog["generated_at_utc"],
        "tracks": ROLE_TRACKS,
        "series": series_out,
        "master_agents_md": master_agents,
    }


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>InWithYou Corporate Builder Channel — 25-Hour Enterprise Architecture &amp; AI Curriculum</title>
<meta name="description" content="Free 25.27-hour curriculum (16 series, 322 episodes) teaching non-technical corporate builders system architecture, InfoSec, Postgres, dbt, and governed enterprise AI agents." />
<meta property="og:title" content="InWithYou Corporate Builder Channel — 25.27-Hour Free Curriculum" />
<meta property="og:description" content="16 complete series, 322 zero-fluff episodes, 5 role-based learning paths, and the drop-in MASTER_25H_AGENTS.md enterprise AI guardrail pack." />
<meta property="og:type" content="website" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=IBM+Plex+Mono:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet" />
<style>
  :root,
  [data-theme="light"] {
    --paper: #faf7f1;
    --paper-deep: #f2ece0;
    --surface: #fffdf8;
    --surface-hover: #fbf8f1;
    --ink: #1f2a24;
    --ink-soft: #3a4740;
    --muted: #665e55;
    --line: #ddd3c3;
    --line-strong: #c8bca8;
    --clay: #a5572f;
    --clay-hover: #8d4825;
    --clay-soft: #f5eae3;
    --teal: #1f5c54;
    --teal-soft: #e6f0ec;
    --ochre: #98691b;
    --ochre-soft: #f7efe0;
    --brick: #9c3d35;
    --brick-soft: #f7e9e7;
    --shadow-sm: 0 2px 8px rgba(31, 42, 36, 0.05);
    --shadow-md: 0 14px 36px rgba(31, 42, 36, 0.09);
    --shadow-lg: 0 28px 64px rgba(17, 24, 21, 0.18);
    --font-display: 'Fraunces', Georgia, 'Iowan Old Style', serif;
    --font-body: 'Inter', system-ui, -apple-system, sans-serif;
    --font-mono: 'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace;
    --radius-sm: 6px;
    --radius-md: 12px;
    --radius-lg: 18px;
    --ease: cubic-bezier(0.22, 1, 0.36, 1);
  }

  [data-theme="dark"] {
    --paper: #111815;
    --paper-deep: #151f1b;
    --surface: #18231f;
    --surface-hover: #1e2c27;
    --ink: #f3eee5;
    --ink-soft: #dcd5c9;
    --muted: #b0a89b;
    --line: #2a3731;
    --line-strong: #3b4b43;
    --clay: #df9164;
    --clay-hover: #eb9f73;
    --clay-soft: #2e2018;
    --teal: #75c2b6;
    --teal-soft: #1a2f2a;
    --ochre: #e3b768;
    --ochre-soft: #2a2417;
    --brick: #e28b83;
    --brick-soft: #2f1d1b;
    --shadow-sm: 0 2px 10px rgba(0, 0, 0, 0.22);
    --shadow-md: 0 14px 38px rgba(0, 0, 0, 0.32);
    --shadow-lg: 0 28px 70px rgba(0, 0, 0, 0.55);
  }

  *, *::before, *::after { box-sizing: border-box; }
  html { scroll-behavior: smooth; }
  body {
    margin: 0;
    background: var(--paper);
    color: var(--ink);
    font-family: var(--font-body);
    font-size: 15.5px;
    line-height: 1.6;
    -webkit-font-smoothing: antialiased;
    transition: background-color 0.25s var(--ease), color 0.25s var(--ease);
  }

  a { color: var(--teal); text-decoration: none; }
  a:hover { text-decoration: underline; }

  .container {
    max-width: 1180px;
    margin: 0 auto;
    padding: 0 24px;
  }

  /* Masthead */
  .site-header {
    position: sticky;
    top: 0;
    z-index: 40;
    background: color-mix(in srgb, var(--paper) 92%, transparent);
    backdrop-filter: blur(10px);
    border-bottom: 1px solid var(--line);
  }
  .header-inner {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 20px;
    min-height: 66px;
  }
  .brand {
    display: inline-flex;
    align-items: baseline;
    gap: 10px;
    color: var(--ink);
    text-decoration: none;
  }
  .brand:hover { text-decoration: none; }
  .brand-word {
    font-family: var(--font-display);
    font-size: 21px;
    font-weight: 700;
    letter-spacing: -0.025em;
  }
  .brand-sep { color: var(--line-strong); }
  .brand-sub {
    font-family: var(--font-mono);
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--clay);
  }

  .main-nav {
    display: flex;
    align-items: center;
    gap: 22px;
  }
  .main-nav a {
    font-size: 14px;
    font-weight: 500;
    color: var(--ink-soft);
  }
  .main-nav a:hover { color: var(--clay); text-decoration: none; }

  .header-controls {
    display: flex;
    align-items: center;
    gap: 12px;
  }
  .progress-pill {
    font-family: var(--font-mono);
    font-size: 12px;
    font-weight: 600;
    color: var(--teal);
    background: var(--teal-soft);
    padding: 5px 11px;
    border-radius: 999px;
    white-space: nowrap;
  }
  .icon-btn {
    border: 1px solid var(--line);
    background: var(--surface);
    color: var(--ink);
    font-family: var(--font-mono);
    font-size: 12px;
    font-weight: 600;
    padding: 6px 12px;
    border-radius: var(--radius-sm);
    cursor: pointer;
    transition: border-color 0.18s ease, background-color 0.18s ease;
  }
  .icon-btn:hover { border-color: var(--clay); }

  /* Hero */
  .hero {
    padding: 64px 0 46px;
    border-bottom: 1px solid var(--line);
  }
  .hero-kicker {
    font-family: var(--font-mono);
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    color: var(--clay);
    margin-bottom: 14px;
  }
  .hero h1 {
    font-family: var(--font-display);
    font-size: clamp(36px, 5vw, 56px);
    font-weight: 700;
    line-height: 1.06;
    letter-spacing: -0.028em;
    max-width: 820px;
    margin: 0 0 20px;
    color: var(--ink);
  }
  .hero-lead {
    font-size: 18px;
    line-height: 1.6;
    color: var(--ink-soft);
    max-width: 720px;
    margin: 0 0 28px;
  }
  .hero-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    margin-bottom: 42px;
  }
  .btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    font-family: var(--font-body);
    font-size: 14.5px;
    font-weight: 600;
    padding: 11px 20px;
    border-radius: var(--radius-sm);
    cursor: pointer;
    border: 1px solid transparent;
    transition: transform 0.15s var(--ease), background-color 0.18s ease, border-color 0.18s ease;
    text-decoration: none;
  }
  .btn:hover { text-decoration: none; transform: translateY(-1px); }
  .btn-primary {
    background: var(--clay);
    color: #fffdf8;
  }
  .btn-primary:hover { background: var(--clay-hover); }
  .btn-secondary {
    background: var(--surface);
    color: var(--ink);
    border-color: var(--line-strong);
  }
  .btn-secondary:hover { border-color: var(--ink); }
  .btn-sm {
    font-size: 13px;
    padding: 7px 13px;
  }

  /* Editorial Fact Ledger */
  .fact-ledger {
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 1px;
    background: var(--line);
    border: 1px solid var(--line);
    border-radius: var(--radius-md);
    overflow: hidden;
  }
  .fact-cell {
    background: var(--surface);
    padding: 18px 20px;
  }
  .fact-val {
    font-family: var(--font-display);
    font-size: 27px;
    font-weight: 700;
    letter-spacing: -0.02em;
    line-height: 1.1;
    color: var(--ink);
    margin-bottom: 4px;
  }
  .fact-label {
    font-family: var(--font-mono);
    font-size: 11.5px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--muted);
  }

  /* Section chrome */
  .section {
    padding: 56px 0;
    border-bottom: 1px solid var(--line);
  }
  .section-head {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 20px;
    margin-bottom: 26px;
    flex-wrap: wrap;
  }
  .section-kicker {
    font-family: var(--font-mono);
    font-size: 11.5px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--teal);
    margin-bottom: 6px;
  }
  .section h2 {
    font-family: var(--font-display);
    font-size: clamp(26px, 3vw, 34px);
    font-weight: 700;
    letter-spacing: -0.022em;
    line-height: 1.15;
    margin: 0;
  }
  .section-desc {
    color: var(--muted);
    max-width: 620px;
    margin: 6px 0 0;
    font-size: 15px;
  }

  /* Role Tracks */
  .track-tabs {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 20px;
  }
  .track-tab {
    background: var(--surface);
    border: 1px solid var(--line);
    color: var(--ink-soft);
    font-family: var(--font-body);
    font-size: 14px;
    font-weight: 600;
    padding: 9px 16px;
    border-radius: var(--radius-sm);
    cursor: pointer;
    transition: all 0.16s ease;
  }
  .track-tab:hover { border-color: var(--clay); color: var(--ink); }
  .track-tab.active {
    background: var(--ink);
    color: var(--paper);
    border-color: var(--ink);
  }
  .track-panel {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: var(--radius-md);
    padding: 24px 26px;
    box-shadow: var(--shadow-sm);
  }
  .track-panel-top {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 18px;
    flex-wrap: wrap;
    padding-bottom: 18px;
    margin-bottom: 18px;
    border-bottom: 1px solid var(--line);
  }
  .track-title {
    font-family: var(--font-display);
    font-size: 22px;
    font-weight: 700;
    margin: 0 0 4px;
  }
  .track-meta {
    font-family: var(--font-mono);
    font-size: 12.5px;
    font-weight: 600;
    color: var(--clay);
  }
  .track-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
    gap: 10px;
  }
  .track-ep {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    padding: 10px 12px;
    border: 1px solid var(--line);
    border-radius: var(--radius-sm);
    background: var(--paper);
    cursor: pointer;
    text-align: left;
    transition: border-color 0.16s ease, background-color 0.16s ease;
  }
  .track-ep:hover { border-color: var(--teal); background: var(--surface-hover); }
  .track-ep-code {
    font-family: var(--font-mono);
    font-size: 11px;
    font-weight: 700;
    color: var(--teal);
    background: var(--teal-soft);
    padding: 2px 6px;
    border-radius: 4px;
    white-space: nowrap;
    margin-top: 2px;
  }
  .track-ep-name {
    font-size: 13.5px;
    font-weight: 600;
    color: var(--ink);
    line-height: 1.35;
  }
  .track-ep-dur {
    font-family: var(--font-mono);
    font-size: 11px;
    color: var(--muted);
    margin-top: 2px;
  }

  /* 16-Series Atlas Grid */
  .series-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
    gap: 18px;
  }
  .series-card {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: var(--radius-md);
    padding: 22px 22px 18px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 14px;
    transition: border-color 0.18s ease, box-shadow 0.18s ease, transform 0.18s var(--ease);
  }
  .series-card:hover {
    border-color: var(--line-strong);
    box-shadow: var(--shadow-md);
    transform: translateY(-2px);
  }
  .series-card.selected {
    border-color: var(--clay);
    box-shadow: 0 0 0 1px var(--clay);
  }
  .series-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-bottom: 8px;
  }
  .series-badge {
    display: inline-block;
    font-family: var(--font-mono);
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.05em;
    color: var(--clay);
    background: var(--clay-soft);
    padding: 3px 9px;
    border-radius: 4px;
  }
  .series-runtime {
    font-family: var(--font-mono);
    font-size: 12px;
    font-weight: 600;
    color: var(--muted);
  }
  .series-card h3 {
    font-family: var(--font-display);
    font-size: 20px;
    font-weight: 700;
    line-height: 1.2;
    letter-spacing: -0.015em;
    margin: 0 0 6px;
  }
  .series-mm {
    font-family: var(--font-mono);
    font-size: 11.5px;
    color: var(--teal);
    margin-bottom: 8px;
  }
  .series-sum {
    font-size: 14px;
    color: var(--ink-soft);
    line-height: 1.5;
    margin: 0;
  }
  .series-foot {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    padding-top: 12px;
    border-top: 1px solid var(--line);
    flex-wrap: wrap;
  }
  .series-links {
    display: flex;
    gap: 12px;
    font-size: 12.5px;
    font-weight: 600;
  }
  .series-filter-btn {
    background: transparent;
    border: 1px solid var(--line-strong);
    color: var(--ink);
    font-family: var(--font-mono);
    font-size: 11.5px;
    font-weight: 600;
    padding: 5px 10px;
    border-radius: 4px;
    cursor: pointer;
  }
  .series-filter-btn:hover { border-color: var(--clay); color: var(--clay); }

  /* Episode Explorer */
  .explorer-controls {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-bottom: 18px;
    align-items: center;
  }
  .search-input {
    flex: 1 1 300px;
    min-width: 240px;
    background: var(--surface);
    border: 1px solid var(--line-strong);
    color: var(--ink);
    font-family: var(--font-body);
    font-size: 15px;
    padding: 10px 14px;
    border-radius: var(--radius-sm);
  }
  .search-input:focus { outline: 2px solid var(--clay); outline-offset: -1px; }
  .select-input {
    background: var(--surface);
    border: 1px solid var(--line-strong);
    color: var(--ink);
    font-family: var(--font-body);
    font-size: 14px;
    font-weight: 500;
    padding: 10px 12px;
    border-radius: var(--radius-sm);
    max-width: 280px;
  }
  .chip-toggle {
    background: var(--surface);
    border: 1px solid var(--line);
    color: var(--ink-soft);
    font-family: var(--font-mono);
    font-size: 12px;
    font-weight: 600;
    padding: 9px 12px;
    border-radius: var(--radius-sm);
    cursor: pointer;
  }
  .chip-toggle.active {
    background: var(--teal);
    color: #fffdf8;
    border-color: var(--teal);
  }
  .result-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-family: var(--font-mono);
    font-size: 12.5px;
    color: var(--muted);
    margin-bottom: 12px;
    flex-wrap: wrap;
    gap: 8px;
  }
  .ep-list {
    border: 1px solid var(--line);
    border-radius: var(--radius-md);
    background: var(--surface);
    overflow: hidden;
  }
  .ep-row {
    display: grid;
    grid-template-columns: 32px 92px 1fr auto;
    align-items: center;
    gap: 14px;
    padding: 14px 18px;
    border-bottom: 1px solid var(--line);
    transition: background-color 0.14s ease;
  }
  .ep-row:last-child { border-bottom: none; }
  .ep-row:hover { background: var(--surface-hover); }
  .ep-check {
    width: 18px;
    height: 18px;
    accent-color: var(--teal);
    cursor: pointer;
  }
  .ep-code {
    font-family: var(--font-mono);
    font-size: 12px;
    font-weight: 700;
    color: var(--clay);
  }
  .ep-main {
    min-width: 0;
    cursor: pointer;
  }
  .ep-title {
    font-size: 15px;
    font-weight: 600;
    color: var(--ink);
    line-height: 1.35;
  }
  .ep-row.done .ep-title { text-decoration: line-through; color: var(--muted); }
  .ep-sub {
    font-size: 13px;
    color: var(--muted);
    margin-top: 2px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .ep-right {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
    justify-content: flex-end;
  }
  .tag {
    font-family: var(--font-mono);
    font-size: 11px;
    font-weight: 600;
    padding: 3px 8px;
    border-radius: 4px;
    white-space: nowrap;
  }
  .tag-yt { background: var(--brick-soft); color: var(--brick); }
  .tag-oss { background: var(--ochre-soft); color: var(--ochre); }
  .tag-dur { color: var(--muted); }

  /* Master AGENTS.md Section */
  .agents-box {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: var(--radius-md);
    overflow: hidden;
    box-shadow: var(--shadow-sm);
  }
  .agents-toolbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 14px 20px;
    background: var(--paper-deep);
    border-bottom: 1px solid var(--line);
    flex-wrap: wrap;
  }
  .agents-filename {
    font-family: var(--font-mono);
    font-size: 13px;
    font-weight: 700;
    color: var(--ink);
  }
  .agents-pre {
    margin: 0;
    padding: 20px 22px;
    max-height: 440px;
    overflow: auto;
    font-family: var(--font-mono);
    font-size: 12.5px;
    line-height: 1.65;
    color: var(--ink-soft);
    white-space: pre-wrap;
    word-break: break-word;
  }

  /* Attribution & Footer */
  .credits-card {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: var(--radius-md);
    padding: 24px 26px;
  }
  .credits-card h3 {
    font-family: var(--font-display);
    font-size: 21px;
    margin: 0 0 8px;
  }
  .site-footer {
    padding: 36px 0 54px;
    font-size: 13.5px;
    color: var(--muted);
  }
  .footer-inner {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    flex-wrap: wrap;
  }

  /* Slide-Over Episode Inspector Drawer */
  .drawer-backdrop {
    position: fixed;
    inset: 0;
    z-index: 90;
    background: rgba(17, 24, 21, 0.56);
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.2s ease;
  }
  .drawer-backdrop.open { opacity: 1; pointer-events: auto; }
  .drawer {
    position: fixed;
    top: 0;
    right: 0;
    bottom: 0;
    z-index: 100;
    width: min(620px, 100vw);
    background: var(--paper);
    border-left: 1px solid var(--line);
    box-shadow: var(--shadow-lg);
    transform: translateX(100%);
    transition: transform 0.26s var(--ease);
    display: flex;
    flex-direction: column;
  }
  .drawer.open { transform: translateX(0); }
  .drawer-head {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 14px;
    padding: 22px 24px 18px;
    border-bottom: 1px solid var(--line);
    background: var(--surface);
  }
  .drawer-body {
    padding: 22px 24px 36px;
    overflow-y: auto;
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 18px;
  }
  .drawer-title {
    font-family: var(--font-display);
    font-size: 24px;
    font-weight: 700;
    line-height: 1.18;
    margin: 6px 0 4px;
  }
  .lens-block {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: var(--radius-sm);
    padding: 15px 17px;
  }
  .lens-label {
    font-family: var(--font-mono);
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: var(--clay);
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
  }
  .lens-label.teal { color: var(--teal); }
  .lens-text {
    font-size: 14.5px;
    color: var(--ink);
    margin: 0;
    line-height: 1.55;
  }
  .lens-code {
    font-family: var(--font-mono);
    font-size: 12.5px;
    background: var(--paper-deep);
    padding: 10px 12px;
    border-radius: 4px;
    color: var(--ink);
    margin: 6px 0 0;
    white-space: pre-wrap;
  }

  .toast {
    position: fixed;
    bottom: 24px;
    left: 50%;
    transform: translateX(-50%) translateY(20px);
    background: var(--ink);
    color: var(--paper);
    font-family: var(--font-mono);
    font-size: 13px;
    font-weight: 600;
    padding: 10px 18px;
    border-radius: 999px;
    opacity: 0;
    pointer-events: none;
    transition: all 0.2s var(--ease);
    z-index: 120;
  }
  .toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }

  @media (max-width: 900px) {
    .main-nav { display: none; }
    .fact-ledger { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .fact-cell:last-child { grid-column: 1 / -1; }
    .series-grid { grid-template-columns: 1fr; }
  }
  @media (max-width: 640px) {
    .container { padding: 0 16px; }
    .brand-sep, .brand-sub { display: none; }
    .hero { padding: 40px 0 32px; }
    .ep-row {
      grid-template-columns: 24px 1fr;
      gap: 8px 10px;
      padding: 12px 14px;
    }
    .ep-code { grid-column: 2; }
    .ep-main { grid-column: 2; }
    .ep-right { grid-column: 2; justify-content: flex-start; }
  }
</style>
</head>
<body>

<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="#top">
      <span class="brand-word">inwithyou</span>
      <span class="brand-sep">/</span>
      <span class="brand-sub">25h Builder Channel</span>
    </a>
    <nav class="main-nav" aria-label="Primary navigation">
      <a href="#tracks">Role Tracks</a>
      <a href="#atlas">16-Series Atlas</a>
      <a href="#explorer">322 Episodes</a>
      <a href="#master-agents">Master AGENTS.md</a>
      <a href="#credits">Credits</a>
    </nav>
    <div class="header-controls">
      <span id="userProgressPill" class="progress-pill">0 / 322 done</span>
      <button id="themeToggle" class="icon-btn" type="button" aria-label="Toggle light and dark theme">Dark</button>
    </div>
  </div>
</header>

<main id="top">
  <section class="hero">
    <div class="container">
      <div class="hero-kicker">Free Enterprise Enablement Curriculum · Complete 16-Series Catalog</div>
      <h1>25 Hours of Enterprise Architecture &amp; AI for Non-Engineers</h1>
      <p class="hero-lead">
        Zero-fluff visual briefings, live Architecture Review Board debates, real outage autopsies, and drop-in AI coding guardrails built for PMs, Finance, Ops, Legal, and Internal Builders shipping inside real companies.
      </p>
      <div class="hero-actions">
        <button id="heroCopyAgents" class="btn btn-primary" type="button">Copy MASTER_25H_AGENTS.md</button>
        <a class="btn btn-secondary" href="#tracks">Pick Your Role Track</a>
        <a class="btn btn-secondary" href="https://github.com/slinsmaier/inwithyou-builder-channel" target="_blank" rel="noopener">GitHub Repo</a>
      </div>
      <div id="factLedger" class="fact-ledger" aria-label="Channel production metrics"></div>
    </div>
  </section>

  <section id="tracks" class="section">
    <div class="container">
      <div class="section-head">
        <div>
          <div class="section-kicker">Role-Based Learning Paths</div>
          <h2>Pick Your Corporate Seat</h2>
          <p class="section-desc">Skip the filler. Start with the exact ~20 episodes mapped to your role's daily blockers, then drop into any full series.</p>
        </div>
      </div>
      <div id="trackTabs" class="track-tabs" role="tablist" aria-label="Corporate builder personas"></div>
      <div id="trackPanel" class="track-panel" role="tabpanel"></div>
    </div>
  </section>

  <section id="atlas" class="section">
    <div class="container">
      <div class="section-head">
        <div>
          <div class="section-kicker">Complete Curriculum Map</div>
          <h2>The 16-Series Atlas (25.27 Hours)</h2>
          <p class="section-desc">Every series pairs 1080p visual briefings with written study guides, drop-in <code>AGENTS.md</code> standing orders, and a full stitched movie cut.</p>
        </div>
      </div>
      <div id="seriesGrid" class="series-grid"></div>
    </div>
  </section>

  <section id="explorer" class="section">
    <div class="container">
      <div class="section-head">
        <div>
          <div class="section-kicker">Instant Search &amp; AI Builder Lens</div>
          <h2>Explore All 322 Episodes</h2>
          <p class="section-desc">Search by business crisis, SQL concept, compliance standard, or AI failure mode. Click any episode to open its copy-paste prompt, ARB question, and 1-line <code>AGENTS.md</code> rule.</p>
        </div>
      </div>
      <div class="explorer-controls">
        <input id="searchInput" class="search-input" type="search" placeholder="Search 322 episodes (e.g. RLS, Okta, RAG, CFO, Excel, NetSuite, prompt injection)..." aria-label="Search episodes" />
        <select id="seriesFilter" class="select-input" aria-label="Filter by series"></select>
        <button id="toggleYoutubeOnly" class="chip-toggle" type="button">YouTube Live</button>
        <button id="toggleCreditedOnly" class="chip-toggle" type="button">Open-Source Credited (59)</button>
        <button id="clearFilters" class="icon-btn" type="button">Reset</button>
      </div>
      <div class="result-bar">
        <span id="resultSummary">Showing 322 episodes</span>
        <span id="resultRuntime">25.27 hours total</span>
      </div>
      <div id="episodeList" class="ep-list"></div>
    </div>
  </section>

  <section id="master-agents" class="section">
    <div class="container">
      <div class="section-head">
        <div>
          <div class="section-kicker">Drop-In Repository Guardrail Pack</div>
          <h2>MASTER_25H_AGENTS.md Operating System</h2>
          <p class="section-desc">Drop this single file into any corporate repository root so Antigravity, Claude Code, Cursor, or Codex enforces all 7 enterprise pillars before writing a line of code.</p>
        </div>
      </div>
      <div class="agents-box">
        <div class="agents-toolbar">
          <span class="agents-filename">MASTER_25H_AGENTS.md · 7 Master Pillars · 6-Gate PR CI Contract</span>
          <div style="display:flex;gap:8px;flex-wrap:wrap;">
            <button id="copyMasterAgents" class="btn btn-primary btn-sm" type="button">Copy Full Markdown</button>
            <button id="downloadMasterAgents" class="btn btn-secondary btn-sm" type="button">Download AGENTS.md</button>
          </div>
        </div>
        <pre id="masterAgentsPre" class="agents-pre"></pre>
      </div>
    </div>
  </section>

  <section id="credits" class="section">
    <div class="container">
      <div class="credits-card">
        <div class="section-kicker">Open-Source Attribution</div>
        <h3>Built on Open Community Patterns</h3>
        <p style="margin:0 0 12px;color:var(--ink-soft);">
          The 11 production AI agent archetypes, canonical subproject blueprints, empirical framework benchmarks, 12 universal production invariants, and 5-tier skill evaluation standards taught across <strong>59 episodes</strong> (<code>S07–S12</code>, <code>S15 Ch 14–18 &amp; 36</code>, and <code>S16 Ep 22, 24, 28</code>) are distilled from <a href="https://github.com/Shubhamsaboo/awesome-llm-apps" target="_blank" rel="noopener"><strong>Shubhamsaboo/awesome-llm-apps</strong></a> (~155+ open-source implementations) created and maintained by <strong>Shubham Saboo</strong>.
        </p>
        <div style="display:flex;gap:14px;flex-wrap:wrap;font-size:14px;font-weight:600;">
          <a href="https://github.com/Shubhamsaboo/awesome-llm-apps" target="_blank" rel="noopener">Explore awesome-llm-apps on GitHub</a>
          <a href="https://github.com/slinsmaier/inwithyou-builder-channel/blob/main/series/s07_production_ai_agents/AWESOME_LLM_APPS_ATTRIBUTION.md" target="_blank" rel="noopener">View 59-Episode Attribution Matrix</a>
        </div>
      </div>
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="container footer-inner">
    <div>
      <strong>InWithYou Corporate Builder Channel</strong> · Free &amp; Open Enterprise Enablement by <a href="https://inwithyou.com/" target="_blank" rel="noopener">inwithyou.com</a>
    </div>
    <div style="display:flex;gap:16px;flex-wrap:wrap;">
      <a href="https://github.com/slinsmaier/inwithyou-builder-channel" target="_blank" rel="noopener">Umbrella Repo</a>
      <a href="https://github.com/slinsmaier/System-arch-non-eng" target="_blank" rel="noopener">Series 01 Repo</a>
      <a href="https://drive.google.com/drive/folders/15dMT31uqHAZDlTipD6Rc48iLcPpa3Ajt" target="_blank" rel="noopener">Google Drive Archive</a>
    </div>
  </div>
</footer>

<div id="drawerBackdrop" class="drawer-backdrop"></div>
<aside id="episodeDrawer" class="drawer" role="dialog" aria-modal="true" aria-labelledby="drawerTitle">
  <div class="drawer-head">
    <div>
      <div id="drawerKicker" class="series-badge">S01 · EP 00</div>
      <h3 id="drawerTitle" class="drawer-title">Episode Title</h3>
      <div id="drawerMeta" style="font-family:var(--font-mono);font-size:12px;color:var(--muted);"></div>
    </div>
    <button id="closeDrawer" class="icon-btn" type="button" aria-label="Close episode inspector">Close</button>
  </div>
  <div id="drawerBody" class="drawer-body"></div>
</aside>

<div id="toast" class="toast" role="status" aria-live="polite">Copied to clipboard</div>

<script id="channel-data" type="application/json">__CHANNEL_JSON__</script>
<script>
(function () {
  "use strict";
  const DATA = JSON.parse(document.getElementById("channel-data").textContent);
  const ALL_SERIES = DATA.series;
  const SERIES_BY_ID = Object.fromEntries(ALL_SERIES.map((s) => [s.sid, s]));
  const ALL_EPS = ALL_SERIES.flatMap((s) => s.eps.map((e) => ({ ...e, seriesTitle: s.title, drive: s.drive })));
  const EP_BY_ID = Object.fromEntries(ALL_EPS.map((e) => [e.id, e]));

  const STORAGE_KEY = "inwithyou_builder_completed_v1";
  const THEME_KEY = "inwithyou_builder_theme_v1";
  let completed = new Set();
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]");
    if (Array.isArray(saved)) completed = new Set(saved);
  } catch (_) {}

  let state = {
    activeTrack: DATA.tracks[0].id,
    series: "all",
    query: "",
    ytOnly: false,
    ossOnly: false,
    trackFilter: null,
  };

  function esc(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function fmtMin(sec) {
    const m = sec / 60;
    return m >= 60 ? `${(sec / 3600).toFixed(2)}h (${Math.round(m)}m)` : `${m.toFixed(1)}m`;
  }

  let toastTimer = null;
  function showToast(msg) {
    const el = document.getElementById("toast");
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove("show"), 2000);
  }

  async function copyText(text, label) {
    try {
      await navigator.clipboard.writeText(text);
      showToast(label || "Copied to clipboard");
    } catch (_) {
      const ta = document.createElement("textarea");
      ta.value = text;
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      document.body.removeChild(ta);
      showToast(label || "Copied to clipboard");
    }
  }

  function saveCompleted() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify([...completed]));
    } catch (_) {}
    document.getElementById("userProgressPill").textContent = `${completed.size} / ${ALL_EPS.length} done`;
  }

  function initTheme() {
    let theme = "light";
    try {
      theme = localStorage.getItem(THEME_KEY) || "light";
    } catch (_) {}
    applyTheme(theme);
    document.getElementById("themeToggle").addEventListener("click", () => {
      const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      applyTheme(next);
      try { localStorage.setItem(THEME_KEY, next); } catch (_) {}
    });
  }

  function applyTheme(t) {
    document.documentElement.setAttribute("data-theme", t);
    document.getElementById("themeToggle").textContent = t === "dark" ? "Light" : "Dark";
  }

  function renderFactLedger() {
    const ch = DATA.channel;
    const facts = [
      { v: `${ch.rendered_hours.toFixed(2)}h`, l: "1080p Rendered & Archived" },
      { v: `${ch.total_series} Series`, l: "7 Distinct Formats" },
      { v: `${ch.total_episodes}`, l: "Strict-Validated Episodes" },
      { v: `${ch.youtube_episodes} Live`, l: "YouTube Sequential Rollout" },
      { v: `${ch.open_source_credits.credited_episode_count} Eps`, l: "awesome-llm-apps Credits" },
    ];
    document.getElementById("factLedger").innerHTML = facts
      .map((f) => `<div class="fact-cell"><div class="fact-val">${esc(f.v)}</div><div class="fact-label">${esc(f.l)}</div></div>`)
      .join("");
  }

  function renderTracks() {
    const tabsEl = document.getElementById("trackTabs");
    tabsEl.innerHTML = DATA.tracks
      .map((tr) => `<button type="button" role="tab" aria-selected="${tr.id === state.activeTrack}" class="track-tab ${tr.id === state.activeTrack ? "active" : ""}" data-track="${esc(tr.id)}">${esc(tr.label)}</button>`)
      .join("");
    tabsEl.querySelectorAll(".track-tab").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.activeTrack = btn.dataset.track;
        renderTracks();
      });
    });

    const active = DATA.tracks.find((t) => t.id === state.activeTrack) || DATA.tracks[0];
    const resolved = active.items.map(([sid, num]) => EP_BY_ID[`${sid}-${num}`]).filter(Boolean);
    const totalSec = resolved.reduce((acc, e) => acc + e.sec, 0);
    const panel = document.getElementById("trackPanel");
    panel.innerHTML = `
      <div class="track-panel-top">
        <div>
          <h3 class="track-title">${esc(active.label)} Track</h3>
          <div style="color:var(--ink-soft);font-size:14.5px;">${esc(active.tagline)}</div>
        </div>
        <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">
          <span class="track-meta">${resolved.length} episodes · ${(totalSec / 3600).toFixed(2)}h</span>
          <button id="filterByActiveTrack" type="button" class="btn btn-secondary btn-sm">Open In Explorer</button>
        </div>
      </div>
      <div class="track-grid">
        ${resolved.map((e) => `
          <button type="button" class="track-ep" data-open-ep="${esc(e.id)}">
            <span class="track-ep-code">${esc(e.sid.toUpperCase())}·${esc(e.num)}</span>
            <div>
              <div class="track-ep-name">${esc(e.t)}</div>
              <div class="track-ep-dur">${fmtMin(e.sec)}${e.yt ? " · YouTube Live" : ""}</div>
            </div>
          </button>
        `).join("")}
      </div>
    `;
    panel.querySelectorAll("[data-open-ep]").forEach((el) => {
      el.addEventListener("click", () => openDrawer(el.dataset.openEp));
    });
    document.getElementById("filterByActiveTrack").addEventListener("click", () => {
      state.trackFilter = active.id;
      state.series = "all";
      document.getElementById("seriesFilter").value = "all";
      renderEpisodes();
      document.getElementById("explorer").scrollIntoView({ behavior: "smooth" });
    });
  }

  function renderSeriesAtlas() {
    const grid = document.getElementById("seriesGrid");
    grid.innerHTML = ALL_SERIES.map((s) => `
      <article class="series-card ${state.series === s.sid ? "selected" : ""}">
        <div>
          <div class="series-top">
            <span class="series-badge">${esc(s.sid.toUpperCase())} · ${esc(s.fmt)}</span>
            <span class="series-runtime">${s.cnt} eps · ${(s.sec / 3600).toFixed(2)}h</span>
          </div>
          <h3>${esc(s.title)}</h3>
          <div class="series-mm">Mental model: ${esc(s.mm)}</div>
          <p class="series-sum">${esc(s.sum)}</p>
        </div>
        <div class="series-foot">
          <div class="series-links">
            <a href="${esc(s.readme)}" target="_blank" rel="noopener">Guides</a>
            <a href="${esc(s.agents)}" target="_blank" rel="noopener">AGENTS.md</a>
            <a href="${esc(s.drive)}" target="_blank" rel="noopener">Drive</a>
            ${s.pl ? `<a href="${esc(s.pl)}" target="_blank" rel="noopener">YouTube</a>` : ""}
          </div>
          <button type="button" class="series-filter-btn" data-select-series="${esc(s.sid)}">View ${s.cnt} eps</button>
        </div>
      </article>
    `).join("");

    grid.querySelectorAll("[data-select-series]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.series = btn.dataset.selectSeries;
        state.trackFilter = null;
        document.getElementById("seriesFilter").value = state.series;
        renderSeriesAtlas();
        renderEpisodes();
        document.getElementById("explorer").scrollIntoView({ behavior: "smooth" });
      });
    });
  }

  function initFilters() {
    const sel = document.getElementById("seriesFilter");
    sel.innerHTML = `<option value="all">All 16 Series (322 episodes)</option>` +
      ALL_SERIES.map((s) => `<option value="${esc(s.sid)}">${esc(s.sid.toUpperCase())} · ${esc(s.title)} (${s.cnt})</option>`).join("");

    sel.addEventListener("change", () => {
      state.series = sel.value;
      state.trackFilter = null;
      renderSeriesAtlas();
      renderEpisodes();
    });

    const search = document.getElementById("searchInput");
    search.addEventListener("input", () => {
      state.query = search.value.trim().toLowerCase();
      renderEpisodes();
    });

    const ytBtn = document.getElementById("toggleYoutubeOnly");
    ytBtn.addEventListener("click", () => {
      state.ytOnly = !state.ytOnly;
      ytBtn.classList.toggle("active", state.ytOnly);
      renderEpisodes();
    });

    const ossBtn = document.getElementById("toggleCreditedOnly");
    ossBtn.addEventListener("click", () => {
      state.ossOnly = !state.ossOnly;
      ossBtn.classList.toggle("active", state.ossOnly);
      renderEpisodes();
    });

    document.getElementById("clearFilters").addEventListener("click", () => {
      state.series = "all";
      state.query = "";
      state.ytOnly = false;
      state.ossOnly = false;
      state.trackFilter = null;
      sel.value = "all";
      search.value = "";
      ytBtn.classList.remove("active");
      ossBtn.classList.remove("active");
      renderSeriesAtlas();
      renderEpisodes();
    });
  }

  function getFilteredEpisodes() {
    let list = ALL_EPS;
    if (state.trackFilter) {
      const tr = DATA.tracks.find((t) => t.id === state.trackFilter);
      if (tr) {
        const order = new Map(tr.items.map(([sid, num], idx) => [`${sid}-${num}`, idx]));
        list = list.filter((e) => order.has(e.id)).sort((a, b) => order.get(a.id) - order.get(b.id));
      }
    }
    if (state.series !== "all") {
      list = list.filter((e) => e.sid === state.series);
    }
    if (state.ytOnly) {
      list = list.filter((e) => Boolean(e.yt));
    }
    if (state.ossOnly) {
      list = list.filter((e) => Boolean(e.at));
    }
    if (state.query) {
      const terms = state.query.split(/\s+/).filter(Boolean);
      list = list.filter((e) => {
        const hay = [
          e.sid, e.num, e.t, e.seriesTitle, e.ph, e.mm, e.hk,
          e.ln ? `${e.ln.tr} ${e.ln.fx} ${e.ln.rl}` : "",
          e.at ? `${e.at.creator} ${e.at.repo} ${e.at.refs.map((r) => r.n).join(" ")}` : "",
        ].join(" ").toLowerCase();
        return terms.every((term) => hay.includes(term));
      });
    }
    return list;
  }

  function renderEpisodes() {
    const eps = getFilteredEpisodes();
    const totSec = eps.reduce((acc, e) => acc + e.sec, 0);
    const trackNote = state.trackFilter
      ? ` · Filtered by ${DATA.tracks.find((t) => t.id === state.trackFilter)?.label || ""} Track`
      : "";
    document.getElementById("resultSummary").textContent = `Showing ${eps.length} of ${ALL_EPS.length} episodes${trackNote}`;
    document.getElementById("resultRuntime").textContent = `${(totSec / 3600).toFixed(2)} hours (${Math.round(totSec / 60)} min)`;

    const container = document.getElementById("episodeList");
    if (!eps.length) {
      container.innerHTML = `<div style="padding:36px 20px;text-align:center;color:var(--muted);">No episodes match that filter. Try clearing search terms or resetting filters.</div>`;
      return;
    }

    container.innerHTML = eps.map((e) => {
      const isDone = completed.has(e.id);
      return `
        <div class="ep-row ${isDone ? "done" : ""}">
          <input type="checkbox" class="ep-check" data-check-ep="${esc(e.id)}" ${isDone ? "checked" : ""} aria-label="Mark ${esc(e.t)} completed" />
          <span class="ep-code">${esc(e.sid.toUpperCase())} · ${esc(e.num)}</span>
          <div class="ep-main" data-open-ep="${esc(e.id)}">
            <div class="ep-title">${esc(e.t)}</div>
            <div class="ep-sub">${esc(e.seriesTitle)} · ${esc(e.mm || e.ph)}</div>
          </div>
          <div class="ep-right">
            ${e.yt ? `<a class="tag tag-yt" href="${esc(e.yt)}" target="_blank" rel="noopener">Watch YT</a>` : ""}
            ${e.at ? `<span class="tag tag-oss">awesome-llm-apps</span>` : ""}
            <span class="tag tag-dur">${fmtMin(e.sec)}</span>
            <button type="button" class="icon-btn" data-open-ep="${esc(e.id)}">Inspect</button>
          </div>
        </div>
      `;
    }).join("");

    container.querySelectorAll("[data-check-ep]").forEach((cb) => {
      cb.addEventListener("change", () => {
        if (cb.checked) completed.add(cb.dataset.checkEp);
        else completed.delete(cb.dataset.checkEp);
        cb.closest(".ep-row").classList.toggle("done", cb.checked);
        saveCompleted();
      });
    });

    container.querySelectorAll("[data-open-ep]").forEach((el) => {
      el.addEventListener("click", () => openDrawer(el.dataset.openEp));
    });
  }

  function openDrawer(epId) {
    const e = EP_BY_ID[epId];
    if (!e) return;
    const s = SERIES_BY_ID[e.sid];
    document.getElementById("drawerKicker").textContent = `${e.sid.toUpperCase()} · EPISODE ${e.num}`;
    document.getElementById("drawerTitle").textContent = e.t;
    document.getElementById("drawerMeta").textContent = `${s.title} · ${fmtMin(e.sec)} · Mental Model: ${e.mm}`;

    const parts = [];
    if (e.hk) {
      parts.push(`<div class="lens-block"><div class="lens-label teal">Corporate Reality Hook</div><p class="lens-text">${esc(e.hk)}</p></div>`);
    }

    parts.push(`
      <div style="display:flex;gap:10px;flex-wrap:wrap;">
        ${e.yt ? `<a class="btn btn-primary btn-sm" href="${esc(e.yt)}" target="_blank" rel="noopener">Watch on YouTube</a>` : ""}
        ${e.gu ? `<a class="btn btn-secondary btn-sm" href="${esc(e.gu)}" target="_blank" rel="noopener">Read Study Guide</a>` : ""}
        <a class="btn btn-secondary btn-sm" href="${esc(s.drive)}" target="_blank" rel="noopener">Open Series Drive Archive</a>
      </div>
    `);

    if (e.ln) {
      if (e.ln.tr) {
        parts.push(`<div class="lens-block"><div class="lens-label">AI Default Trap</div><p class="lens-text">${esc(e.ln.tr)}</p></div>`);
      }
      if (e.ln.fx) {
        parts.push(`<div class="lens-block"><div class="lens-label teal">Production Fix</div><p class="lens-text">${esc(e.ln.fx)}</p></div>`);
      }
      if (e.ln.pr) {
        parts.push(`
          <div class="lens-block">
            <div class="lens-label teal">
              <span>Copy-Paste Prompt To Probe Your AI</span>
              <button type="button" class="icon-btn" id="drawerCopyPrompt">Copy</button>
            </div>
            <pre class="lens-code">${esc(e.ln.pr)}</pre>
          </div>
        `);
      }
      if (e.ln.ar) {
        parts.push(`<div class="lens-block"><div class="lens-label">InfoSec / ARB Review Question</div><p class="lens-text">${esc(e.ln.ar)}</p></div>`);
      }
      if (e.ln.rl) {
        parts.push(`
          <div class="lens-block">
            <div class="lens-label">
              <span>Drop-In AGENTS.md Standing Order</span>
              <button type="button" class="icon-btn" id="drawerCopyRule">Copy</button>
            </div>
            <pre class="lens-code">${esc(e.ln.rl)}</pre>
          </div>
        `);
      }
    } else {
      parts.push(`<div class="lens-block"><div class="lens-label teal">Series 01 Foundation Module</div><p class="lens-text">Read the complete Module ${esc(e.num)} architecture guide and 22-rule interrogation pack inside the Series 01 repository.</p></div>`);
    }

    if (e.at) {
      const refHtml = e.at.refs.map((r) => `
        <li style="margin-bottom:6px;">
          <a href="${esc(r.u)}" target="_blank" rel="noopener"><strong>${esc(r.n)}</strong></a>${r.d ? ` — ${esc(r.d)}` : ""}
        </li>
      `).join("");
      parts.push(`
        <div class="lens-block">
          <div class="lens-label">Open-Source Reference Credit (${esc(e.at.creator)})</div>
          <p class="lens-text" style="margin-bottom:8px;">Distilled from <a href="${esc(e.at.repo_url)}" target="_blank" rel="noopener"><strong>${esc(e.at.repo)}</strong></a>:</p>
          <ul style="margin:0;padding-left:18px;font-size:13.5px;color:var(--ink-soft);">${refHtml}</ul>
        </div>
      `);
    }

    const body = document.getElementById("drawerBody");
    body.innerHTML = parts.join("");

    const cpBtn = document.getElementById("drawerCopyPrompt");
    if (cpBtn && e.ln) cpBtn.addEventListener("click", () => copyText(e.ln.pr, "Prompt copied"));
    const crBtn = document.getElementById("drawerCopyRule");
    if (crBtn && e.ln) crBtn.addEventListener("click", () => copyText(e.ln.rl, "AGENTS.md rule copied"));

    document.getElementById("drawerBackdrop").classList.add("open");
    document.getElementById("episodeDrawer").classList.add("open");
  }

  function closeDrawer() {
    document.getElementById("drawerBackdrop").classList.remove("open");
    document.getElementById("episodeDrawer").classList.remove("open");
  }

  function initMasterAgents() {
    const md = DATA.master_agents_md;
    document.getElementById("masterAgentsPre").textContent = md;
    document.getElementById("copyMasterAgents").addEventListener("click", () => copyText(md, "MASTER_25H_AGENTS.md copied"));
    document.getElementById("heroCopyAgents").addEventListener("click", () => copyText(md, "MASTER_25H_AGENTS.md copied"));
    document.getElementById("downloadMasterAgents").addEventListener("click", () => {
      const blob = new Blob([md], { type: "text/markdown;charset=utf-8" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "AGENTS.md";
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
      showToast("Downloaded AGENTS.md");
    });
  }

  document.getElementById("closeDrawer").addEventListener("click", closeDrawer);
  document.getElementById("drawerBackdrop").addEventListener("click", closeDrawer);
  document.addEventListener("keydown", (ev) => {
    if (ev.key === "Escape") closeDrawer();
  });

  initTheme();
  saveCompleted();
  renderFactLedger();
  renderTracks();
  renderSeriesAtlas();
  initFilters();
  renderEpisodes();
  initMasterAgents();
})();
</script>
</body>
</html>
"""


def main() -> None:
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    master_agents = MASTER_AGENTS_PATH.read_text(encoding="utf-8")
    payload = build_compact_payload(catalog, master_agents)
    embedded_json = safe_json_for_script(payload)

    SITE_DIR.mkdir(parents=True, exist_ok=True)
    html_doc = HTML_TEMPLATE.replace("__CHANNEL_JSON__", embedded_json)
    OUT_HTML.write_text(html_doc, encoding="utf-8")

    # Verify all track items resolved cleanly
    ep_ids = {f"{s['sid']}-{e['num']}" for s in payload["series"] for e in s["eps"]}
    missing = [f"{sid}-{num}" for tr in ROLE_TRACKS for sid, num in tr["items"] if f"{sid}-{num}" not in ep_ids]
    assert not missing, f"Unresolved track episodes: {missing}"

    print(
        f"[SITE] Generated {OUT_HTML.relative_to(ROOT)} ({OUT_HTML.stat().st_size // 1024} KB) | "
        f"{len(payload['series'])} series | {len(ep_ids)} episodes | {len(ROLE_TRACKS)} role tracks"
    )


if __name__ == "__main__":
    main()
