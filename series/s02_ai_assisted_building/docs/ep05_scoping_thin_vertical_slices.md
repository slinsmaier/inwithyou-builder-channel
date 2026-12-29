# S02 Ep 05: Thin Vertical Slices vs. Big-Bang Scaffolding

> **Series:** AI-Assisted Building & Context Engineering (Phase 1 · Blueprint Before Concrete)  
> **Mental Model:** Framing One Complete Room First  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

An HR Operations manager asks an AI agent to build an entire performance review portal with dashboards, notifications, calibration workflows, and PDF exports in one prompt. Forty files appear in two minutes, half the buttons connect to mock arrays, and untangling the mess takes nine painful days.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Asking an AI agent for a full multi-screen app in one prompt produces dozens of half-wired files filled with fake mock data, broken links, and entangled bugs nobody can isolate.
- **Production Rule:** Break every app into thin vertical slices: one narrow user action wired end-to-end from UI button to API route to real database row and verified by a test before starting slice two.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Split SPEC.md into five to seven thin vertical slices. Slice one must wire exactly one real user action from UI to backend API to real database table with one passing automated test and zero mock data.
```

### Architecture / InfoSec Review Question

> Can you demonstrate one end-to-end vertical flow hitting real storage and real authorization checks without mock fallbacks?

### Drop-In `AGENTS.md` Rule

- **S02-05:** Build and verify one thin vertical slice end-to-end (UI, API, database, and test) per commit; never scaffold unrequested screens or mock placeholder data.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Forty-File Big-Bang Mess

**Sam:** An HR Operations manager pasted her entire quarterly performance review vision into one giant prompt: dashboards, peer reviews, calibration screens, Slack alerts, and PDF exports. In two minutes, the AI generated forty files.

**Sam:** It looked like a funded startup at first glance. Then she clicked Save and saw only two screens hit a real database. Twelve screens displayed fake names, and fixing one broke three others.

**Clara:** We call that the Big-Bang Scaffolding Trap. When you ask a General Contractor to frame twelve rooms, wire electricity, and paint walls all in one afternoon, every shortcut hides behind fresh drywall.

### Act 2: Framing One Complete Room First

**Clara:** Instead of building the whole building at once, build one single working room from floor to ceiling. Foundation, plumbing, wiring, door lock, and working light switch before you touch room two.

**Sam:** So in software, what does one thin vertical slice look like for that HR performance review tool?

**Clara:** Slice one is dead simple. An authenticated employee opens one form and submits one review note. The backend verifies their session, saves one real row into Postgres, and reloads that row. Zero mock arrays and zero dashboard charts yet.

**Sam:** That touches maybe five files total. If anything breaks, you know inside thirty seconds exactly which pipe leaked.

### Act 3: Why Thin Slices Beat Horizontal Layers

**Sam:** Wait. A lot of product managers love building all ten pretty UI screens with fake data first, then telling the AI to wire up the backend later. Why does that backfire?

**Clara:** Because fake UI screens invent fake data shapes. When you later wire real SSO permissions and real database tables, half your screens expect fields that do not exist or violate tenant isolation. You end up ripping out walls you just painted.

**Clara:** Slice one proves your hardest plumbing on hour one. Login works, API validation works, database writes survive a restart, and tests pass. Every slice after that snaps cleanly onto proven steel.

### Act 4: Mapping a Five-Slice Build Plan

**Sam:** Walk me through a full slice sequence for a real internal app so I can copy the rhythm.

**Clara:** Slice one: submit one record into a real database table and read it back. Slice two: manager approval route with server-side cap checks. Slice three: strict role boundaries with automated 403 tests. Slice four: search filters and CSV export.

**Sam:** Notice you can demo a real, shippable slice to stakeholders after every single afternoon instead of praying forty files magically work on Friday.

### Act 5: The No-Mock-Fallback Rule

**Clara:** Watch out for one sneaky contractor habit. When a database call fails during a slice, coding agents often add a silent fallback serving hardcoded fake rows so the page still renders.

**Sam:** Ah yes, the magical appearance of Jane Doe and Acme Corp right in the middle of your production demo.

**Clara:** Ban silent mock fallbacks in AGENTS.md. If the real database is unreachable, the app must fail loud with a clear 500 error so you fix the pipe immediately.

### Act 6: The Slice-Planner Prompt

**Clara:** Right after you lock SPEC.md, send this exact prompt. Split SPEC.md into five thin vertical slices. Slice one must wire one real action from UI to API to real database with one passing test and zero mock data. Build Slice One only.

**Sam:** One real room wired end-to-end before touching room two. That wraps Phase One: Blueprint Before Concrete. Next in Episode Six, we kick off Phase Two by mastering Plan Mode so the AI interviews you before editing a single file.
