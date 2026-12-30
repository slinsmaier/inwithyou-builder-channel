# S07 Ep 19: AI Observability: Tracing Prompts, Tool Calls & Hallucinations

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 3 · Cost, Observability, Privacy & Launch Gates)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

An executive reports a weird AI answer from yesterday at 2 PM; the app only logged 'HTTP 200 OK', leaving engineers blind to whether RAG missed the page, a tool timed out, or the LLM hallucinated.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders rely on generic HTTP 200 logs (blind to retrieval misses and tool retries) or dump raw unredacted prompts containing customer PII straight into third-party log buckets.
- **Production Rule:** Emit one correlated PII-scrubbed structured trace per AI interaction capturing trace_id, prompt_version, model_id, retrieved chunk_ids and scores, tool call verdicts (allow/deny/retry), post-verifier outcome, latency, and token cost; monitor 5 live AI health metrics continuously.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Wire structured PII-scrubbed AI tracing across our entire agent pipeline: link every request under one trace_id logging prompt_version, pinned model_id, retrieved chunk_ids + relevance scores, YAML policy decisions, post-verifier pass/fail, latency, and token spend, and strip emails, SSNs, and secrets before writing logs.
```

### Architecture / InfoSec Review Question

> If an executive challenges one AI output from three days ago, can you trace the exact retrieved chunks and tool calls in 60 seconds without storing raw customer PII inside your log store?

### Drop-In `AGENTS.md` Rule

- **S07-19:** Instrument every AI turn with one PII-scrubbed structured trace linking prompt_version, model_id, retrieved chunk_ids/scores, tool policy verdicts, post-verifier checks, latency, and token cost, and alert on refusal spikes, verifier catches, and policy denies.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [ai_agent_governance](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/single_agent_apps/ai_agent_governance) — Immutable audit trails recording every allowed, escalated, and denied tool invocation
- [ai_agent_framework_crash_course (OpenAI SDK Tracing)](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/ai_agent_framework_crash_course) — Built-in structured trace spans across tool calls, handoffs, and guardrail evaluations

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why 'HTTP 200 OK' Tells You Zero About A Bad AI Answer

**Sam:** Traditional web monitoring fails AI apps completely! Yesterday at two in the afternoon, our Sales VP asked the copilot about an enterprise discount rule and got a totally backwards answer. Our server dashboard showed green 'HTTP 200 OK'! Nobody could tell if vector search missed the document, an MCP tool timed out, or the model hallucinated!

**Clara:** Builders fall into two opposite ditches! Ditch One logs nothing except HTTP 200, leaving you totally blind. Ditch Two dumps every raw unredacted prompt straight into cloud logs, leaking customer emails, contracts, and secrets to anyone with log access! Production AI Observability sits right down the clean middle lane.

**Sam:** Show me the exact anatomy of ONE structured AI trace so any on-call builder can pinpoint root cause in sixty seconds!

### Act 2: Anatomy Of A 60-Second PII-Scrubbed AI Trace

**Clara:** Every AI request gets ONE unique trace ID linked across four clean spans! Span One logs metadata: prompt_version, pinned model_id, user tenant ID, and scrubbed intent class. Span Two logs retrieval: exact chunk IDs returned, relevance scores, and whether minimum relevance passed or triggered refusal!

**Sam:** Span Three logs every tool call and its YAML policy verdict: ALLOWED, DENIED, or HUMAN APPROVED, plus tool duration and any deduplication hits! Span Four logs the post-generation verifier result, total latency, cached versus uncached token counts, and exact dollar cost down to the fraction of a cent!

**Clara:** Now when that Sales VP reports a weird 2 PM reply, you paste ONE trace ID and see in ten seconds: 'Aha! Chunk 402 scored zero point three-one because Finance renamed the discount PDF! ' You fix the root cause instead of guessing at prompts.

### Act 3: Five Live AI Health Metrics That Catch Drift Early

**Sam:** Besides debugging one bad ticket, what live metrics alert our team that quality is slipping BEFORE executives complain in Slack?

**Clara:** Watch five live needles! One: Refusal Rate, because a sudden jump means your document sync broke or permissions shifted. Two: Post-Verifier Catch Rate, because rising math mismatches warn of model drift. Three: YAML Policy Deny Spikes, which flag active prompt-injection probing! Four and Five: p95 latency and daily dollar cost per active user!

**Sam:** Watching cached versus uncached input tokens on that live dashboard catches silent FinOps bugs fast! If someone accidentally inserts a timestamp on line one of a prompt, uncached spend spikes within an hour and alerts Ops immediately.

**Clara:** Display a tiny copyable Reference ID in the corner of every AI reply! When an employee messages Helpdesk with a screenshot, that six-character ID jumps straight to the exact server trace.

### Act 4: AI Default Trap vs. Scrubbed End-to-End Tracing

**Sam:** Wire a deterministic PII scrubber right inside your telemetry pipeline BEFORE logs leave your app server! Strip emails, phone numbers, account numbers, and tokens automatically, and set short thirty-day retention windows on debug payload stores.

**Clara:** Put a quiet thumbs-down button on every reply that attaches directly to that exact trace ID! Every week, export ten thumbs-down traces straight into your Bug-to-Eval Flywheel from Episode Sixteen. Test your PII log scrubber with fake emails and SSNs inside unit tests so a careless debug print statement never leaks data later.

### Act 5: If You Cannot Trace The Chunks And Tools, You Are Flying Blind

**Sam:** Correlate prompt version, retrieved chunks, YAML policy verdicts, verifier checks, and cost under one PII-scrubbed trace ID so you never fly blind.

**Clara:** Now let us go deeper on that privacy boundary! Next in Episode Twenty: PII Redaction, Enterprise Zero Data Retention, and when local models win!
