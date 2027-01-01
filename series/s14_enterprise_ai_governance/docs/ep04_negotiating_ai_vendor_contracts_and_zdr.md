# S14 Ep 04: Negotiating AI Vendor Contracts (ZDR, Training Opt-Outs & IP Indemnity)

> **Series:** Enterprise AI Governance, Legal, Procurement & Org Playbooks (Phase 2 · AI Procurement, Legal Contracts & IP Safety)  
> **Mental Model:** Commercial Armored Lease Specifying Zero Copying, Zero Subleasing & Full Liability Cover  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

A shiny AI SaaS vendor swears on Zoom 'We never train on your data,' yet Section 11.4 of their Terms of Service quietly grants them a perpetual license to 'improve services using aggregated outputs' and routes prompts through an unnamed subprocessor. Clara and Sam decode the 5 contract clauses every buyer must lock before signing.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Trusting a sales rep's verbal 'we never train on customer data' while signing standard click-through SaaS terms that allow 30-day abuse-monitoring human review, vague 'service improvement' rights, and unannounced model subprocessors.
- **Production Rule:** Require a signed Enterprise AI Addendum containing 5 non-negotiable clauses: (1) Explicit No-Training covering inputs, outputs, and derived metadata, (2) Contractual Zero Data Retention (ZDR) + no human prompt review for confidential tiers, (3) Subprocessor transparency + 30-day change notice, (4) Customer ownership of outputs + third-party IP indemnification, and (5) Clean data-exit & deletion certification.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Review this AI vendor's Terms of Service and Data Processing Addendum against our 5 Enterprise AI Contract Musts: flag any hidden 'service improvement' training carve-outs, 30-day abuse-log retention windows, unnamed LLM subprocessors, missing IP indemnity caps, or weak deletion clauses, and generate crisp redline fallback language for Legal.
```

### Architecture / InfoSec Review Question

> Does our signed MSA explicitly bind both the SaaS vendor AND their upstream LLM model subprocessor to Zero Data Retention and zero model training. or only their marketing trust page?

### Drop-In `AGENTS.md` Rule

- **S14-04:** Never send confidential corporate data to an AI vendor on verbal sales promises or consumer click-through terms; lock No-Training, ZDR, subprocessor notice, IP indemnity, and verified deletion in writing first.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Sales Call Promise vs. Section 11.4 Of The Click-Through Terms

**Clara:** Welcome to Episode Four! Every corporate buyer has lived this exact Zoom call. The AI startup rep smiles and says: 'Don't worry, we NEVER train on customer data!' Then Legal opens Section 11.4 of their Terms of Service and reads: 'Vendor retains a perpetual license to analyze inputs and outputs to improve and develop services.' Sales promises vanish in court. only signed clauses survive!

**Sam:** Hold this mental model: A Commercial Vault Lease Specifying Zero Copying, Zero Subleasing, And Full Insurance! Whether you buy an LLM API or an AI-powered CRM wrapper, lock five crystal-clear contract clauses before uploading confidential data!

### Act 2: Clauses 1 & 2: Hard No-Training + Contractual Zero Data Retention (ZDR)

**Clara:** Clause One is Explicit No-Training! Strike vague 'service improvement' loopholes and state plainly that neither the vendor NOR any upstream model subprocessor may train, fine-tune, or evaluate models on your inputs, outputs, or embeddings! Clause Two is Zero Data Retention, or ZDR! Many APIs promise 'no training' while STILL logging prompts for thirty days for abuse monitoring where human contractors can inspect them! For confidential legal, HR, or customer data, require contractual ZDR so prompts process strictly in RAM and vanish immediately!

**Sam:** Use a fast procurement shortcut! Call foundation models through your signed cloud VPC like Vertex AI, Bedrock, or Azure OpenAI. You inherit your existing MSA, BAA, and ZDR guarantees with zero new paperwork!

### Act 3: Clause 3: Subprocessor Flow-Down (Who Actually Sees Your Prompts?)

**Sam:** Clause Three catches ninety percent of AI SaaS wrapper startups! Even if Vendor A signs a strict privacy contract with you, ask: 'Which upstream LLM APIs, vector databases, and eval logging tools receive our prompts?' Require a published subprocessor list, mandatory flow-down of equal ZDR terms, and thirty-day written notice before adding new AI model providers!

**Clara:** Watch specifically for prompt-tracing and eval vendors on their subprocessor list! Many startups promise zero retention on the LLM while accidentally shipping full customer prompts to an unvetted trace-logging startup!

### Act 4: Clauses 4 & 5: Output Ownership, IP Indemnity & Verified Exit Deletion

**Clara:** Clause Four locks Output Ownership and IP Indemnity! Confirm your company owns 100 percent of generated outputs, and require major enterprise AI vendors to defend and indemnify you if their model spits out third-party copyrighted material unmodified! Clause Five is Clean Exit: guarantee full data export plus a signed deletion certificate purging your embeddings and vector indexes within thirty days of cancellation!

**Sam:** Throw in one FinOps bonus right in the order form: require hard usage alerts at eighty percent of annual token or credit tiers and ban surprise auto-renewing overage multipliers!

### Act 5: Your 3-Step Procurement Fast-Track Without Waiting 4 Months

**Sam:** Never wait four months sitting idle while lawyers trade redlines! Run your two-week technical pilot using 100 percent synthetic fake data. zero legal blocker! Meanwhile hand the vendor your pre-approved two-page AI Addendum or buy through AWS/GCP Marketplace to burn down existing cloud commitments cleanly!

**Clara:** Once Legal signs the addendum and verifies ZDR is toggled on inside the vendor admin console, unlock production data cleanly with zero risk! Keep a copy of every signed AI addendum linked straight inside your central AI System Registry so Procurement never chases missing PDFs at renewal time!

### Act 6: Takeaway: Lock All 5 Clauses In Writing Before Real Data Enters

**Clara:** Lock in Episode Four! Never trust verbal sales promises! Require explicit No-Training, contractual ZDR, subprocessor flow-down, IP indemnity, and verified deletion in writing before real corporate data enters any vendor! Next up in Episode Five: running a razor-sharp 30-Minute AI Vendor Security & Privacy Diligence Review!

**Sam:** Grab our 5-Clause AI Contract Redline Checklist inside the Episode Four study guide!
