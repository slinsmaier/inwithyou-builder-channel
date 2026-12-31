# InWithYou Corporate Builder Channel (25-Hour Content Factory)

**An open, free enablement channel and production factory building 25.0 hours of practical, zero-fluff video, audio, and written guardrails for non-technical corporate builders (PMs, Ops, Finance, Strategy, Legal, Internal Innovators) using AI coding tools inside real enterprises.**

- **Studio Hub:** https://inwithyou.com/
- **Series 01 Flagship Repo:** https://github.com/slinsmaier/System-arch-non-eng (`1.25h`, 22 modules, live at https://inwithyou.com/architecture/)
- **House Style:** InWithYou Editorial System (`#faf7f1` Editorial Paper / `#111815` Forest Cinema · `Fraunces` + `Inter` + `IBM Plex Mono` · `visual-explainer-designer` <= 20 words per 1080p frame)
- **Locked Content Voice:** Two-host `Clara` (`en-US-AriaNeural`) + `Sam` (`en-US-GuyNeural`) at natural `1.0x` with deterministic `400ms / 750ms / 1100ms` cognitive-density pauses (`-16 LUFS`).

---

## 25-Hour Multi-Series Slate (Season 1 Complete + Season 2 Expansion)

| # | Series | Physical Mental Model | Format | Target / Current | Status |
| :---: | :--- | :--- | :--- | :---: | :--- |
| **S01** | [System Architecture for Non-Engineers](https://github.com/slinsmaier/System-arch-non-eng) | Private Central Bank HQ | Core Visual Course (22 eps) | `1.25 h` | **22/22 100% RENDERED** · 10/22 staged on YouTube |
| **S02** | [AI-Assisted Building & Context Engineering](series/s02_ai_assisted_building/README.md) | Architect's Drafting Table & General Contractor | Core Visual Course (20 eps) | `1.36 h` | **20/20 COMPLETE + 81.4m Full Compilation Rendered & Drive** |
| **S03** | [Corporate InfoSec, Privacy & Compliance](series/s03_infosec_compliance/README.md) | Airport Customs & Cleared Checkpoints | Core Visual Course (20 eps) | `1.37 h` | **20/20 COMPLETE + 82.1m Full Compilation Rendered & Drive** |
| **S04** | [Data Modeling, SQL & Analytics Literacy](series/s04_data_sql_literacy/README.md) | National Archive & Shipping Manifests | Core Visual Course (18 eps) | `1.21 h` | **18/18 COMPLETE + 72.8m Full Compilation Rendered & Drive** |
| **S05** | [Enterprise Integrations: APIs, Webhooks, ERP & CRM](series/s05_enterprise_integrations/README.md) | Armored Postal Network & Customs Slips | Core Visual Course (18 eps) | `1.22 h` | **18/18 COMPLETE** (18 Guides, `AGENTS.md`, 18 Thumbs · queued TTS) |
| **S06** | [Cloud Ops, Git, CI/CD, Deployments & FinOps](series/s06_cloud_ops_finops/README.md) | Commercial Airport Ops & ATC | Core Visual Course (18 eps) | `1.20 h` | **18/18 COMPLETE** (18 Guides, `AGENTS.md`, 18 Thumbs · queued TTS) |
| **S07** | [Production AI & Agentic Systems Deep Dive](series/s07_production_ai_agents/README.md) | Supervised Junior Analyst Floor | Core Visual Course (22 eps) | `1.47 h` | **22/22 COMPLETE** (22 Guides, `AGENTS.md`, 22 Thumbs, [Attribution](series/s07_production_ai_agents/AWESOME_LLM_APPS_ATTRIBUTION.md)) |
| **S08** | ["Build It Right" — 16 Corporate App Blueprints](series/s08_build_it_right/README.md) | Live End-to-End Walkthroughs | Applied Deep Dive (16 eps) | `1.98 h` | **16/16 COMPLETE** (Ep 01 Rendered + Drive · Ep 02–16 queued TTS) |
| **S09** | ["The ARB Room" — Mock InfoSec & Architecture Reviews](series/s09_the_arb_room/README.md) | Boardroom Stress-Test Roleplays | Audio-Visual Debate (14 eps) | `2.00 h` | **14/14 COMPLETE** (Ep 01–03 Rendered + Drive · Ep 04–14 queued TTS) |
| **S10** | ["Decode Engineering" — Executive Tech Fluency & Handoffs](series/s10_decode_engineering/README.md) | City Planner's Master Atlas | Commute Briefings (18 eps) | `1.64 h` | **18/18 COMPLETE (SEASON 1 FINALE!)** (Ep 01 Rendered · Ep 02–18 queued TTS) |
| **S11** | ["Outage Autopsies" — Corporate Software & AI Meltdowns](series/s11_outage_autopsies/README.md) | NTSB Black-Box Crash Investigation | Forensic Autopsy (16 eps) | `0.48 h` / `~2.5 h` | **SEASON 2 LIVE · Ep 01–06 Validated** (6 Guides, `AGENTS.md`, 6 Thumbs) |
| **S12–S14** | *Season 2 Expansion Tracks (Build It Right S2 Agentic · Modern Data/dbt/BI · Enterprise AI Governance)* | Applied Vertical & Governance Playbooks | 48 Episodes | `~8.0 h` | **PLANNED FOR 25.00 H COMPLETION** |
| | **TOTAL** | **10/10 Season-1 Series Done + Season 2 Launched!** | **192 Episodes Validated** | **15.00 h / 25.00 h (`60.0%`)** | **192 Validated (`0 err`) · 85 Rendered (`6.10 h`) · 3 Full Cuts on Drive** |

---

## Open-Source Credits & Attribution

- **[`Shubhamsaboo/awesome-llm-apps`](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**: The 11 agent & app archetypes, canonical open-source reference builds (including `release_radar_agent`, `always_on_hn_briefing_agent`, `agentic_typed_rag_pydanticai`, `financial_claim_verifier`, `multimodal_agentic_rag`, `openai_remote_mcp_bridge`, `multi_mcp_agent_router`, `ai_agent_governance`, `excaliflow_live`, `ai-dashboard-canvas-agent`, `llm_panel_agent_team`, `agent_substrate_fleet`, `agent_skills/evals`, and `plugins/open-capture`), empirical framework selection guide, 12 universal production invariants, and 5-layer testing checklist are credited across **32 episodes** spanning **S07 (`Ep 01–22`)**, **S08 (`Ep 06, 14–16`)**, **S09 (`Ep 07, 12–13`)**, **S10 (`Ep 06`)**, and **S11 (`Ep 04–05`)**. See the complete mapping in [series/s07_production_ai_agents/AWESOME_LLM_APPS_ATTRIBUTION.md](series/s07_production_ai_agents/AWESOME_LLM_APPS_ATTRIBUTION.md).

---

## Factory Commands

```bash
# 1. Strictly validate scripts + no-ai-slop + <= 20-word Cinema v3 visual ceiling
python3 scripts/validate_series.py --all --strict

# 2. Export Layer-2 Markdown study guides & drop-in AGENTS.md rules
python3 scripts/export_guides.py --series s05_enterprise_integrations

# 3. Synthesize Content Voice audio (Aria + Guy, -16 LUFS) & word cues
python3 scripts/build_audio.py --series s05_enterprise_integrations --all --skip-existing

# 4. Generate 1280x720 InWithYou PNG thumbnails
python3 scripts/build_thumbnails.py --series s05_enterprise_integrations

# 5. Render 1080p @ 24fps Cinema v3 MP4 episodes (and full stitched cut)
python3 scripts/render_video.py --series s04_data_sql_literacy --all --skip-existing --workers 2
python3 scripts/render_video.py --series s04_data_sql_literacy --stitch

# 6. Auto-catchup render + stitch + Drive archive for any pending validated scripts
python3 scripts/render_backlog.py --status
python3 scripts/render_backlog.py --all --stitch --sync-drive

# 7. Sync rendered MP4s & thumbnails to Google Drive archive
python3 scripts/sync_drive.py --series s04_data_sql_literacy --videos-only --compilations-first

# 8. Upload idempotently to YouTube Studio (resumes across rolling 24h caps)
python3 scripts/publish_youtube.py --series s02_ai_assisted_building --privacy unlisted

# 9. Machine-verified cumulative progress toward 25.0h
python3 scripts/scoreboard.py
```
