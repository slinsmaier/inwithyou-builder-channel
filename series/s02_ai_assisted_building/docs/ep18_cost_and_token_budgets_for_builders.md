# S02 Ep 18: Controlling Token Burn & Model Tier Selection

> **Series:** AI-Assisted Building & Context Engineering (Phase 4 · From Prototype to Corporate Production)  
> **Mental Model:** Master Carpenter vs. Apprentice Rates  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Strategy team burns through their entire monthly corporate AI coding quota in four days because every builder left their tool pinned to the most expensive deep-reasoning model inside 80-turn marathon chats packed with giant CSV files.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders run top-tier reasoning models on trivial copy tweaks inside massive un-reset threads and attach entire megabyte CSV logs, multiplying token costs five to ten times with zero quality gain.
- **Production Rule:** Match model tier to task complexity (frontier reasoning for specs, schemas, and hard bugs; fast mid-tier models for scoped slice edits and docs), reset threads per slice, and set hard monthly spend alerts.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Estimate the token and runtime cost impact of our app's AI calls at 1,000 users per month, propose a fast-vs-frontier model routing tier, and add hard per-user daily rate and token caps.
```

### Architecture / InfoSec Review Question

> What hard token limits, model-tier routing rules, and billing alerts prevent a runaway agent loop from generating an unexpected cloud invoice?

### Drop-In `AGENTS.md` Rule

- **S02-18:** Route complex planning and security reviews to frontier models, route routine boilerplate and formatting to fast models, keep threads short, and enforce per-user token/rate caps in every AI-powered app.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Four-Day Quota Wipeout

**Sam:** Last month a ten-person Strategy team got corporate licenses for AI coding agents with a generous monthly token budget. By Thursday of week one, their entire thirty-day quota hit zero.

**Sam:** They were not training custom AI models. They were changing button colors and tweaking CSV headers. How do small everyday edits quietly rack up massive token bills?

**Clara:** Two hidden multipliers explain ninety percent of runaway bills. First, every single turn re-reads the entire conversation from message one, so turn sixty costs thirty times more than turn two. Second, paying top-tier reasoning rates for trivial formatting.

### Act 2: Master Carpenter vs. Apprentice Rates

**Clara:** Picture billing rates on our construction site. You hire the structural architect at four hundred dollars an hour to design load-bearing steel beams and review safety permits. You do not pay that same architect four hundred dollars an hour to sweep sawdust.

**Sam:** So use frontier reasoning models for the hard thinking, like critiquing SPEC.md, designing Postgres tables, untangling tricky bugs, and running hostile security red-teams.

**Clara:** And switch to a fast, lean model for well-scoped slice edits, writing study docs, tweaking CSS spacing, or generating synthetic seed scripts. You get five times the mileage for the exact same output quality.

### Act 3: The Three Hidden Token Leaks

**Sam:** Beyond model choice, what are the three everyday habits that silently bleed tokens?

**Clara:** Leak one: marathon chats where every minor tweak resends forty pages of dead history. Leak two: pasting massive log dumps or megabyte CSV files instead of the relevant twenty lines. Leak three: vague prompts that force five rounds of rework.

**Sam:** Which means our crisp SPEC.md plus fresh-thread reset habit does double duty: better code quality AND a seventy percent smaller token footprint.

### Act 4: Controlling Runtime AI Costs Inside Apps You Build

**Clara:** Now flip the lens to internal apps you build that call an LLM API under the hood. Without hard guardrails, one stuck retry loop over a holiday weekend can quietly rack up a fourteen-thousand-dollar cloud bill.

**Sam:** What three FinOps locks keep every internal AI app safe from surprise bills?

**Clara:** Lock one: a hard max-steps and max-tokens ceiling on every single AI request. Lock two: per-user daily request limits tied to SSO identity. Lock three: automated billing alerts at fifty percent and eighty percent of monthly budget.

**Sam:** Some apps send the same long policy manual on every call. Ask your agent to wire prompt caching so you stop paying full price to re-read static text.

**Clara:** Prompt caching alone cuts repetitive enterprise RAG bills by fifty to eighty percent while cutting response latency in half.

### Act 5: The Simple Unit-Economics Check

**Sam:** Finance directors love builders who do thirty seconds of napkin math before launch. Two cents per contract review, twenty daily runs, and fifty reps equals six hundred dollars monthly. Cap it cleanly at one thousand.

**Clara:** Walking into FinOps with clear unit math and hard daily caps turns a scary open-ended AI budget into an instant greenlight.

**Clara:** Log token counts per route inside your weekly ops dashboard so you spot expensive prompts before the monthly cloud invoice lands.

### Act 6: Your FinOps Budget-Check Prompt

**Clara:** Run this prompt before launching any AI-powered workflow. Estimate our monthly LLM token cost at one thousand corporate users. Recommend which steps can run on a fast lower-cost model, and enforce hard per-user daily token and step caps.

**Sam:** Lean builds, zero surprise invoices. Next in Episode Nineteen, we cover the art of handing a successful AI-built app over to core engineering cleanly without burning bridges.
