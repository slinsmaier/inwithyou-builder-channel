# S02 Ep 11: Writing Acceptance Tests in Plain English

> **Series:** AI-Assisted Building & Context Engineering (Phase 3 · Verification Without a CS Degree)  
> **Mental Model:** The Building Inspector's Punch List  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Finance Ops team ships a quarterly bonus calculator after manually clicking through two happy examples. On Friday afternoon, a negative adjustment and a zero-commission contractor crash the export and delay payroll for ninety employees.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders rely on clicking one happy path in the browser while coding agents either skip tests completely or write shallow unit tests that mock away real database and auth rules.
- **Production Rule:** Write five to eight plain-English Given-When-Then acceptance scenarios covering happy paths, boundary limits, and forbidden actions, and force the agent to keep them green before every commit.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Convert these five plain-English Given-When-Then business rules into automated end-to-end integration tests hitting our real API routes and test database. Run them now and show raw pass/fail output.
```

### Architecture / InfoSec Review Question

> Which automated tests prove your spending caps, role denials, and edge-case calculations still hold after every code change?

### Drop-In `AGENTS.md` Rule

- **S02-11:** Write and run automated Given-When-Then acceptance tests covering both allowed actions and 403/400 rejection cases before declaring any slice complete.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Manual Click-Test That Missed Payroll

**Sam:** Welcome to Phase Three: Verification Without a CS Degree. Last quarter a Finance Ops lead built a bonus calculator with an AI agent, tested two normal employees by hand, saw green numbers, and shipped it.

**Sam:** On Friday afternoon, two edge cases hit production: a contractor with zero commission and a sales rep with a negative clawback. The export crashed hard and delayed payroll for ninety people.

**Clara:** Manual clicking only proves that the one scenario you remembered today works right now. It tells you nothing about edge cases, and nothing about whether tomorrow's prompt quietly broke yesterday's math.

### Act 2: The Building Inspector's Punch List

**Clara:** Think of a city building inspector walking into our finished room with a clipboard. The inspector never asks the contractor, hey, does the wiring look good? They plug a tester into every outlet and flip every breaker.

**Sam:** Hold on. Non-technical builders do not know pytest or Jest syntax. How do we build an automated inspector punch list without coding?

**Clara:** You write every check in plain English using three simple words: Given, When, Then. Given a starting state, when a user takes one action, then this exact outcome must happen. Your coding agent translates those English lines into real runnable test code in ten seconds.

### Act 3: The Three Buckets Every Punch List Needs

**Sam:** I do not want to write a hundred tests for a small internal tool. What is the leanest punch list that catches ninety percent of real corporate bugs?

**Clara:** Aim for just six to eight scenarios split across three buckets. Bucket one: two happy paths proving the core business calculation and save work cleanly. Bucket two: three ugly boundary cases like zero, negative numbers, missing fields, or huge decimals.

**Clara:** Bucket three is the one InfoSec cheers for: two or three forbidden abuse checks. Given a junior analyst, when they send an approval request directly to the API, then the server must return HTTP 403 and leave the database row untouched.

**Sam:** Had that Finance lead written two Bucket Two lines for zero commission and negative clawback, the AI would have caught and fixed both bugs before anyone even opened staging.

### Act 4: Real Integration Tests vs. Fake Mock Tests

**Clara:** Watch out for one sneaky shortcut coding agents take when you ask for tests. They mock out the database and auth layer so the test passes in memory without ever touching real SQL constraints or real permission middleware.

**Sam:** So twenty green checkmarks print in the terminal while the real login gate is completely broken.

**Clara:** Require integration tests that call your real HTTP routes against a real test database. And make sure the agent shows you the raw terminal output with exact pass counts, never just a chat message claiming tests look good.

### Act 5: Run the Full Punch List After Every Edit

**Sam:** Wait. This also kills silent prompt drift from Episode One. Three weeks later, if an agent accidentally deletes my manager cap check while adding a chart, the punch list turns bright red in three seconds.

**Clara:** That is why senior teams invest in tests early. A solid six-scenario punch list makes you fearless when adding features because you know immediately if an edit broke yesterday's rules.

### Act 6: Your Given-When-Then Prompt

**Clara:** Save your scenarios in a plain file called TESTS.md and send this prompt after every slice. Convert every Given-When-Then scenario into real API integration tests against our test database, include 403 rejection checks, run them now, and paste the raw output.

**Sam:** Six lines of English, permanent protection against silent regressions. Next in Episode Twelve, we build realistic seed data and nasty edge cases that expose AI demo lies in seconds.
