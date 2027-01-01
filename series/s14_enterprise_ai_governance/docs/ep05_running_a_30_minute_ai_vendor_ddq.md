# S14 Ep 05: Running A 30-Minute AI Vendor Security & Privacy Diligence Review

> **Series:** Enterprise AI Governance, Legal, Procurement & Org Playbooks (Phase 2 · AI Procurement, Legal Contracts & IP Safety)  
> **Mental Model:** Used-Car Mechanic Pre-Purchase Inspection Checking The Engine Under The Paint  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

Traditional 300-question security spreadsheets take eight weeks and still miss AI-specific flaws like cross-tenant vector bleed and unguarded prompt logs. Clara and Sam show non-engineers how 10 surgical questions expose weak AI vendors in one 30-minute diligence call.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Assuming a shiny 'SOC2 Compliant' homepage badge guarantees safe AI architecture, or emailing a bloated 300-row legacy IT questionnaire that never asks about vector isolation, evals, or prompt retention.
- **Production Rule:** Run a focused 30-minute AI Vendor Diligence Check: inspect real SOC2 Type II report scope & bridge letters, verify tenant isolation across SQL + vector stores + caches, check SSO/SCIM + RBAC granularity, confirm prompt-injection & refusal tests, and verify regional data residency plus incident SLAs.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Prepare a 30-minute AI Vendor Diligence Scorecard for evaluating Vendor X: list 10 sharp AI-specific technical & security questions covering SOC2 Type II scope, vector/RAG tenant isolation, ZDR subprocessor chain, SSO/SCIM, prompt-injection defense, and data deletion, with explicit Red-Flag vs. Green-Flag answer rubrics.
```

### Architecture / InfoSec Review Question

> Does the vendor's SOC2 Type II report actually cover their new AI agent and vector database cluster. or only their legacy core web app from two years ago?

### Drop-In `AGENTS.md` Rule

- **S14-05:** Never rely solely on homepage compliance badges or legacy IT spreadsheets; run a 10-question AI-specific vendor check verifying SOC2 Type II scope, vector tenant isolation, SSO/SCIM, ZDR chain, and deletion proofs.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why A 300-Row Security Spreadsheet Still Misses Fatal AI Bugs

**Clara:** Welcome to Episode Five! Here is a painful procurement truth! A vendor can ace a 300-question legacy spreadsheet covering firewalls and office badges. Meanwhile they still dump every customer's confidential PDFs into ONE unfiltered shared vector index!

**Sam:** Picture our mental model: A Veteran Mechanic Running A Thirty-Minute Pre-Purchase Inspection Under The Hood! Ignore the shiny fresh paint on the trust page! Ten surgical questions tell you in thirty minutes whether an AI vendor built a vault or a cardboard demo!

### Act 2: Questions 1 To 3: Real SOC2 Type II Scope, Pen Tests & Subprocessors

**Clara:** Start with Questions One through Three! Question One: 'Share your actual SOC2 Type II report. NOT Type One. and confirm the audit scope explicitly includes your new AI pipeline!' Many vendors flaunt a SOC2 badge covering ONLY their old billing app! Question Two: 'Share the executive summary of your latest third-party penetration test, including prompt-injection checks!' Question Three: 'Name every LLM provider, vector DB, and logging tool that sees our prompts!'

**Sam:** Quick reminder for non-engineers: SOC2 Type One only checks that policies EXIST on one single day! Type Two verifies those controls actually operated cleanly over six to twelve straight months!

### Act 3: Questions 4 To 6: Tenant Isolation Across SQL, Vectors & Caches

**Sam:** Now pop the hood with Questions Four through Six! Question Four: 'How do you isolate Customer A from Customer B inside your database, your vector search index, AND your semantic cache?' Question Five: 'Do you enforce document-level ACL permissions inside RAG retrieval, or does every employee see every uploaded company doc?' Question Six: 'Are encryption keys managed per tenant, and which cloud region hosts our data?'

**Clara:** Listen closely to HOW they answer Question Four! Pros answer in ten seconds: 'Postgres RLS plus per-tenant vector namespaces tested in CI!' If the vendor hesitates and says 'We filter by org ID in our prompt template,' close the laptop politely and move on!

### Act 4: Questions 7 To 10: Identity, Guardrails, Evals & Exit Speed

**Clara:** Close the thirty-minute call with Questions Seven through Ten! Question Seven: 'Do you support SAML SSO, SCIM instant offboarding, and exportable audit logs without a crazy 'enterprise tax'?' Question Eight: 'Can we cap spend and require human approval before your agent executes writes or sends emails?' Question Nine: 'How do you evaluate hallucinations before shipping prompt updates?' Question Ten: 'What is your breach-notification window, and how fast do our embeddings purge on exit?'

**Sam:** Great engineering-led vendors actually LOVE those ten questions. they hand over clean architecture diagrams in five minutes! Only hand-waving hype wrappers squirm!

### Act 5: Scoring Green / Yellow / Red Without Blocking Lean Innovation

**Sam:** Score proportionally to data tier! A tiny three-person AI design tool used ONLY on public marketing blog posts does not need a Fortune 500 bank audit! A vendor ingesting customer contracts, HR records, or ERP invoices MUST score green across all ten questions!

**Clara:** Log any yellow findings inside a simple ninety-day follow-up tracker so startups that promise 'SCIM ships next quarter' actually deliver before renewal! Re-run your quick ten-question check once a year before major renewals whenever a SaaS vendor launches brand-new autonomous agent features!

### Act 6: Takeaway: 10 Sharp Questions Beat 300-Row Bureaucracy

**Clara:** Lock in Episode Five! Skip bloated legacy questionnaires and inspect under the hood in thirty minutes using our ten surgical AI vendor questions! Next up in Episode Six: Copyright, IP ownership, and Open-Source License traps in AI-generated code and marketing assets!

**Sam:** Download our printable 10-Question AI Vendor Scorecard with Green/Red rubrics inside the Episode Five study guide!
