# S03 Ep 14: Passing Third-Party Vendor Risk & DPA Questionnaires

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 3 · Compliance, Audits & Privacy Laws)  
> **Mental Model:** Customs Clearance for Sub-Contracted Carriers  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Marketing Ops team wants to connect a clever 49-dollar SaaS PDF extractor into their internal app. Procurement and Legal stall the launch for nine weeks because nobody checked whether the vendor had a SOC2 report, a signed DPA, or a subprocessor list.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders swipe a corporate card on a shiny new SaaS API or AI wrapper without checking its Trust Center, stalling launch for two months in Third-Party Risk Management (TPRM) review.
- **Production Rule:** Before integrating any new external API or SaaS vendor, run a 5-minute Trust Center pre-check for four exact artifacts: SOC2 Type II report, signed DPA, subprocessor list, and data residency/deletion terms.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
List every third-party API, database host, auth provider, email service, and AI vendor used by this repository. Format a clean Third-Party Vendor Inventory table showing vendor name, data sent, tier, and whether we can replace any unvetted vendor with an existing company-approved provider.
```

### Architecture / InfoSec Review Question

> Which third-party vendors receive company or customer data from this app, and do we have an active DPA and SOC2 review on file for each one?

### Drop-In `AGENTS.md` Rule

- **S03-14:** Never integrate an unvetted third-party SaaS API or hosted AI service without logging it in the Vendor Inventory and confirming SOC2 Type II + DPA coverage with InfoSec.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The $49 SaaS API That Stalled Launch for Nine Weeks

**Sam:** A Marketing Ops builder found a slick forty-nine-dollar-a-month startup API that parsed supplier PDFs beautifully. She wired it up in twenty minutes and submitted the app for launch.

**Sam:** Procurement and Legal froze the launch for nine solid weeks. The startup had no SOC2 report, no standard Data Processing Agreement, and forwarded uploaded PDFs to three unknown subcontractors. Why can one tiny API stall an entire project?

**Clara:** Because regulators and customers never blame your forty-nine-dollar subcontractor when data leaks. Your company carries one hundred percent of the legal liability for every outside vendor you plug into your pipes.

### Act 2: Customs Clearance for Sub-Contracted Carriers

**Clara:** At Airport Customs, if you hire a sub-contracted courier van to carry sealed diplomatic mail across town, that courier needs customs clearance too. In corporate security, checking that courier is called TPRM: Third-Party Risk Management.

**Sam:** And what exactly is a DPA, a Data Processing Agreement, in plain English?

**Clara:** A DPA is a binding legal promise from the vendor. They process your data strictly to run your service, never sell or train on it, report breaches within forty-eight hours, and delete data when you leave.

### Act 3: The Five-Minute Trust Center Pre-Check

**Sam:** How can a non-technical builder tell in five minutes whether a SaaS API will sail through TPRM or get stuck for three months?

**Clara:** Search the vendor's name plus the words Trust Center. Look for four green lights: active SOC2 Type Two or ISO 27001 certification, and a downloadable standard DPA. Check for a public subprocessor list plus clear US or EU residency and deletion terms.

**Sam:** If a cool new startup API has no Trust Center and no SOC2 report, save yourself nine weeks and do not wire real company data into it.

### Act 4: The Zero-Queue Superpower: Reuse Existing Approved Vendors

**Clara:** Before evaluating any new vendor at all, check your company's Approved Software Catalog. Your organization probably already has signed DPAs with AWS, Google Cloud, Azure, Cloudflare, Postgres hosts, and enterprise AI models that can parse PDFs with zero new vendor paperwork.

**Sam:** Our Marketing builder's company already paid for an approved enterprise multimodal AI API that parses PDFs natively. Using the cleared tool would have launched in two days instead of nine weeks.

**Clara:** Download the vendor's SOC2 Type Two summary and standard DPA PDFs upfront and attach both directly to your intake ticket. Doing the legwork shaves weeks off Procurement's queue.

**Sam:** When Procurement opens your ticket and finds both PDFs already attached, you skip three weeks of back-and-forth emails.

### Act 5: Maintain One Clean Vendor Inventory Table

**Clara:** Keep a four-row Vendor Inventory right inside SECURITY_SUMMARY.md listing every external service your app calls, what data tier crosses that wire, and the vendor's Trust Center link. Procurement loves clean inventories.

**Sam:** No hidden API calls, no surprise credit-card tools, and zero nine-week procurement freezes.

**Clara:** Also subscribe to each critical vendor's subprocessor email updates so you learn immediately if they move data processing to a brand-new country or subcontractor.

### Act 6: Your Vendor Inventory Prompt

**Clara:** Run this check before kicking off any vendor review. Scan our repo and build a Third-Party Vendor Inventory listing every external API, database, email, and AI provider. Show the data tier sent to each and flag swaps to approved corporate tools.

**Sam:** Check the Trust Center in five minutes and skip nine-week stalls. Next in Episode Fifteen, we zoom specifically into Enterprise AI Contracts: Zero Data Retention, training opt-outs, and regional model endpoints.
