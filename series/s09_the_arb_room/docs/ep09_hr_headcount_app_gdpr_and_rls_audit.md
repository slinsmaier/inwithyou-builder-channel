# S09 Ep 09: Defending a Global Headcount & Comp App at HR Privacy & RLS Review

> **Series:** The ARB Room: Mock InfoSec & Architecture Reviews (Season 1 · Boardroom Stress-Tests)  
> **Mental Model:** The Diplomatic Pouch Inspection Across Borders  
> **Target Runtime:** ~6.8 min

---

## 1. The Workplace Incident

Sam walks into HR Privacy & Architecture Review pitching CompPlan, an AI-built global headcount and salary planning app covering US, UK, and German teams. Playing Chief Privacy Officer and Staff Data Architect, Clara uncovers six Pass-1 violations (manual WHERE filters instead of Postgres FORCE RLS, caching salaries in shared Redis, raw salary JSON in logs, ON DELETE CASCADE wiping pay-equity history, missing EU/German Works Council scoping, and consumer LLM calls on real employee names), issues a Hold, and approves Pass Two.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders guard salary rows with manual route-level WHERE filters, cache compensation objects in shared Redis, log full request payloads, cascade-delete terminated employees, ignore EU/German Works Council rules, and send employee names to consumer LLMs.
- **Production Rule:** Harden Tier 3 HR apps across six privacy controls: Postgres ENABLE + FORCE RLS via a NOBYPASSRLS role scoped to SSO org trees, zero Redis salary caching + Cache-Control: private, no-store, strict PII-scrubbed logging, ON DELETE RESTRICT + archived_at for 7-year pay-equity audits, explicit regional/Works Council scoping + GDPR deletion workflows, and zero consumer LLM exposure.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Stress-test our global Headcount & Comp app like a Chief Privacy Officer across six traps: (1) manual WHERE manager_id vs Postgres FORCE RLS with NOBYPASSRLS, (2) salary caching in Redis or CDN vs no-store direct reads, (3) raw request body logging leaking salaries, (4) ON DELETE CASCADE erasing pay-equity history, (5) missing EU/German Works Council feature scoping & residency, and (6) consumer LLM calls seeing real employee PII.
```

### Architecture / InfoSec Review Question

> If a newly hired engineer forgets a manager_id check on one export endpoint, what database wall stops a peer director from downloading global executive pay, and how do you respect both German GDPR erasure and US 7-year pay-equity retention?

### Drop-In `AGENTS.md` Rule

- **S09-09:** Never ship a Tier 3 global HR/compensation app without Postgres FORCE RLS via a NOBYPASSRLS role, zero salary caching or raw payload logging, ON DELETE RESTRICT archival, explicit EU/Works Council scoping, and zero unapproved LLM exposure of employee PII.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Pass One Opens: The Global Salary & Headcount App Pitch

**Clara:** Welcome back to The ARB Room, Episode Nine! Few apps draw sharper scrutiny from Legal and Security than global employee compensation tools. Sam is pitching CompPlan for our US, UK, and Berlin offices. I am sitting across the table wearing two hats: Chief Privacy Officer and Staff Data Architect.

**Sam:** Thanks Clara! Everyone hates emailing forty salary spreadsheets every fall! CompPlan puts annual merit raises, equity bands, and open headcount slots inside one fast Next. js and Postgres web app with Okta login. Managers review their team, an AI helper drafts crisp promotion memos, and HR approves everything cleanly!

**Clara:** Killing emailed spreadsheets is a huge win, Sam! Yet picture our mental model: A Diplomatic Pouch Inspection Crossing International Borders. One unlocked clasp leaks executive pay internally, and one overlooked European rule triggers regulatory fines. Let us inspect six exact cracks in Pass One!

### Act 2: Trap 1: Manual WHERE Filters & Superuser DB Connection

**Clara:** Blocker One! Your app connects to Postgres as the default postgres superuser and relies on forty separate API routes manually typing WHERE manager_id equals current_user! If one junior engineer adds a new CSV export route next month and forgets that WHERE clause, ANY manager can download the CEO's salary!

**Sam:** Oof! Even if we turned on Row Level Security, a superuser connection bypasses RLS silently! We need a dedicated application database role marked NOBYPASSRLS. ENABLE and FORCE ROW LEVEL SECURITY on every compensation table bound strictly to the caller's verified Okta org tree!

**Clara:** Exactly! Now even a buggy route physically receives ZERO unauthorized rows straight from the Postgres engine!

**Sam:** And when a director transfers from Sales to Partnerships on Monday morning, our nightly Okta. Workday org-tree sync updates org_nodes immediately so they lose visibility into their former team automatically!

### Act 3: Traps 2 & 3: Shared Redis Salary Caching & Raw JSON Payload Logs

**Clara:** Blockers Two and Three! First, you cached department salary summaries inside shared Redis under global keys like dept:eng:comp with no tenant scope! Second, your error middleware calls console. log on full HTTP request bodies whenever validation fails, streaming raw salaries straight into Datadog where thirty engineers have read access!

**Sam:** Thirty engineers seeing raw HR salaries inside Datadog logs would be an instant incident! Fix Two: zero Redis caching for any compensation rows and strict Cache-Control: private, no-store headers on every endpoint! Fix Three: replace raw logging with an allowlisted JSON logger recording ONLY trace_id, actor_id, and error_code, never salaries or names!

### Act 4: Trap 4: ON DELETE CASCADE vs. 7-Year Pay-Equity Retention

**Clara:** Blocker Four! Your schema uses ON DELETE CASCADE on the employees table! First, deleting a departing employee silently erases five years of department budget totals and statutory pay-equity audit evidence! Second, what happens when a former German employee submits a valid GDPR Right-to-Erasure request?

**Sam:** That solves BOTH laws cleanly! Switch every compensation foreign key to ON DELETE RESTRICT with archived_at soft deletes so totals never disappear! And separate personal identifiers (name, email) into one identity table so a lawful GDPR erasure request scrubs direct PII into an anonymous pseudonym token. While keeping statutory payroll totals and anonymized pay-equity bands intact!

**Clara:** Keep rolling Postgres backup retention tight at thirty-five days and log every completed GDPR pseudonymization ID in a tiny suppression table. Restoring an old backup never resurrects erased employee names!

### Act 5: Traps 5 & 6: German Works Council Rules & Consumer AI Memo Helper

**Clara:** Blockers Five and Six! First, in Germany, any software tracking employee performance ratings or merit scoring requires formal Works Council, or Betriebsrat, consultation BEFORE turning it on for Berlin staff! Second, your AI promotion-memo helper sends real employee names, performance notes, and proposed raises straight to a standard US consumer LLM API!

**Sam:** Huge catch! Fix Five: add explicit legal_entity feature flags so US and UK launch V1 immediately. While Germany stays strictly disabled until Works Council sign-off, backed by EU-region data residency when enabled! Fix Six: rip the consumer LLM out of V1 completely! If HR wants template promotion wording later, use deterministic approved templates or an Enterprise ZDR endpoint receiving ZERO employee names or raw pay figures!

**Clara:** Add a crisp fifteen-minute idle session timeout and require fresh Okta MFA step-up before exporting any compensation summary! If a VP leaves a laptop open at an airport gate, the safe locks itself cleanly.

### Act 6: Pass One Verdict: Conditional Hold Across All Six Privacy Walls

**Clara:** Pass One verdict: CONDITIONAL HOLD! Closing these six gaps protects both employee trust and the company's legal standing across every country. Come back for Pass Two with automated FORCE RLS tests, scrubbed log proofs, pseudonymized GDPR deletion, regional flags, and zero consumer AI calls!

**Sam:** So grateful we ran this review BEFORE loading a single real employee record! Give us five days to wire every fix and automated proof.

### Act 7: Pass Two Return: Six Privacy Proofs Green In CI

**Sam:** Welcome to Pass Two, Clara! Every single control is verified in CI! First, our app runs strictly on a NOBYPASSRLS role with Postgres FORCE RLS. Automated tests confirm Director A receives zero rows when querying Director B's IDs even on a raw test route! Second, Redis salary caching is deleted, Cache-Control: private, no-store is enforced, and our logger test proves zero dollar figures or names ever touch logs!

**Sam:** Third, ON DELETE RESTRICT protects all budget tables while our tested GDPR erasure endpoint cleanly pseudonymizes personal identifiers! Fourth, legal_entity feature flags gate Berlin until Works Council sign-off, and the consumer LLM helper is completely removed in favor of clean deterministic memo templates!

**Clara:** Textbook Tier 3 HR architecture, Sam! Pass Two verdict: APPROVED FOR US AND UK LAUNCH, with a clean pre-wired flag ready for Germany once Works Council signs off!

### Act 8: Pass Two Approved: Diplomatic-Grade HR Privacy

**Sam:** FORCE RLS with NOBYPASSRLS, zero salary caching or raw payload logs, RESTRICT plus GDPR pseudonymization, regional legal flags, and zero consumer LLM exposure! Diplomatic pouch sealed tight.

**Clara:** Grab our Episode Nine HR Privacy study guide! Next in Episode Ten: stepping into the VP of Engineering's office to graduate a hit AI-built pilot into a company-wide production service!
