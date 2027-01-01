# S14 Ep 10: Multi-Vendor Model Routing & Avoiding Foundation-Model Lock-In

> **Series:** Enterprise AI Governance, Legal, Procurement & Org Playbooks (Phase 3 · AI Economics, TCO & Vendor Strategy)  
> **Mental Model:** Universal Power Grid Transfer Switch Shifting Smoothly Between Generators Without Flickering  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

Your primary LLM provider suffers a 4-hour outage during quarter close. OR deprecates the exact model version powering your support bot with 60 days notice. Clara and Sam show how one thin AI Gateway, vendor-neutral prompts, and golden evals let you switch models cleanly in one afternoon.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Scattering hardcoded single-vendor SDK calls and proprietary assistant-thread APIs across 40 microservices. making an outage fatal and a model migration a 3-month rewrite.
- **Production Rule:** Route every LLM call through ONE thin internal AI Gateway handling keys, rate limits, PII scrubbing, token logging, and task-based model routing; store conversation state and RAG strictly in your own Postgres database (never vendor-hosted black-box threads); and keep golden evals ready to benchmark a replacement model in one afternoon.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design a thin corporate AI Gateway protecting us from single-LLM outages and lock-in: (1) central proxy mapping logical task names (`fast_extract`, `deep_reason`, `vision_parse`) to concrete models with automatic failover, (2) keep all chat memory, RAG indexes, and evals inside our own Postgres instead of proprietary vendor threads, and (3) run our golden eval suite against backup models quarterly.
```

### Architecture / InfoSec Review Question

> If our primary foundation model suffers a 6-hour outage or deprecates our pinned snapshot next quarter, can we fail over to a secondary ZDR model cleanly without losing chat history or accuracy?

### Drop-In `AGENTS.md` Rule

- **S14-10:** Route all LLM calls through one thin AI Gateway keyed by logical task tier, own conversation state and RAG in your own database, and test backup models quarterly against your golden eval suite.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The 4-Hour Model Outage & The 60-Day Deprecation Email

**Clara:** Welcome to Episode Ten! Here is a reality check nobody mentions during shiny hackathons: individual LLM snapshots retire roughly every twelve months, and every major provider experiences multi-hour outages! Suppose forty apps hardcode one proprietary SDK and store history in that vendor's closed Threads API! One outage freezes operations, and one deprecation triggers a three-month panic rewrite!

**Sam:** Hold this mental model: A Hospital Power Transfer Switch Shifting Smoothly To A Backup Generator Without Flickering The Lights! Portability takes three simple architectural habits on day one!

### Act 2: Habit 1: Route Every App Through One Thin Corporate AI Gateway

**Clara:** Habit One: stop apps from calling raw vendor model IDs directly! Route every internal app through ONE thin corporate AI Gateway (like LiteLLM, Portkey, Cloudflare AI Gateway, or a tiny FastAPI proxy)! Apps request a LOGICAL tier. `fast_extract`, `deep_reason`, or `multimodal_vision`! The Gateway owns API keys, token budgets, PII scrubbing, structured cost logs, and mapping each tier to today's best ZDR model!

**Sam:** When a faster, cheaper model launches next month, update ONE Gateway config line after evals pass! Thirty internal apps upgrade simultaneously with zero code edits! Plus every team automatically inherits consistent PII redaction, token caps, and SOC2 audit logs without duplicating boilerplate code across thirty separate repositories!

### Act 3: Habit 2: Own Your State, Memory & RAG In YOUR Database

**Sam:** Habit Two exposes where real AI lock-in actually hides! Real lock-in hides in storing user conversation memory, uploaded files, and vector embeddings inside a single vendor's proprietary hosted Threads vault! Plain chat calls swap in minutes! Keep models strictly stateless! Store conversation history, document manifests, and RAG chunks inside YOUR OWN Postgres database!

**Clara:** When your backend owns all state and sends clean JSON messages per turn, swapping from Vendor A to Vendor B during a four-hour outage loses zero user context!

### Act 4: Habit 3: Quarterly Backup-Model Drills Using Your Golden Eval Suite

**Clara:** Warning: an untested fallback model is just a hidden outage! Different models format JSON or follow refusal instructions slightly differently! Habit Three: run your golden eval suite against your backup ZDR model once a quarter! Confirm structured schemas parse cleanly and refusal accuracy stays above ninety percent BEFORE you ever need live failover!

**Sam:** Procurement adores Habit Three too! Walking into an enterprise AI renewal able to show live passing eval scores on a competing model earns serious volume discount immediately! Document your exact five-minute failover runbook right beside your gateway config so on-call switches smoothly under pressure!

### Act 5: Don't Over-Abstract Too Early: Keep The Gateway Boring And Thin

**Sam:** One practical caution: keep your AI Gateway razor-thin! Centralize auth, ZDR enforcement, token telemetry, rate limits, and failover! NEVER shove department business logic or custom prompt templates inside the shared gateway. let product teams own their own prompts and evals independently!

**Clara:** And always pin explicit dated model snapshots in production rather than floating `-latest` aliases, so a silent Friday provider update never shifts customer outputs without passing your eval gate first! Log gateway latency and failover events into your observability dashboard so SREs spot degraded upstream providers in under sixty seconds and switch lanes smoothly! Automated failover turns vendor outages from board emergencies into silent background blips!

### Act 6: Takeaway: 1 Thin Gateway + Owned State + Tested Fallbacks

**Clara:** Lock in Episode Ten! Route logical task tiers through one thin AI Gateway and keep all memory and RAG in Postgres! Pin snapshots and drill backup models quarterly so outages never make you flicker! Next up in Episode Eleven: AI Centers of Excellence versus Federated Builders. scaling innovation without bureaucracy!

**Sam:** Grab our AI Gateway Routing YAML and Quarterly Failover Checklist inside the Episode Ten study guide!
