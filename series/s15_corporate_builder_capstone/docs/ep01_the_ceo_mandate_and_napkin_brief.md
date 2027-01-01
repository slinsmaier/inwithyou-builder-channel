# S15 Ep 01: Capstone Ch 01: The CEO Mandate & Napkin Brief (Meridian Global's $4M Spend Leak)

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 1 · Discovery, Sizing & Architecture Blueprint)  
> **Mental Model:** Master Skyscraper Site Survey Checking Bedrock Before Pouring A Single Drop Of Concrete  
> **Target Runtime:** ~7.3 min

---

## 1. The Workplace Incident

Meridian Global's CEO asks Sam to fix $4.2M in silent vendor auto-renewals, duplicate SaaS contracts, and unverified supplier invoices across 12 countries. In Chapter 01 of our 36-chapter Corporate Builder Capstone, Clara and Sam turn a vague boardroom mandate into a sharp, scoped discovery brief.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Opening an AI coding IDE five minutes after a CEO meeting and generating a flashy 'AI Contract Chatbot' with zero discovery, zero baseline numbers, and zero clarity on who actually uses it.
- **Production Rule:** Start every flagship build with a structured 5-question Discovery Brief: quantify the hard P&L leak with FP&A, interview the 3 frontline user roles (Procurement, Finance AP, Legal), lock the narrow V1 wedge, explicitly write what V1 will NOT do, and define a 60-day CFO success gate.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before writing a single line of code for Meridian Global's Contract & Spend Intelligence Hub, interview me across 5 discovery dimensions: exact hard-dollar P&L leak and baseline metrics, the 3 daily user roles and workflows, narrowest V1 scope wedge, explicit Non-Goals to defer to V2, and Day-60 Scale-or-Kill criteria.
```

### Architecture / InfoSec Review Question

> Who owns the business P&L outcome of this system, which exact department workflows change on day one, and what explicit boundaries stop V1 scope from ballooning into an ERP replacement?

### Drop-In `AGENTS.md` Rule

- **S15-01:** Never scaffold code directly from an executive napkin brief; lock a hard P&L baseline, 3 frontline workflows, explicit V1 non-goals, and Day-60 success criteria first.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Welcome To The Series 15 Flagship Capstone: One Real System, Day 0 To Board Pitch

**Clara:** Welcome to Series Fifteen: The Corporate Builder Capstone! Across fourteen series, you learned system architecture, AI coding guardrails, InfoSec, SQL, integrations, cloud FinOps, production agents, modern data platforms, and corporate AI governance! Now we put EVERY SINGLE SKILL together on one real end-to-end corporate build!

**Sam:** Meet our flagship enterprise scenario: Meridian Global, a 450-person logistics and manufacturing company operating across twelve countries in the US and Europe! On Monday morning, the CEO walks over with a sticky note: 'Finance just found 4.2 million dollars leaking through silent vendor auto-renewals, duplicate SaaS contracts, and unverified supplier invoices! Build us a Contract and Spend Intelligence Hub!'

**Clara:** Hold one overarching mental model for all thirty-six Capstone chapters: Constructing A Flagship Skyscraper From Bedrock Soil Survey To Ribbon Cutting And Tenant Ops! Nobody pours concrete five minutes after hearing 'Build a tower!' First, we survey the ground!

### Act 2: Resisting The Day-1 Vibe-Coding Trap (Interview Frontline Staff First)

**Sam:** Instead of opening my coding IDE right away, I spend Tuesday running three twenty-minute interviews! Procurement shows me twelve hundred signed vendor PDFs scattered across SharePoint and email with zero renewal calendar! Accounts Payable shows me staff manually eyeballing NetSuite invoices against PDF rate cards! Legal shows me five days wasted hunting standard indemnity clauses in old MSAs!

**Clara:** Watch how sixty minutes of discovery exposes the real baseline! With FP&A co-signing our numbers, that 4.2-million-dollar leak breaks cleanly into three hard buckets: 1.8 million in missed ninety-day auto-renewal cancellation windows, 1.4 million in invoice overcharges above contracted PDF rates, and 1.0 million in duplicate regional software seats!

### Act 3: Picking The Narrowest High-ROI V1 Wedge (Say No To Boiling The Ocean)

**Clara:** Now draw an iron Scope Wall! If Sam tries replacing NetSuite, automating bank wires, and redlining contracts in Version One, the project dies in month nine! Lock a laser-sharp V1 Wedge hitting eighty percent of the cash leak in six weeks. Ingest vendor PDFs into one searchable vault, alert owners ninety days before renewal, and flag overcharged invoices for human AP review!

**Sam:** Put three explicit Non-Goals in bold right under V1 scope! Non-Goal One: ZERO automated wire payouts or NetSuite writes in V1! Non-Goal Two: ZERO replacement of DocuSign or ERP ledgers! Non-Goal Three: ZERO autonomous legal advice to suppliers!

### Act 4: Identifying Our 4 Stakeholder Personas & Exact Daily Actions

**Sam:** Every screen and permission rule now maps to four real people! Procurement uploads signed contracts and manages ninety-day renewal alerts! Finance AP inspects flagged overcharge exceptions with exact PDF page citations! Legal Counsel searches indemnity and termination clauses across twelve countries! And the CFO reads certified monthly savings inside our Semantic Layer!

**Clara:** Notice the critical compliance signals already flashing on day one! Meridian operates in both the US and Germany. That makes EU data residency, German Works Council transparency, regional tenant isolation, and zero-retention ZDR endpoints strict day-one rules!

### Act 5: Co-Signing The Day-60 Pilot Gate With The CFO Before Writing Code

**Clara:** Before creating a Git repo, Sam walks into the CFO's office with a one-page Pilot Charter! Budget cap: 18,000 dollars for sixty days covering Meridian's top one hundred fifty highest-spend vendor contracts! Scale Gate: catch at least 250,000 dollars in verified renewal savings or billing overcharges with under one percent math errors! Kill Gate: if deterministic verification accuracy drops or AP ignores alerts, we sunset cleanly at day sixty!

**Sam:** Because FP&A signed off on the baseline and saw hard Kill Criteria up front, the CFO approves the sixty-day pilot in twelve minutes flat! Even better, she assigns an FP&A partner straight onto our build team!

### Act 6: The 6-Phase Build Map Ahead Across All 36 Capstone Chapters

**Sam:** Here is our complete six-phase roadmap for Meridian Global! Phase One locks sizing, our one-page PRD, threat model, and repo gates! Phase Two builds our Postgres ledger, multi-tenant RLS, Okta SSO, async workers, and dbt Gold marts! Phase Three wires permissioned RAG, deterministic claim verifiers, blind legal panels, and 5-tier evals!

**Clara:** Phase Four walks live through InfoSec review, the Architecture Review Board, load tests, and FinOps breakers! Phase Five ships our friendly pilot, Red-Team Bash, production runbook, and Core Engineering handoff! And Phase Six proves verified dollar ROI to the board and hands you our Master 25-Hour `AGENTS. md` Operating System!

### Act 7: Chapter 01 Locked: Bedrock Surveyed, Scope Walled, CFO Co-Signed

**Clara:** Chapter One is locked! Bedrock surveyed, three real workflows mapped, non-goals walled off, and CFO pilot gates co-signed before writing a single line of code! Next up in Chapter Two: Sizing Trade-Offs and why we choose a boring Modular Monolith over seven flashy microservices for Meridian Global!

**Sam:** Grab Meridian Global's full Discovery Brief and Pilot Charter inside the Chapter One study guide! See you in Chapter Two!
