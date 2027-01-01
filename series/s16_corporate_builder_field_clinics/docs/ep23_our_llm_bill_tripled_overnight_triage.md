# S16 Ep 23: Field Clinic 23: Emergency Triage When Your LLM Token Bill Triples Overnight

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 4 · AI Security, Cost Blowups & Day-2 Survival)  
> **Mental Model:** Shutting Off The Main Water Valve First Before Hunting Which Upstairs Pipe Burst  
> **Target Runtime:** ~4.2 min

---

## 1. The Workplace Incident

8:04 AM Slack panic: your daily LLM cloud bill jumped from $40 to $1,400 overnight! Clara and Sam walk through the exact 15-minute emergency triage shutting off bleeding first, spotting the 5 classic token-spike culprits, and installing permanent FinOps breakers.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Spending four hours hunting logs while a runaway retry loop or un-cached mega-prompt keeps burning $100 per hour on your corporate card.
- **Production Rule:** Execute Emergency FinOps Triage: (1) Cap or pause the bleeding key/feature flag FIRST, (2) Query Gateway logs grouped by `user_id`, `endpoint`, and `input_tokens`, (3) Fix the 5 classic culprits (infinite agent retry loop, uncapped chat history resending 50K tokens/turn, Pro model used on bulk cron, broken prompt-cache prefix, or one leaked key), and (4) Lock hard Redis daily spend breakers.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our AI Gateway telemetry and codebase for sudden 3x token cost spikes: group spend by user, route, and model tier, hunt infinite retry loops, unbounded conversation-history resends, broken static prompt-cache prefixes, and missing max-token / daily-spend circuit breakers.
```

### Architecture / InfoSec Review Question

> If one background worker enters an infinite retry loop at 2 AM, what automated dollar cap stops it before spending more than $25?

### Drop-In `AGENTS.md` Rule

- **S16-23:** Respond to AI bill spikes by capping spend FIRST, isolating top-spending routes/users in telemetry, fixing unbounded history/loops/cache misses, and enforcing hard daily per-tenant Redis spend breakers.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Minute 1: Shut Off The Water Valve FIRST, Ask Questions Second!

**Clara:** Welcome to Clinic Twenty-Three! Eight AM Monday morning, cloud billing pings Slack: your daily AI spend just exploded from forty dollars to fourteen hundred dollars overnight! Watch the rookie panic mistake: spending three hours reading code while the leak keeps burning one hundred dollars every hour!

**Sam:** Hold this mental model: Shutting Off The House Main Water Valve In Thirty Seconds FIRST Before Hunting Which Upstairs Pipe Burst! Step One: flip your AI kill-switch flag OR drop your provider workspace hard limit immediately!

### Act 2: Minutes 2–5: Group Gateway Logs By 3 Columns To Spot The Culprit Instantly

**Sam:** With bleeding stopped, run ONE thirty-second query across your AI Gateway telemetry grouping by `route`, `user_id`, `model`, total `input_tokens`, and call count! Instantly you know whether ten thousand calls fired from ONE broken loop OR five hundred calls each stuffed eighty thousand tokens into one prompt!

**Clara:** Quick security check: if calls appear on your cloud vendor dashboard that do NOT exist inside your Gateway logs, an API key leaked publicly! Rotate and revoke that key immediately!

### Act 3: The 5 Classic Token-Spike Culprits (99% Of Sudden Bill Explosions!)

**Clara:** Ninety-nine percent of sudden token explosions come from strictly FIVE culprits! One: a worker failing JSON parsing and retrying endlessly with zero max-retry cap! Two: an interactive chatbot resending ALL sixty previous messages plus full PDFs on every single reply, turning turn sixty into a five-dollar message! Three: someone accidentally changed a bulk nightly cron from `flash` to flagship `pro`! Four: inserting a dynamic timestamp at line ONE of your system prompt, silently breaking prefix caching! Five: one power user or bot hammering an un-rate-limited search box!

**Sam:** Culprit Four catches even senior engineers! Putting `Current time: 08:14:22` at the VERY top of your system prompt changes line one every second, destroying ninety-percent prompt caching overnight!

### Act 4: Permanent Surgery: 4 Hard FinOps Guardrails So It Never Happens Again

**Sam:** Install four permanent locks before turning traffic back on! Cap retries at three and agent tool calls at six! Trim or summarize chat history past the last eight turns! Pin static instructions cleanly at line one so prefix caching stays above eighty percent! And enforce hard daily per-tenant Redis spend breakers plus per-user rate limits!

**Clara:** Finally, wire automated Slack alerts at fifty and eighty percent of daily budget so you catch anomalies by ten AM instead of twenty-four hours later! Let us check the quietest silent cost multiplier on multi-agent and chat apps: missing Prompt Cache alignment. Frontier LLM providers discount repeated static system prompts and reference schemas by up to ninety percent, but only when the opening prefix stays byte-for-byte identical across calls. If your code injects `Current Timestamp: 13:42:08` on Line One of the system prompt. You break prompt caching on every single request and silently pay ten times more!

### Act 5: Report The Exact Fix Calmly To Finance Before Noon

**Clara:** Send Finance a calm three-line note before noon: exact root cause, exact one-time cost absorbed, and the new automated breaker making repeat spikes mathematically impossible! Move all dynamic user names, timestamps, and session variables to the very end of the prompt payload right above the latest user message. Combine fixed static prefixes with a hard daily Redis spend circuit breaker and cheap Flash-tier routing for extraction jobs. Most teams slash monthly AI spend by sixty to eighty percent in a single afternoon with zero drop in answer quality.

**Sam:** Next up in Clinic Twenty-Four: users keep uploading messy PDFs and screenshots packed with SSNs, IBANs. Customer emails, how do we redact them cleanly BEFORE any AI ever sees a pixel?

### Act 6: Clinic 23 Prescribed: Shut Valve, Query 3 Cols, Fix Cache & Lock Breakers!

**Clara:** Clinic Twenty-Three prescription locked! Shut the main valve in thirty seconds, query Gateway telemetry, fix the five classic culprits, and bolt hard Redis spend caps in place! See you in Clinic Twenty-Four!

**Sam:** Grab our 15-Minute AI Bill Emergency Runbook inside the Clinic Twenty-Three study guide! See you in Clinic Twenty-Four!
