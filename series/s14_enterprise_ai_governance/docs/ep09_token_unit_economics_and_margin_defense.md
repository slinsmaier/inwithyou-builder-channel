# S14 Ep 09: Token Unit Economics, Caching & Defending SaaS Gross Margins

> **Series:** Enterprise AI Governance, Legal, Procurement & Org Playbooks (Phase 3 · AI Economics, TCO & Vendor Strategy)  
> **Mental Model:** Restaurant Menu Pricing Controlling Ingredient Cost Per Plate So Busy Nights Make Profit  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

A SaaS company launches an 'unlimited AI assistant' inside its $29/month plan, power users run 400 agent loops a week, and gross margin plunges from 82% to 41% overnight. Clara and Sam break down cost-per-task telemetry, prompt caching, model routing, and usage packaging.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Offering 'unlimited' frontier-model AI features inside flat-rate $29 subscriptions with zero cost-per-task tracking, no prompt caching, and no model tiering. turning your best power users into negative-margin accounts.
- **Production Rule:** Instrument exact `cost_per_completed_task` per tenant/feature, apply the 4 Margin Levers (Prompt Caching for 70-90% input discounts, Model Tiering routing 80% of traffic to Flash models, bounded context/tool loops, and clear usage credits or fair-use tiers on heavy agent workflows).

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Build a Token Unit Economics dashboard and margin defense plan for our AI feature: log exact input/cached/output tokens and USD cents per `tenant_id` and `workflow_type`, model p50 and p99 user monthly cost against subscription ARPU, enable prompt caching on shared system/doc prefixes, and design fair-use caps protecting 75%+ gross margin.
```

### Architecture / InfoSec Review Question

> What does our top 1 percent heaviest power user cost us in raw LLM tokens per month compared to what they pay us. and what automated circuit breaker stops one runaway workflow from wiping out account margin?

### Drop-In `AGENTS.md` Rule

- **S14-09:** Instrument exact USD cost per task and per tenant before shipping AI features, apply prompt caching plus Flash-first model routing, and never promise unbounded heavy agent loops inside flat low-tier pricing.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The '$29 Unlimited AI' Launch That Cut Gross Margin In Half

**Clara:** Welcome to Episode Nine! Classic software enjoyed eighty-five percent gross margins because serving one extra user cost fractions of a cent! AI flips that math completely! Every single agent prompt, tool retry, and huge context window burns real variable dollars! Ship 'unlimited AI' inside a twenty-nine-dollar subscription, and your top five percent of power users quietly cost you ninety dollars a month each!

**Sam:** Hold this mental model: Restaurant Food-Cost Accounting Controlling Ingredient Spend Per Plate! Nobody runs an all-you-can-eat lobster buffet for nineteen dollars and expects busy Friday nights to turn a profit!

### Act 2: Measure One North-Star Metric: Cost Per Completed Task (p50 & p99)

**Clara:** Never look ONLY at average cost per prompt! Log exact USD cents per completed business task. tagging `tenant_id`, `feature_name`, input tokens, cached tokens, and output tokens! Watch p99 tail cost closely! Your median user might cost eight cents per contract review while one customer uploading a four-hundred-page scan burns fourteen dollars!

**Sam:** Remember one quick pricing quirk across almost every LLM vendor: OUTPUT tokens cost three to five times more than INPUT tokens! Concise structured JSON outputs beat verbose ten-paragraph essays on BOTH speed and margin!

### Act 3: The 4 Engineering Levers That Slash Token Costs 80% Overnight

**Sam:** Before raising prices, pull four engineering margin levers! Lever One is Prompt Caching! Keep stable system rules, tool schemas, and policy docs at the TOP of every prompt. Providers discount repeated input tokens seventy-five to ninety percent! Lever Two is Model Tiering: route eighty percent of classification, extraction, and summaries to fast cheap Flash models, reserving expensive Frontier reasoning strictly for hard edge cases!

**Clara:** Lever Three: trim bloated RAG retrieval from twenty messy chunks down to the top five reranked passages! Lever Four: cap agent tool loops at six steps and truncate giant API responses so one weird error never loops fifty times!

### Act 4: Pricing & Packaging AI So Customers Love It And Finance Wins

**Clara:** How should you package customer-facing AI without scaring buyers with raw token jargon? Never bill executives per 'million input tokens'. nobody knows what a token is! Include generous monthly AI Action Credits inside each seat tier (like '200 contract reviews included') and sell clean top-up packs or outcome tiers for heavy automation teams!

**Sam:** For internal company apps, apply the exact same discipline: assign soft monthly token budgets per department cost center with friendly eighty-percent Slack warnings and monthly FinOps showback! Publishing transparent credit meters inside the product UI prevents bill shock and builds strong customer trust!

### Act 5: Checking Margin Health Every Month Alongside Cloud Hosting

**Sam:** Review a tiny monthly AI Margin Report listing your top ten highest-token tenants beside their subscription revenue! Whenever an account drops below sixty-five percent gross margin, inspect whether a prompt bug is looping. OR celebrate and pitch them an Enterprise Automation add-on!

**Clara:** The best part: when your app already tracks cost per task and routes cleanly, every new faster, cheaper model release becomes an instant gross-margin tailwind! Pair that monthly review with automated Slack alerts whenever any single customer crosses fifty percent of their monthly credit allowance so nobody gets a surprise bill!

### Act 6: Takeaway: Meter Cost Per Task, Cache Prefixes, Route Flash-First

**Clara:** Lock in Episode Nine! Measure p50 and p99 cost per completed task, stack prompt caching with Flash-first routing, and package heavy workflows in clear Action Credits so growth stays wildly profitable! Next up in Episode Ten: Multi-Vendor Model Routing and avoiding foundation-model lock-in!

**Sam:** Grab our AI Unit Economics Spreadsheet formula and Prompt Caching checklist inside the Episode Nine study guide!
