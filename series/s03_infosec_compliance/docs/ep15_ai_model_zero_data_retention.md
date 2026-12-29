# S03 Ep 15: Enterprise AI Contracts: Zero Data Retention & Training Opt-Outs

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 3 · Compliance, Audits & Privacy Laws)  
> **Mental Model:** Shred-On-Read Diplomatic Pouch  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Legal Ops team switches from consumer AI chat to a paid API key assuming 'paid API means zero retention.' During an enterprise review, Privacy points out the default API tier still caches prompts for thirty days for abuse monitoring unless Zero Data Retention (ZDR) is explicitly contracted.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders assume any paid AI API key automatically guarantees zero logging, overlooking default 30-day abuse-monitoring retention caches or regional data transfers that fail Legal and Privacy sign-off.
- **Production Rule:** Understand all three enterprise AI contract layers (No-Training Guarantee, Zero Data Retention / ZDR, and Regional Processing via Vertex AI, Bedrock, Azure, or contracted ZDR endpoints) and verify which tier your key actually activates.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Inspect every LLM API call in this repository: verify our base URL routes exclusively through our company's approved enterprise ZDR endpoint (Vertex/Bedrock/Azure or contracted ZDR gateway), disable optional provider prompt logging headers, and document our data region.
```

### Architecture / InfoSec Review Question

> Does your AI model endpoint disable both model training AND 30-day abuse-monitoring prompt logs under an active Zero Data Retention addendum?

### Drop-In `AGENTS.md` Rule

- **S03-15:** Configure all production LLM clients to hit company-approved enterprise ZDR endpoints with explicit data residency and zero optional prompt logging.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Paid API Key That Still Cached Prompts for 30 Days

**Sam:** A Legal Ops team built an internal contract clause reviewer using a paid commercial LLM API key. In their privacy review, they proudly wrote: paid API calls are never trained on, so zero contract data is ever stored.

**Sam:** Their Privacy Officer pointed straight to paragraph four of standard API terms. Even without training, standard paid APIs cache prompts on vendor disks for up to thirty days for abuse monitoring. Wait: training opt-out and Zero Data Retention are NOT the same thing?

**Clara:** Totally different! Mixing those two guarantees up is the number-one reason enterprise Legal teams slow down AI apps today.

### Act 2: Shred-On-Read Diplomatic Pouch

**Clara:** Picture three different ways a customs translator handles a confidential contract. Tier one, Consumer Free or Personal Plus: the translator photocopies your contract to study and improve their future training.

**Sam:** Tier two, Standard Paid API: the translator promises never to train on your contract, yet locks a temporary copy in a security drawer for thirty days to audit for abuse.

**Clara:** Tier three, Enterprise Zero Data Retention, or ZDR: shred-on-read. The model reads your prompt purely in volatile RAM, returns the answer over TLS, and discards every token instantly with zero disk logging and zero human reviewers.

### Act 3: How Big Companies Get ZDR Fast: Cloud Model Hosting

**Sam:** Do we have to negotiate a giant custom contract directly with every model lab just to get Zero Data Retention?

**Clara:** Usually not! Call frontier models through your existing cloud platform like Vertex AI, AWS Bedrock, or Azure AI Foundry. You inherit your company's signed cloud DPA, pin US or EU regions, and unlock Zero Data Retention cleanly.

### Act 4: Watch Regional Residency & Stateful API Features

**Clara:** Watch two code-level traps even when your company DOES have a ZDR contract. Trap one: stateful assistant APIs or `store: true` flags that explicitly ask the vendor to save conversation threads or uploaded PDFs on their servers. Trap two: hitting a global endpoint when EU customers require Frankfurt-only processing.

**Sam:** Keep production LLM calls stateless, store conversation history inside your own company Postgres database instead of the AI vendor's cloud, and pin the exact regional endpoint URL.

**Clara:** Double-check your own backend logs too. Buying a Zero Data Retention AI contract does zero good if your own app prints raw legal contracts into third-party log aggregators.

**Sam:** Right: enforce ZDR at the model vendor AND scrub sensitive text from your own server logs so the whole chain stays airtight.

### Act 5: When Is Standard 30-Day API Fine vs. Strict ZDR Mandatory?

**Sam:** Wait: does a Tier One public marketing blog helper need strict Legal ZDR, or should we match the AI tier to our Data Passport tier?

**Clara:** Always match the plane to the passport! Public or low-risk Internal drafts can run on any standard company-approved API. Confidential customer data, M and A documents, legal contracts, and Restricted records must strictly require enterprise ZDR and pinned regional endpoints.

**Clara:** Save one screenshot of your cloud console showing ZDR active and your pinned region right inside SECURITY_SUMMARY.md so Legal signs off on the first read.

### Act 6: Your Enterprise AI Endpoint Audit Prompt

**Clara:** Run this check on every AI-powered tool before Legal review. Audit all LLM client configs in this repo and verify base URLs route through our enterprise ZDR gateway. Pin our cloud region and confirm zero stateful vendor storage flags are active.

**Sam:** That wraps Phase Three: Compliance, Audits, and Privacy Laws. Next in Episode Sixteen, we kick off our final Phase Four on Threat Modeling and Incident Readiness with the Ten-Minute Threat Model any non-technical builder can run.
