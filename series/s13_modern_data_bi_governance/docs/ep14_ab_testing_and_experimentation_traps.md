# S13 Ep 14: A/B Testing & Experimentation Traps (Peeking, SRM & Vanity Wins)

> **Series:** Modern Data Platforms, dbt, Warehouses & BI Governance (Phase 5 · Streaming, Experiments, AI Data & FinOps)  
> **Mental Model:** Clinical Coin-Toss Trial With Sealed Envelopes Until The Final Whistle Blows  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

A product team celebrates a '+14% conversion win' on day two of an A/B test, rolls it out to 100% of customers, and watches real monthly revenue stay completely flat. Clara and Sam explain peeking bias, Sample Ratio Mismatch, novelty effects, and guardrail metrics in plain English.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Stopping an experiment the first morning p-value dips below 0.05, ignoring broken 54/46 traffic splits, and celebrating higher click-through while quietly tanking retention or latency.
- **Production Rule:** Pre-register ONE primary metric, fixed sample size, and full weekly business cycles before launch; check automated Sample Ratio Mismatch (SRM) on every test; and attach mandatory guardrail metrics (latency, crash rate, churn/refunds) that veto fake wins.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Review our A/B experiment design before launch: verify minimum sample size for our baseline conversion rate, lock 1 primary metric plus 3 guardrail metrics (p95 latency, errors, refunds), require at least 2 full weekly cycles to absorb weekday effects, and add an automated Sample Ratio Mismatch chi-square check.
```

### Architecture / InfoSec Review Question

> Before we ship an AI feature that boosted click rate by 12 percent in a 3-day test, did we check Sample Ratio Mismatch, full weekly cycles, and support-ticket / refund guardrails?

### Drop-In `AGENTS.md` Rule

- **S13-14:** Never call an experiment winner early on noisy daily spikes; pre-register sample size, primary KPI, and guardrail vetoes, run full weekly cycles, and invalidate any test failing Sample Ratio Mismatch.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The '+14% Conversion Win' That Never Showed Up In Monthly Revenue

**Clara:** Welcome to Episode Fourteen! Every leadership team has seen this mystery. Product ships twenty 'winning' A/B tests all year claiming five to fifteen percent lifts each. yet total annual revenue barely moved one percent! Where did all those 'statistically significant' wins disappear? Straight into four classic experimentation traps!

**Sam:** Hold this mental model: A Clinical Trial With Sealed Results Envelopes Until The Final Whistle Blows! Calling a basketball game winners-only at minute four just because your team hit two lucky three-pointers guarantees false victories!

### Act 2: Trap 1 & 2: The Peeking Fallacy & Missing Weekly Business Cycles

**Clara:** Trap One is Peeking! Suppose you check your A/B chart every morning and stop the second it hits ninety-five percent confidence. Your REAL false-positive error rate jumps from five percent to over thirty percent! Always pre-register your target sample size BEFORE launch and wait until the timer hits zero!

**Sam:** Trap Two is stopping mid-week! Enterprise B2B buyers act totally differently on Tuesday morning than Saturday afternoon! Plus brand-new buttons trigger a three-day novelty spike where curious users click just to see what changed! Run every serious experiment for at least two full seven-day cycles!

### Act 3: Trap 3: Sample Ratio Mismatch (The Silent Bug That Ruins 10% Of Tests)

**Sam:** Trap Three is the single sharpest BS detector in experimentation: Sample Ratio Mismatch, or SRM! Suppose you configured a clean fifty-fifty split, yet Control got fifty thousand users while Variant B got forty-six thousand two hundred! Do NOT trust ANY metric on that page! Something broke!

**Clara:** Usually Variant B is crashing on older Safari browsers or loading slowly so impatient users bounce before the tracking pixel fires! The surviving Variant B users look artificially enthusiastic, creating a fake 'winner' from a broken feature! Always run an automated SRM check first and throw out any failing test immediately!

### Act 4: Trap 4: Celebrating Clicks While Wrecking Guardrail Metrics

**Clara:** Trap Four is optimizing a flashy click metric while quietly hurting the company! An aggressive pop-up might lift free trial sign-ups twelve percent while tripling angry support tickets and forty-eight-hour cancellations! Lock ONE primary decision metric and three mandatory Guardrail Metrics. latency, error rate, and refunds! Any red guardrail vetoes the launch automatically!

**Sam:** When testing a new AI prompt or model upgrade, add Token Cost Per Session and Refusal Accuracy to your guardrails! A tiny UX lift should never double your monthly LLM bill! Always assign users to Control or Variant using a deterministic hash of user ID plus experiment ID so refreshing the page never flips someone mid-test!

### Act 5: When NOT To A/B Test (Low-Traffic Corporate Apps)

**Sam:** Wait. be brutally honest about traffic volume! If your internal Finance tool has three hundred weekly employees, an A/B test needs two years to hit statistical significance! Never fake statistics on tiny internal audiences!

**Clara:** For small enterprise apps, skip statistical A/B splits completely! Ship behind a feature flag, watch ten real employees complete the workflow live, measure task completion time before and after, and ship cleanly! Keep a shared experiment archive recording BOTH winning and losing tests so new PMs stop re-running failed ideas six months later! Institutional memory multiplies product learning speed!

### Act 6: Takeaway: Pre-Register, Check SRM, Honor Guardrails

**Clara:** Lock in Episode Fourteen! Pre-register sample size and one primary metric, run full weekly cycles, throw out any test failing Sample Ratio Mismatch, and let guardrail metrics veto fake wins! Next up in Episode Fifteen: AI-Ready Data Platforms. keeping vector indexes and document permissions synced cleanly with your warehouse!

**Sam:** Grab our 1-Page Experiment Pre-Registration Template and SRM checker inside the Episode Fourteen study guide!
