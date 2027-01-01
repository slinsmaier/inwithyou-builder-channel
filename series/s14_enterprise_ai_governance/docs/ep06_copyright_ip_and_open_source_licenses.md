# S14 Ep 06: Copyright, IP Ownership & Open-Source License Traps In AI Code

> **Series:** Enterprise AI Governance, Legal, Procurement & Org Playbooks (Phase 2 · AI Procurement, Legal Contracts & IP Safety)  
> **Mental Model:** Title Insurance Check Ensuring Your New Office Building Has Zero Hidden Land Liens  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

During a $50M acquisition or enterprise deal audit, Legal runs a code scan and discovers an AI coding tool quietly pulled a copyleft GPL library and verbatim third-party snippets into your core product. Clara and Sam demystify AI copyright limits, permissive vs. copyleft licenses, and automated SBOM CI gates.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Letting AI coding tools freely install any `npm` or `pip` package (including viral AGPL/GPL libraries) or ship purely AI-generated brand logos/copy without checking copyright registrability or license compatibility.
- **Production Rule:** Turn on automated license scanning + SBOM generation in CI blocking disallowed copyleft (`GPL`/`AGPL`) packages automatically, enable public-code duplication filters in enterprise coding IDEs, keep meaningful human authorship on core IP assets, and track open-source attribution cleanly.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Add an automated IP and Open-Source License Gate to our repo CI: generate a CycloneDX SBOM on every PR, allowlist permissive licenses (`MIT`, `Apache-2.0`, `BSD-3-Clause`, `ISC`), fail builds on unapproved copyleft (`GPL`, `AGPL`) or unknown licenses, and export a clean `THIRD_PARTY_NOTICES.md` attribution file.
```

### Architecture / InfoSec Review Question

> If an acquirer or Fortune 500 customer runs a Black Duck or FOSSA IP scan on our AI-assisted codebase tomorrow, can we prove zero viral copyleft libraries and zero unattributed copied modules?

### Drop-In `AGENTS.md` Rule

- **S14-06:** Enforce automated CI open-source license allowlists (`MIT`/`Apache-2.0`/`BSD`) blocking viral copyleft packages, enable IDE duplication filters, document human authorship on core IP, and credit open-source work cleanly.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The M&A Code Scan That Nearly Froze A $50M Acquisition

**Clara:** Welcome to Episode Six! Picture a killer exit or Fortune 100 enterprise deal. Two weeks before closing, buyer lawyers run an automated code-origin scan over your AI-built app! Up pops a giant red banner: an AI coding assistant innocently ran `pip install` on a viral AGPL-licensed PDF library that legally requires open-sourcing your entire proprietary backend!

**Sam:** Hold this mental model: A Real-Estate Title Insurance Check Proving Your Building Has Zero Hidden Land Liens! Cleaning up IP liens takes ten minutes in CI on day one, and two hundred thousand dollars of emergency legal refactoring right before an exit!

### Act 2: Permissive vs. Copyleft Open-Source Licenses In 30 Seconds

**Clara:** Every corporate builder only needs to recognize two open-source license families! Family One is Permissive. `MIT`, `Apache-2. 0`, `BSD`, and `ISC`: awesome for commercial apps! Give clean attribution, keep the notice file, and build proprietary software freely! Family Two is Strong Copyleft. `GPL` and especially `AGPL` for SaaS: embedding those inside commercial software can legally force you to publish your surrounding proprietary source code! Never pull copyleft packages without written Legal sign-off!

**Sam:** Watch out for 'Non-Commercial' or 'Source-Available' licenses too. many flashy GitHub AI demos look free while banning commercial internal business use unless you buy a paid license!

### Act 3: Who Owns AI-Generated Code, Logos & Marketing Copy?

**Sam:** Now address the big boardroom question: 'Do we actually own copyright on AI-generated assets?' Under current US Copyright Office guidance, purely machine-generated outputs created from one simple prompt generally CANNOT register standalone copyright! Anyone could legally copy a raw one-prompt AI brand logo!

**Clara:** Easy corporate rule! Use human designers for flagship company logos, trademarks, and patentable core inventions! In software, human architecture choices, testing, and heavy iterative editing build real human authorship! Plus your competitive moat lives in live customer data, trade secrets, and speed, not raw boilerplate!

### Act 4: Automate Title Checks In CI: License Allowlist + SBOM + Duplication Filter

**Clara:** Never police licenses manually by hand! Drop a five-line License Check and SBOM. Software Bill of Materials. generator into GitHub Actions! Every time an AI coding agent tries adding an `npm` or Python dependency, CI checks its license in three seconds: `MIT` or `Apache-2. 0` passes green; `AGPL` or `UNKNOWN` blocks the Pull Request automatically! Also toggle ON your enterprise coding IDE's 'Block Verbatim Public Code' filter!

**Sam:** And when your team builds on great open-source architectures or repos. just like we credit Shubham Saboo's `awesome-llm-apps` across this channel. ship an automated `THIRD_PARTY_NOTICES. md` file honoring creators openly and accurately!

### Act 5: Preventing Trade-Secret Leakage Inside Marketing & Sales AI Assets

**Sam:** Two quick rules for Marketing teams using generative image and video tools! First: NEVER prompt 'in the style of' living artists or include third-party brand trademarks! Second: use enterprise creative tools carrying contractual IP indemnification so Legal signs off on paid ad campaigns in five minutes!

**Clara:** With automated SBOMs, permissive license gates, IDE duplication filters, and human-owned brand marks, your company sails straight through enterprise deals and M&A diligence completely clean!

### Act 6: Takeaway: Allowlist Permissive Licenses, Filter Verbatim Code, Credit Creators

**Clara:** Lock in Episode Six! Keep zero hidden IP liens by gating Pull Requests on permissive open-source allowlists, generating SBOMs automatically, enabling IDE verbatim filters, and anchoring flagship brand assets in human craft! Coming up next in Series Fourteen: Build vs. Buy Economics, AI Centers of Excellence, Change Management, and Executive Steering Committees!

**Sam:** Grab our GitHub Actions License Gate snippet and Open-Source Attribution checklist inside the Episode Six study guide!
