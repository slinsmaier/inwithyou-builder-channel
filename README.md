# InWithYou Corporate Builder Channel (25-Hour Content Factory)

**An open, free enablement channel and production factory building 25.0 hours of practical, zero-fluff video, audio, and written guardrails for non-technical corporate builders (PMs, Ops, Finance, Strategy, Legal, Internal Innovators) using AI coding tools inside real enterprises.**

- **Studio Hub:** https://inwithyou.com/
- **Series 01 Flagship Repo:** https://github.com/slinsmaier/System-arch-non-eng (`1.25h`, 22 modules, live at https://inwithyou.com/architecture/)
- **House Style:** InWithYou Editorial System (`#faf7f1` Editorial Paper / `#111815` Forest Cinema · `Fraunces` + `Inter` + `IBM Plex Mono`)
- **Locked Content Voice:** Two-host `Clara` (`en-US-AvaMultilingualNeural`) + `Sam` (`en-US-AndrewMultilingualNeural`) at natural `1.0x` with deterministic `400ms / 750ms / 1100ms` cognitive-density pauses (`-16 LUFS`).

---

## 25-Hour Multi-Series Slate

| # | Series | Physical Mental Model | Format | Target Hours | Status |
| :---: | :--- | :--- | :--- | :---: | :--- |
| **S01** | [System Architecture for Non-Engineers](https://github.com/slinsmaier/System-arch-non-eng) | Private Central Bank HQ | Core Visual Course (22 eps) | `1.25 h` | Rendered; 10/23 staged on YouTube (rolling 24h cap) |
| **S02** | [AI-Assisted Building & Context Engineering](series/s02_ai_assisted_building/OUTLINE.md) | Architect's Drafting Table & General Contractor | Core Visual Course (20 eps) | `2.00 h` | **In Production** |
| **S03** | Corporate InfoSec, Privacy & Compliance | Airport Customs & Cleared Checkpoints | Core Visual Course (20 eps) | `2.00 h` | Planned |
| **S04** | Data Modeling, SQL & Analytics Literacy | National Archive & Shipping Manifests | Core Visual Course (18 eps) | `1.80 h` | Planned |
| **S05** | Enterprise Integrations: APIs, Webhooks, ERP & CRM | Armored Postal Network & Customs Slips | Core Visual Course (18 eps) | `1.80 h` | Planned |
| **S06** | Cloud Ops, Git, CI/CD, Deployments & FinOps | Commercial Airport Ops & ATC | Core Visual Course (18 eps) | `1.80 h` | Planned |
| **S07** | Production AI & Agentic Systems Deep Dive | Supervised Junior Analyst Floor | Core Visual Course (22 eps) | `2.35 h` | Planned |
| **S08** | "Build It Right" — 16 Corporate App Blueprints | Live End-to-End Walkthroughs | Applied Deep Dive (16 eps) | `4.50 h` | Planned |
| **S09** | "The ARB Room" — Mock InfoSec & Architecture Reviews | Boardroom Stress-Test Roleplays | Audio-Visual Debate (14 eps) | `4.00 h` | Planned |
| **S10** | "Decode Engineering" — Executive Tech Fluency & Handoffs | City Planner's Master Map | Commute Briefings (18 eps) | `3.50 h` | Planned |
| | **TOTAL** | **10 Cohesive Worlds** | **186 Episodes + Compilations** | **25.00 h** | **Active** |

---

## Factory Commands

```bash
# 1. Strictly validate scripts + no-ai-slop + <= 20-word Cinema v3 visual ceiling
python3 scripts/validate_series.py --series s02_ai_assisted_building --strict

# 2. Export Layer-2 Markdown study guides & drop-in AGENTS.md rules
python3 scripts/export_guides.py --series s02_ai_assisted_building

# 3. Synthesize Content Voice audio (Ava + Andrew, -16 LUFS) & word cues
python3 scripts/build_audio.py --series s02_ai_assisted_building --all

# 4. Generate 1280x720 InWithYou PNG thumbnails
python3 scripts/build_thumbnails.py --series s02_ai_assisted_building

# 5. Render 1080p @ 24fps Cinema v3 MP4 episodes (and full stitched cut)
python3 scripts/render_video.py --series s02_ai_assisted_building --all
python3 scripts/render_video.py --series s02_ai_assisted_building --stitch

# 6. Upload idempotently to YouTube Studio (resumes across rolling 24h caps)
python3 scripts/publish_youtube.py --series s02_ai_assisted_building --privacy unlisted
```
