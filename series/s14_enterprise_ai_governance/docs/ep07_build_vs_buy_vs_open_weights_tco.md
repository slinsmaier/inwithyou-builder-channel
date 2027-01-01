# S14 Ep 07: True 3-Year TCO: Build vs. Buy AI SaaS vs. Self-Hosted Open Weights

> **Series:** Enterprise AI Governance, Legal, Procurement & Org Playbooks (Phase 3 · AI Economics, TCO & Vendor Strategy)  
> **Mental Model:** Renting A Fleet Car vs. Leasing Custom Vans vs. Buying Your Own Repair Garage  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

An engineering lead pitches self-hosting an open-weights model to 'save API token fees,' forgetting $180,000 a year in dedicated GPUs and ML ops engineers. Meanwhile Sales wants to buy a $90,000 SaaS wrapper for a workflow you could build on Postgres in two weeks. Clara and Sam run the honest 3-year TCO math.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Comparing raw API token costs against 'free' open-source model weights while ignoring 24/7 GPU instance rent, on-call ML engineers, eval maintenance, and model upgrade labor.
- **Production Rule:** Score every AI initiative on 3-Year Total Cost of Ownership (licenses + tokens + GPUs + engineering maintenance): Buy mature commodity SaaS (meeting notes, helpdesk), Build custom apps over managed cloud APIs (Vertex/Bedrock/OpenAI) for core proprietary workflows, and Self-Host open weights strictly for hard zero-egress privacy or ultra-high steady volume.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Calculate an honest 3-Year TCO comparison for our planned AI workflow across 3 options: (A) Turnkey Enterprise SaaS, (B) Custom internal app calling managed cloud ZDR APIs, and (C) Self-hosted open-weights GPUs. Include engineering build time, annual maintenance headcount, GPU idle burn, and token spend at 1x and 5x volume.
```

### Architecture / InfoSec Review Question

> Does our 'free open-weights' proposal account for 24/7 GPU cluster cost, model security patching, and dedicated ML ops staffing. or only zero API token bills?

### Drop-In `AGENTS.md` Rule

- **S14-07:** Compare AI Build, Buy, and Self-Host choices strictly on 3-Year Total Cost of Ownership including engineering maintenance and GPU idle burn, defaulting to Buy for commodity tools and managed APIs for custom workflows.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The 'Free Open-Source Model' Proposal That Cost $300K A Year

**Clara:** Welcome to Episode Seven! Every executive eventually hears this pitch: 'Why pay API token fees when open-weights models are totally free?' Then Finance sees the real invoice: dedicated high-memory GPUs idling eighty percent of the night plus one full-time ML engineer keeping inference servers alive! Free weights just became a 300,000-dollar annual fixed cost!

**Sam:** Hold this mental model: Buying A Turnkey Rental Car versus Building A Custom Van versus Opening Your Own Engine Factory! Only count all three years of fuel, mechanics, and downtime together!

### Act 2: The 3-Lane Decision Matrix: Commodity vs. Core Edge vs. Strict Egress

**Clara:** Route every AI project into one of three honest lanes! Lane One is Buy SaaS: meeting transcription, coding IDEs, and standard support chat! Never burn six months of engineering salary rebuilding commodity tools you can license cleanly for thirty dollars a seat! Lane Two is Build Over Managed Cloud APIs: proprietary pricing engines, custom ERP reconciliation, and unique customer apps! You pay strictly per token with zero GPU babysitting!

**Sam:** Lane Three is Self-Hosting Open Weights! Self-hosting wins ONLY in two real cases! First: hard air-gapped privacy vaults like defense or private HR. Second: steady high volume over fifty thousand dollars a month where GPUs run hot all day!

### Act 3: The Hidden Maintenance Iceberg In Custom AI Apps

**Sam:** Watch out for the maintenance iceberg when you choose Build! An AI coding agent might build a contract reviewer in two weeks! Still budget twenty-five percent of build effort every year for model deprecations, eval maintenance, SSO updates, and bug fixes!

**Clara:** On the Buy side, spot thin AI wrapper markups! Suppose a vendor charges 120,000 dollars a year for a thin PDF summarizer with zero deep ERP workflow value. Building a lean governed tool in-house wins easily!

### Act 4: The 4-Row TCO Napkin Table Every CFO Approves In 5 Minutes

**Clara:** Bring a crisp four-row TCO table to every budget review! Row One: annual SaaS seats or managed API token spend modeled at BOTH launch volume and five-times adoption! Row Two: cloud hosting or dedicated GPU rent! Row Three: engineering build cost plus twenty-five percent annual maintenance! Row Four: switching cost if you swap vendors in year two!

**Sam:** Best pragmatic rule of all: validate product value FIRST on fast managed cloud APIs! Never pre-buy dedicated GPU reservations until real daily traffic proves the ROI pays for hardware twice over! Review your API invoice monthly alongside engineer support hours so Finance always sees true unit economics!

### Act 5: Avoid Fine-Tuning Too Early (Prompt + RAG Beats Custom Training 95% Of The Time)

**Sam:** One huge cost trap deserves a flashing red light: custom model fine-tuning! Vendors love pitching expensive custom fine-tuning projects to 'teach the model your company knowledge.' Fine-tuning bakes facts into stale weights that go outdated next Tuesday! Grounded RAG over fresh documents plus crisp structured prompts beats fine-tuning ninety-five percent of the time!

**Clara:** Reserve fine-tuning strictly for distilling a proven high-volume classifier into a tiny cheap model AFTER your golden eval set proves stable accuracy for six straight months! Keep your TCO sheet updated every six months as token prices keep falling rapidly across frontier providers!

### Act 6: Takeaway: Buy Commodity, Build On Managed APIs, Price All 3 Years

**Clara:** Lock in Episode Seven! Price all three years honestly including maintenance and idle GPU burn, buy commodity AI SaaS, build core workflows on managed APIs, and skip premature fine-tuning! Next up in Episode Eight: writing an AI Business Case your CFO actually trusts!

**Sam:** Grab our 3-Year AI TCO Calculator template inside the Episode Seven study guide!
