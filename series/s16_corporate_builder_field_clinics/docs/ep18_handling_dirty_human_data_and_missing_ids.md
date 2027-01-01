# S16 Ep 18: Field Clinic 18: Cleaning Dirty CRM & Vendor Duplicates Without Losing History

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 3 · Data, Integration & Legacy ERP Clinics)  
> **Mental Model:** Post Office Forwarding Ledger Linking Three Old Nicknames To One Verified Street Address  
> **Target Runtime:** ~4.1 min

---

## 1. The Workplace Incident

You imported 3,000 customer or supplier records and found 'Acme Inc.', 'ACME Logistics', and 'Acme-EU' splitting spend across five rows! Clara and Sam teach the safe Surrogate-ID + Alias Crosswalk pattern that merges duplicates cleanly with zero lost audit lineage.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Deleting duplicate vendor or customer rows directly in SQL (destroying foreign keys and audit history) OR trying to match messy names purely with fragile exact-string joins.
- **Production Rule:** Create a clean Canonical Master table (`vendors` with UUID primary key) paired with a `vendor_aliases` crosswalk table mapping every raw ERP/CRM name, tax ID, and legacy string to one `canonical_vendor_id`, run deterministic normalization + tax-ID/domain matching first, then route fuzzy AI matches strictly to human review.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design an audit-safe Entity Resolution & Crosswalk schema (`vendors` + `vendor_aliases`) for deduplicating messy supplier names across NetSuite, SAP, and Salesforce: match deterministically on normalized Tax ID / domain first, propose fuzzy matches via review queue, never hard-delete old IDs, and preserve 100% historical invoice lineage.
```

### Architecture / InfoSec Review Question

> When we merge three duplicate supplier records into one canonical vendor, can an auditor still trace every historical invoice back to the original raw ERP name?

### Drop-In `AGENTS.md` Rule

- **S16-18:** Never hard-delete or overwrite messy duplicate records in place; use a Canonical UUID Master table plus an Alias Crosswalk mapping raw source strings to canonical IDs with deterministic tax-ID/domain rules and human approval on fuzzy merges.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Universal Enterprise Data Headache: 5 Spellings For One Exact Supplier!

**Clara:** Welcome to Clinic Eighteen! Open almost ANY company's Salesforce or NetSuite table and stare in horror! Your biggest vendor appears five separate times: `Acme Inc. `, `ACME Logistics LLC`, `Acme - Chicago`, `Acme Corp`, and a typo `Acmee`! Spend reports split five ways! Yet if you simply DELETE four rows, you shatter five years of historical invoice links!

**Sam:** Hold this mental model: A Post Office Forwarding Ledger Mapping Five Old Nicknames Cleanly To ONE Verified Street Address Without Ever Burning Old Envelopes! Data architects call this a Crosswalk Table!

### Act 2: The 2-Table Crosswalk Pattern: Canonical Master + Alias Mapping Table

**Sam:** Two tiny Postgres tables cure duplicate chaos forever! Table One, `vendors`, holds ONE clean canonical UUID row (`Acme Logistics Inc. `). Table Two, `vendor_aliases`, maps EVERY messy raw spelling from NetSuite, SAP, or Salesforce (`source_system`, `raw_id`, `raw_name`) straight to that single `canonical_vendor_id`!

**Clara:** Now CFO dashboards roll up 100 percent of Acme's spend cleanly under one ID, while external auditors keep an unbroken link straight back to every original ERP spelling. Even better, tomorrow night's NetSuite sync automatically maps `Acmee` cleanly without re-breaking!

### Act 3: 3-Tier Matching Ladder: Exact Tax/Domain First, Human Review On Fuzzy Matches!

**Clara:** Watch out for a brutal trap: auto-merging two totally DIFFERENT companies because their names look similar! Climb a strict three-tier matching ladder! Tier One: exact normalized Tax ID, DUNS number, or verified email domain merges automatically! Tier Two: lowercased, punctuation-stripped exact match (`LLC`/`Inc` removed) merges cleanly! Tier Three: fuzzy or LLM similarity candidates ALWAYS land in a fast human 'Approve Merge' queue!

**Sam:** And because we NEVER destroyed raw source rows, if a human accidentally merges two companies, un-merging takes editing ONE alias pointer row, instant clean undo!

### Act 4: Stop New Dirt At The Front Door With Normalized Autocomplete Dropdowns

**Sam:** Cleaning old dirt only sticks if you close the front door! Replace free-text vendor name boxes in your web app with a live search dropdown backed by `vendors` plus `vendor_aliases`! Require a unique Tax ID or domain before creating any brand-new vendor record!

**Clara:** Whenever a nightly import arrives with a blank vendor ID, NEVER drop that invoice silently or crash the batch! Route it to an explicit `UNMAPPED_VENDOR` bucket so totals still tie 100 percent and Ops fixes it in two minutes! Let us look at what happens on Day Two after you ship your vendor crosswalk table. New messy records keep arriving every week from newly signed regional vendors and sales reps typing fast in Salesforce. Build a tiny five-minute Friday Hygiene Queue screen inside your internal app. Whenever the nightly ingestion script spots an unfamiliar vendor string with fuzzy confidence between seventy and ninety-five percent, it parks the candidate cleanly in that queue.

### Act 5: Result: Clean Spend Rollups Today + Zero Lost Lineage Forever

**Clara:** Clean entity resolution opens massive downstream value. Suddenly your BI rollups, renewal alerts, and AI contract search find EVERY contract belonging to Acme across all twelve countries on the first click! An Ops analyst spends three minutes every Friday clicking Approve Merge or Create New Canonical Vendor, logging their Okta user ID and timestamp on every decision. No AI guesses silently behind the scenes, no historical foreign keys ever break, and your corporate spend reporting gets cleaner automatically every single week.

**Sam:** Next up in Clinic Nineteen: your internal app worked blazingly fast on ten test rows, and now takes nine brutal seconds to load on ten thousand rows! Let us diagnose and fix it in twenty minutes!

### Act 6: Clinic 18 Prescribed: Master UUID + Alias Crosswalk + Human Fuzzy Queue!

**Clara:** Clinic Eighteen prescription locked! Build a Post Office forwarding crosswalk, match exact tax IDs first, review fuzzy merges human-in-the-loop, and never drop unmapped rows silently! See you in Clinic Nineteen!

**Sam:** Grab our `vendor_aliases` Crosswalk SQL migration inside the Clinic Eighteen study guide! See you in Clinic Nineteen!
