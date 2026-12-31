# S10 Ep 15: Cloud & AI Unit Economics: Reading a FinOps Forecast Like a CFO

> **Series:** Decode Engineering: Executive Tech Fluency (Season 1 · Bridging Business & Engineering)  
> **Mental Model:** Metered Electric Grid vs. All-You-Can-Eat Buffet  
> **Target Runtime:** ~5.2 min

---

## 1. The Workplace Incident

A B2B SaaS company launches a beloved 'unlimited AI assistant' inside its $49/seat plan. Adoption explodes, gross margin plunges from 81% to 54% in one quarter, and Finance demands an immediate feature freeze. Clara breaks down Cloud and AI Unit Economics (fixed vs. variable costs, cost per active workflow, model tiering, and prompt caching) so Finance, Product, and Engineering price AI features profitably before launch.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Pricing AI-powered features as flat 'unlimited' seats while routing every click to the most expensive frontier model with uncached full-document context and zero per-tenant spend ceilings.
- **Production Rule:** Model Cost-Per-Workflow before launch (tokens + retrieval + compute), tag every cloud and LLM call by `feature_id` and `tenant_id`, route 80% of extraction work to fast/cheap models, turn on prompt caching, and enforce soft alerts plus hard monthly tenant quotas.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Build a pre-launch Unit Economics model for this feature: estimate average and P99 tokens/run, monthly runs per user, fast-vs-frontier model routing savings, prompt-caching hit rate, and exact gross margin impact at our target seat price.
```

### Architecture / InfoSec Review Question

> What is our verified Cost-Per-Workflow and P99 power-user cost for this AI feature, and what automated spend cap prevents one heavy customer from turning their account margin negative?

### Drop-In `AGENTS.md` Rule

- **S10-15:** Treat every LLM call and cloud query as metered electricity, never free software marginal cost. Require a Cost-Per-Workflow sheet, tenant cost tags, fast-tier routing, caching, and hard spend caps before launching any AI feature.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Viral AI Feature That Wrecked Gross Margin

**Clara:** Welcome to Episode Fifteen of Decode Engineering! Today we bridge the toughest conversation between the CFO and the CTO. Cloud and AI Unit Economics.

**Sam:** Look at what just happened to a fast-growing software company! Product launched an 'unlimited AI assistant' inside their forty-nine dollar per seat plan. Customers loved it! Usage tripled in thirty days, and suddenly SaaS gross margin crashed from eighty-one percent down to fifty-four percent!

**Clara:** Picture our mental model: Metered Electric Grid versus All-You-Can-Eat Buffet. Classic SaaS software behaved like a digital textbook: once written, serving user ten thousand cost pennies. Generative AI behaves like electricity! Every single button click spins a real GPU meter. Sell unlimited electricity at a flat buffet price, and your heaviest fans quietly bankrupt your margin!

### Act 2: The Four Numbers Every Leader Must Read on a FinOps Sheet

**Clara:** Stop reading raw AWS or OpenAI invoices full of confusing SKU names! Ask Engineering for four business-readable numbers instead. Number One: Fixed Base Cost (databases and servers running at zero users) versus Variable Meter Cost. Number Two: Cost Per Completed Workflow, like twelve cents per analyzed contract. Number Three: P99 Power-User Cost, because the top one percent of heavy users often drive forty percent of your AI bill! Number Four: Cost Tagged by Feature and Customer!

**Sam:** That is huge! Total cloud spend going up twenty percent is awesome if revenue grew fifty percent and Cost Per Workflow dropped in half! Without unit economics, Finance ends up cutting the exact infrastructure powering profitable growth.

### Act 3: Three Engineering Levers That Cut AI Spend by 70 Percent

**Sam:** When our CFO sees a forty-cent Cost Per Workflow in a prototype, what are the three fastest engineering levers to cut that bill before we raise prices?

**Clara:** Lever One is Model Routing! Send eighty percent of simple classification, tagging, and extraction tasks to tiny fast models costing ten X less, and reserve frontier reasoning models only for hard synthesis steps! Lever Two is Prompt Caching, so you stop paying full price to re-read the exact same thirty-page company handbook on every user question! Lever Three is Hard Loop and Output Caps, stopping runaway retries and multi-agent loops dead in their tracks!

**Sam:** Plus my favorite zero-cost lever from Series Seven: move repeatable cron scrapes, sorting, and math back into plain deterministic Python! Zero tokens beats cheap tokens every single time.

### Act 4: Aligning Pricing Models With Metered Reality

**Clara:** Once Engineering cuts unit cost by seventy percent, Product and Finance match the commercial packaging! For lightweight AI features, bundle a generous visible Fair-Use Cap into the flat seat price so normal users never feel nickeled-and-dimed while whales cannot drain margin. For heavy autonomous runs like deep contract audits or video generation, price cleanly by usage credits or completed outcomes!

**Sam:** And wire a twenty-four-hour Spend Anomaly Alert straight into a shared Finance and Engineering Slack channel! Catching a runaway staging script at two hundred dollars on Tuesday beats finding a twenty-thousand-dollar surprise on the first of the month.

### Act 5: Blind Flat Pricing vs. Metered FinOps Discipline

**Sam:** Put Cost Per Workflow and P99 Whale Cost onto one shared quarterly spreadsheet! Suddenly Finance stops treating Engineering as a mystery black hole, and Engineering designs leaner architectures on Day One.

**Clara:** Every AI feature is both a product design decision and a gross-margin decision. Leaders who model both together build profitable AI businesses while competitors bleed cash on viral demos.

### Act 6: Price the Meter Before You Flip the Switch

**Sam:** Model Cost Per Workflow and P99 whales before launch, tag spend by feature and tenant, route smartly with caching, and never sell uncapped GPU buffets!

**Clara:** Grab our Episode Fifteen Unit Economics Worksheet in the guide. Next in Episode Sixteen, we decode why engineering VPs keep asking to fund Platform Teams and Golden Paths, and how Paved Roads multiply company velocity!
