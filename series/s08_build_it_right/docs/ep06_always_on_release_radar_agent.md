# S08 Ep 06: Blueprint 06: Always-On Corporate Release Radar & Briefing Agent

> **Series:** Build It Right: Corporate App Blueprints (Season 1 · Production AI & Operations Blueprints)  
> **Mental Model:** The Morning News Desk With Two Locked Keys  
> **Target Runtime:** ~8.2 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

A Platform Ops team tracks 45 critical vendor APIs, cloud SDKs, and compliance bulletins manually every week. Clara and Sam architect a zero-token-cron Always-On Corporate Release Radar inspired by Shubham Saboo's awesome-llm-apps: deterministic stdlib cron pipeline, read-only interactive ADK chat preview, negation-aware breaking-change ranker, two-gate email delivery, constant-time X-Trigger-Key auth, deterministic claim verification, and offline no_false_delivery tests.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders schedule an LLM every morning with full Gmail or Slack write tokens to scrape changelogs and email executives, burning daily tokens, hallucinating URLs, misreading 'no breaking changes', and risking accidental blasts from preview chats.
- **Production Rule:** Architect a Dual-Surface Always-On Release Radar: deterministic Python stdlib core pipeline + negation-aware breaking-change ranker called directly by an authenticated FastAPI cron endpoint ($0 cron tokens), read-only interactive ADK chat preview with zero send tools, two-gate delivery (dry_run=false plus server credentials), constant-time X-Trigger-Key auth, server-owned manifest paths, and offline no_false_delivery tests.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Scaffold our Always-On Release Radar strictly on the Dual-Surface pattern from Shubhamsaboo/awesome-llm-apps: (1) deterministic Python stdlib core pipeline with negation filtering ('non-breaking', 'no breaking changes') and current-version check, (2) read-only ADK chat agent with zero send tools, (3) FastAPI /trigger endpoint enforcing constant-time X-Trigger-Key, frozen worker flags, server-owned manifest path from env, and two-gate dry_run=false + creds delivery, plus offline pytest unit and no_false_delivery tests.
```

### Architecture / InfoSec Review Question

> Can an employee chatting with your Release Radar preview assistant trigger a live email broadcast, and what prevents a forged webhook call or a misread 'non-breaking' release note from paging leadership?

### Drop-In `AGENTS.md` Rule

- **S08-06:** Build always-on monitoring and briefing agents on the Dual-Surface pattern: keep cron 100% deterministic with zero LLM spend, isolate read-only chat from delivery credentials, gate live sends behind dry_run=false plus server credentials and constant-time X-Trigger-Key, and prove no_false_delivery offline.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [release_radar_agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/always_on_agents/release_radar_agent) — Dual-surface ADK chat + deterministic FastAPI cron, X-Trigger-Key auth, server-owned manifest, negation ranker
- [always_on_hn_briefing_agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/always_on_agents/always_on_hn_briefing_agent) — Two-gate delivery lock (dry_run=false + credentials) and no_false_delivery eval suite
- [financial_claim_verifier](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/financial_claim_verifier) — Post-generation deterministic numeric and link verification before publishing briefs

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Tracking 45 Critical Vendor Releases Without Panic

**Clara:** Welcome to Episode Six of Build It Right! Today we architect one of the highest-ROI internal tools any company can ship: an Always-On Corporate Release Radar and Executive Briefing Agent. This blueprint synthesizes the exact production patterns inside Shubham Saboo's open-source Awesome LLM Apps repo on GitHub, specifically his Release Radar Agent and Always-On Briefing Agent.

**Sam:** Our Platform Ops team depends on forty-five external APIs, cloud SDKs, and payment gateways! Every week someone forgets to check a vendor changelog until a surprise deprecation breaks billing on Friday afternoon. Leadership wants an always-on agent that monitors all forty-five feeds, ranks breaking changes accurately. Lets engineers ask questions in chat, and emails a crisp Monday morning digest!

**Clara:** Picture our mental model: The Morning News Desk With Two Locked Keys. Reporters in the newsroom can preview drafts, ask questions, and search archives freely all day. Yet printing and mailing the morning edition requires turning TWO separate steel keys inside the locked press room!

### Act 2: Layer 1: V1 Scope Fence & Dual-Surface Topology

**Sam:** If I ask an AI coding assistant to build this from scratch. It instantly writes a cron script that calls a frontier LLM every morning with Gmail send access! Why does that fail in production?

**Clara:** Three fatal flaws! First, you burn recurring LLM tokens every single day scraping predictable RSS and GitHub release feeds. Second, an LLM summarizing URLs occasionally invents a broken link or hallucinates a breaking change. Third, if your interactive chat agent shares that same send-email tool, one stray prompt like 'test sending this to VP Engineering' blasts real executives!

**Clara:** Our Dual-Surface Blueprint fixes all three! In the middle sits one pure deterministic Python standard-library core pipeline. Surface One is an interactive Google ADK chat agent wired STRICTLY to a read-only preview tool. Surface Two is a lean FastAPI scheduler endpoint triggered by Cloud Scheduler or PubSub that calls the deterministic core directly. Zero cron token spend, zero hallucinated links!

**Sam:** And let us lock our V1 Scope Fence right in SPEC. md: in scope are monitored release feeds, deterministic severity ranking, interactive read-only Q and A, and authenticated Monday digests. Strictly OUT of scope for V1 are auto-opening vendor support tickets, auto-bumping package versions, or giving the chat UI any email-send button!

### Act 3: Layer 2: Server-Owned Manifests & Deterministic Negation Ranking

**Sam:** Walk me through the ranking engine inside our deterministic core! Naive keyword searches for the word 'breaking' or 'removed' generate endless false alarms when vendors write 'no breaking changes' or mention a feature removed two years ago!

**Clara:** Look directly at ranker. py inside Shubham Saboo's Release Radar Agent! First, deterministic code explicitly strips negated signals like 'non-breaking' and 'no breaking changes' BEFORE scoring severity. Second, it separates current-version withdrawals from historical footnotes so a two-year-old migration note never triggers a red PagerDuty alert today!

**Sam:** And where does the list of forty-five monitored vendors live? NEVER let an HTTP request pass a file path like manifest_path equals slash etc slash passwd! Read RELEASE_RADAR_MANIFEST strictly from a server environment variable owned by Operations and versioned in Git.

**Clara:** Store every processed release version ID in a tiny Postgres table with a UNIQUE constraint on vendor plus version tag! If Cloud Scheduler retries a timed-out HTTP request two minutes later, Postgres deduplicates cleanly so leadership never receives the same digest twice!

### Act 4: Layer 3: The Two-Gate Delivery Lock & Constant-Time Trigger Auth

**Clara:** Now inspect our locked press room inside the FastAPI scheduler API! First, any call requesting live equals true or dry-run equals false MUST send a secret X-Trigger-Key header. Python verifies that header with constant-time compare-digest, blocking timing attacks and unauthorized curls.

**Sam:** Second, outbound Gmail OAuth or Slack webhook delivery only fires when TWO independent gates open simultaneously. Dry-run equals false in the authenticated payload AND valid provider credentials exist in server environment variables! Third, freeze those resolved boolean flags on the main request thread BEFORE dispatching the job into a background worker pool so mutable state never flips mid-flight!

**Clara:** Meanwhile, our interactive ADK chat surface holds ZERO send credentials and ZERO delivery tools! An engineer can ask 'Summarize every Stripe and Postgres change from the last fourteen days. Draft an executive note' all afternoon, with a mathematical guarantee zero emails leave the building.

### Act 5: Layer 4: Post-Verification & Graceful Partial Degradation

**Sam:** Wait, what happens at 6 AM Monday if forty-three vendor feeds respond cleanly, yet two vendor changelog sites return HTTP 503? Does the entire Monday digest crash, or does it silently pretend those two vendors had zero updates?

**Clara:** Neither! Apply Universal Invariant Twelve from Awesome LLM Apps: degrade gracefully instead of crashing or hiding gaps! Publish the forty-three verified feeds cleanly, and attach a crisp transparent footer listing the two unreachable sources as UNCHECKED so Ops knows to verify them manually.

**Sam:** And whenever an executive uses the interactive chat agent to generate a custom synthesis memo, run a deterministic post-check verifying every version number, date. Release URL appears verbatim inside the fetched vendor JSON!

### Act 6: Layer 5: Cost Math & Deployment Footprint ($12/Month Total)

**Sam:** Let us check the FinOps math before walking into ARB! Because our scheduled cron pipeline runs pure Python standard library on serverless Cloud Run scaled to zero between runs, the scheduled digest costs pennies! Even with interactive chat Q and A for fifty engineers on a fast model like Gemini Flash, our entire monthly bill sits around twelve dollars a month!

**Clara:** Compare twelve dollars a month against four hundred twenty dollars a month for a bloated frontier agent scraping forty-five huge release pages every morning! That is a thirty-five-times cost reduction paired with higher accuracy and zero flaky timeouts.

### Act 7: Layer 6: The 5-Layer Offline Verification & Eval Suite

**Clara:** Now prove everything works BEFORE asking InfoSec for production Gmail credentials! Run four fast tests completely offline with ZERO paid API keys. Test One: feed synthetic changelogs containing 'no breaking changes,' date reversals, and rotated credentials into the ranker and assert exact severity output.

**Sam:** Test Two: patch outbound network calls in pytest. Assert that calling slash trigger with dry-run equals true or a missing X-Trigger-Key returns 401 and fires ZERO outbound HTTP requests! Test Three: mirror Shubham Saboo's eval_config. yaml and assert no_false_delivery across adversarial chat prompts begging the assistant to email the CEO right now!

**Clara:** Test Four: run ONE live smoke test in Staging sending strictly to an internal test distribution group, verify every link resolves 200 OK. Check structured JSON logs carry a trace ID with zero secrets, and you are ready for Monday morning!

### Act 8: Final Architecture Sign-Off: Boring, Deterministic, Audited

**Sam:** Pure deterministic core with negation ranking, read-only ADK chat with zero send tools. Constant-time X-Trigger-Key plus two-gate delivery, graceful partial-outage notes, and offline no-false-delivery tests! Two locked keys on the press room every morning.

**Clara:** Huge credit again to Shubham Saboo for open-sourcing both Release Radar Agent and Always-On Briefing Agent inside Awesome LLM Apps on GitHub. Grab our full Blueprint Six study guide and copy-paste AGENTS. md rules to build yours cleanly this week!
