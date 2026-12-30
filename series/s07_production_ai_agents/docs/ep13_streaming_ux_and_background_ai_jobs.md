# S07 Ep 13: Streaming UX, Time-to-First-Token & Background AI Jobs

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 3 · Cost, Observability, Privacy & Launch Gates)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

A Procurement tool runs a 42-second contract analysis synchronously inside one HTTP POST; users stare at a frozen spinner, tap Submit three times, and trigger gateway timeouts plus triple LLM bills.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders await a 40-second multi-step LLM chain inside a standard synchronous HTTP POST handler, causing load-balancer 504 timeouts, impatient triple-clicks, and duplicated API spend.
- **Production Rule:** Stream tokens and live step cards over SSE or AG-UI for fast interactive replies (under 8 seconds), and move any multi-step document or research run over 10 seconds to a background worker queue returning 202 Accepted with an idempotency key, job status polling, and a Stop button.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Separate our AI execution paths by latency: stream interactive single-turn replies via Server-Sent Events for fast Time-to-First-Token, and offload multi-step document or compliance workflows over 10 seconds to an async queue returning 202 Accepted with a job_id, Idempotency-Key deduplication, live progress states, and cancel support.
```

### Architecture / InfoSec Review Question

> What happens to your HTTP gateway and LLM token spend when a user uploads a 60-page PDF and hits browser Refresh twice while waiting?

### Drop-In `AGENTS.md` Rule

- **S07-13:** Never run multi-step AI workflows synchronously inside blocking HTTP requests: stream fast replies under 8 seconds for sub-second Time-to-First-Token, and enqueue slow >10s AI runs behind 202 Accepted with Idempotency-Key deduplication and explicit cancel controls.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [insurance_claim_live_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/voice_ai_agents/insurance_claim_live_agent_team) — Decoupling fast interactive turn-taking from slow asynchronous background ADK compliance assembly
- [ai-deep-research-agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/generative_ui_agents/ai-deep-research-agent) — Streaming live step progress cards over AG-UI so users watch research unfold transparently

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The 42-Second Frozen Spinner That Charged Three Times

**Sam:** Welcome to Phase Three of Series Seven: Cost, Observability, Privacy, and Launch Gates! Let us start with speed. A Procurement team launched an AI contract analyzer that took forty-two seconds to read a vendor PDF inside one blocking HTTP request. Users stared at a blank spinner, clicked Analyze three times, hit a 504 gateway timeout, and paid for three full runs!

**Clara:** Picture walking up to our analyst floor counter! If you ask a quick question, the analyst answers live right away. If you hand over a sixty-page merger binder, you do NOT stand frozen at the window for forty minutes! The analyst hands you a numbered claim ticket and pings you when the packet is ready.

**Sam:** What exact timing thresholds tell our builders when to stream tokens live versus when to push an AI job onto a background queue?

### Act 2: Under 8 Seconds: Stream Tokens & Live Step Cards

**Clara:** For interactive replies finishing in two to eight seconds, optimize Time-to-First-Token! Stream words over Server-Sent Events the instant generation starts so users read sentence one in under a second instead of staring at a dead screen. Even better, look at Shubham Saboo's Deep Research Agent in Awesome LLM Apps. It streams live step cards over AG-UI showing 'Searching HR policy' and 'Checking citations' in real time!

**Sam:** Always pair streaming with an active Stop button that aborts the backend model request immediately! If an employee realizes mid-reply they uploaded the wrong file, cancelling in second two stops wasting tokens and frees the worker instantly.

**Clara:** One critical safety catch from Episode Four. If a response contains financial math or a policy citation that requires deterministic post-verification, stream progress status cards first, run the verifier on the buffered JSON. Reveal the verified table cleanly once checks pass!

### Act 3: Over 10 Seconds: Async Queues, 202 Accepted & Claim Tickets

**Sam:** Now what about heavy batch jobs like summarizing fifty customer interviews or building a full compliance packet that takes two full minutes?

**Clara:** Move anything over ten seconds onto a background job queue! The web server validates the input, saves a job row in Postgres with an Idempotency-Key so triple-clicks never spawn duplicate jobs. Returns HTTP 202 Accepted plus a job ID in fifty milliseconds! Look at Shubham Saboo's Insurance Claim Live Agent Team: live intake stays snappy while an async background team assembles the compliance packet!

**Sam:** Because the job sits safely in a durable queue, transient model rate limits retry with exponential backoff. Dead-letter alerts notify Ops if a giant malformed file fails three times. Users close their laptop and still get an email link when the packet finishes!

### Act 4: AI Default Trap vs. Latency-Split Execution

**Clara:** Most corporate API gateways and load balancers hard-kill idle HTTP connections at thirty or sixty seconds! Even if your prototype works on localhost, blocking AI handlers WILL drop connections in production.

**Sam:** Lock the Submit button in flight, generate one client Idempotency-Key per action, show live stage cards, and return a durable job link for heavy analysis. Zero phantom charges and zero impatient refresh clicks!

**Clara:** Always display a clear status bar with realistic ETA bands like 'Reading 14 pages, usually 45 seconds. ' Clear progress keeps employees calm without refreshing the tab!

### Act 5: Stream Fast Replies; Queue Heavy Thinking Behind 202

**Sam:** Stream interactive replies under eight seconds with a Stop button, and hand out 202 claim tickets with Idempotency-Keys for every slow AI workflow.

**Clara:** Next in Episode Fourteen: Model Routing! How pairing fast Flash-tier models with frontier reasoning models slashes AI bills by ninety percent without losing quality!
