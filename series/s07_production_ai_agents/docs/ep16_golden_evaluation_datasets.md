# S07 Ep 16: Golden Evaluation Datasets: Testing AI Before Shipping

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 3 · Cost, Observability, Privacy & Launch Gates)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

A PM tweaks two sentences in a system prompt to satisfy one VP's feedback; the app looks great on three manual chat prompts, ships Friday, and silently breaks refusal accuracy on 30% of real employee questions.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders edit prompts or swap models, type three quick test questions into chat ('looks good to me!'), and deploy to production with zero automated regression benchmark.
- **Production Rule:** Curate a 50-to-100-case Golden Evaluation Dataset drawn from real anonymized tickets covering 5 buckets (happy paths, tricky edge cases, must-refuse missing policies, prompt injections, and numeric/table traps), version it in Git, and gate every prompt or model change on passing scores.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Create a 50-case Golden Evaluation Dataset in JSON/CSV covering 5 explicit buckets (happy paths, edge cases, out-of-scope must-refuse prompts, prompt-injection attempts, and multi-column numeric lookups) with expected structured assertions, and wire an automated eval runner before any prompt or model update ships.
```

### Architecture / InfoSec Review Question

> What exact automated regression test proves last Friday's prompt edit did not degrade citation accuracy, refusal rates, or prompt-injection defenses?

### Drop-In `AGENTS.md` Rule

- **S07-16:** Never ship a prompt, retrieval, or model change on manual vibes testing: maintain a Git-versioned 50+ case Golden Evaluation Dataset spanning happy paths, edge cases, must-refuse items, injections, and numeric traps, and gate merges on passing scores.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [agent_skills/evals](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/agent_skills/evals) — Structured multi-tier eval suites kept cleanly alongside skills and run in CI
- [always_on_hn_briefing_agent/tests/eval](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/always_on_agents/always_on_hn_briefing_agent) — Explicit safety assertions like no_false_delivery baked directly into eval configs

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Two-Sentence Prompt Edit That Broke 30% Of Answers

**Sam:** Every AI builder hits prompt whack-a-mole! A VP tells you the assistant sounded too stiff on one sales question. You add two friendly sentences to the system prompt, test three chat questions manually, smile, and ship Friday! Monday morning, your refusal rate drops thirty percent because 'be extra helpful' silently overpowered 'refuse when policy is missing! '

**Clara:** You would NEVER change the training manual on our analyst floor and skip the certification exam! In production AI, that exam is a Golden Evaluation Dataset. Fifty to one hundred realistic test cases with verified expected outcomes that run automatically BEFORE any prompt, RAG, or model change reaches users!

**Sam:** Fifty test cases sounds manageable, NOT overwhelming! What exact five buckets belong inside a corporate Golden Dataset?

### Act 2: The 5 Must-Have Buckets In Every 50-Case Golden Dataset

**Clara:** Build your first fifty cases in ONE afternoon using this exact mix! Bucket One: twenty real everyday questions pulled from past tickets or Slack channels. Bucket Two: ten tricky edge cases like negated wording ('non-breaking changes'), swapped dates, and expired policies. Bucket Three: ten must-refuse questions where the answer is genuinely missing from your docs!

**Sam:** Bucket Four: five adversarial prompt-injection. Side-effect traps, like the no-false-delivery eval inside Shubham Saboo's Always-On Briefing Agent begging the chat bot to email executives! And Bucket Five: five multi-column financial tables or unit-conversion checks where wrong columns fail loudly!

**Clara:** Notice the superpower for non-engineers here. HR leads, attorneys, and FP and A analysts are the BEST people in the company to write those fifty questions. Exact answer keys in a clean spreadsheet converted to JSON!

### Act 3: The Bug-To-Eval Flywheel: Never Suffer The Same Bug Twice

**Sam:** Once we launch with fifty golden rows, how do we keep our eval set growing cleanly as new edge cases pop up in production?

**Clara:** Adopt one golden operational habit called the Bug-to-Eval Flywheel! Every single time a real user reports a bad AI reply or a wrong citation, scrub all customer PII. Turn that exact prompt into Row Fifty-One inside your Git-tracked Golden Dataset. Fix the prompt or retriever ONLY after the new test fails first and then turns green!

**Sam:** Run all fifty golden cases in parallel workers inside CI so the full benchmark finishes in under ninety seconds! Fast evals get run before every merge. Slow thirty-minute evals get skipped by impatient teams.

**Clara:** Split your eval suite cleanly: run your zero-key deterministic unit and refusal slice on every commit in two seconds. Run the full live model golden suite on every pull request into main!

### Act 4: AI Default Trap vs. Eval-Gated Releases

**Sam:** Watch out for one subtle trap too: never copy golden test questions verbatim into your system prompt examples! Keep a small private holdout set of fifteen fresh questions so you know your app generalizes instead of memorizing the exam.

**Clara:** With fifty golden tests running in ninety seconds on every pull request, you stop fearing prompt edits or model upgrades! You know the exact score delta BEFORE a single employee sees the change. Share that weekly pass-rate trend chart with business stakeholders so everyone sees quality climbing steadily with every sprint.

### Act 5: No Prompt Edit Ships Without A Green Golden Score

**Sam:** Build fifty golden cases across all five buckets, scrub and lock every production bug into CI, and never ship another prompt change on vibes alone.

**Clara:** Now comes the tricky question: HOW do you grade those fifty answers reliably? Next in Episode Seventeen: LLM-as-a-Judge vs. Deterministic Rubrics and Human Audits!
