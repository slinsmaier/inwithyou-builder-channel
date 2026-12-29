# S10 Ep 03: How to Read an Engineering RFC & PR Without Coding

> **Series:** Decode Engineering: Executive Tech Fluency (Season 1 · Bridging Business & Engineering)  
> **Mental Model:** The Building Permit & Site Inspection Walkthrough  
> **Target Runtime:** ~12.3 min

---

## 1. The Workplace Incident

A Product Manager or Ops Director gets tagged on a 12-page Engineering RFC or a GitHub Pull Request packed with code diffs and unfamiliar jargon. Most non-engineers either click Approve blindly or stay quiet until a bad business assumption ships three months later. Clara shows how to inspect any RFC or PR in ten minutes without knowing syntax, and gives six plain-English questions senior engineers genuinely respect.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Non-technical stakeholders either rubber-stamp long Engineering RFCs and AI-generated Pull Requests with 'LGTM!' because the code syntax looks intimidating, or stall reviews by nitpicking low-value cosmetic labels.
- **Production Rule:** Audit every RFC and Pull Request across four high-impact business boundaries without reading raw syntax: Non-Goals and Scope Assumptions, Core Data Entities and Deletion Rules, Failure Modes and Rollback Behavior, and Automated Test Names covering edge cases.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Summarize this Engineering RFC or GitHub Pull Request in plain English for a business owner across four exact lenses: (1) explicit scope and non-goals, (2) database tables, states, and deletion rules changed, (3) what fails and how we roll back if an external dependency breaks, and (4) which real business edge cases are proven by automated tests.
```

### Architecture / InfoSec Review Question

> Before approving this RFC or PR, did both the business owner and engineering lead explicitly verify the non-goals, data retention behavior, rollback path, and edge-case test matrix?

### Drop-In `AGENTS.md` Rule

- **S10-03:** When reviewing or generating Engineering RFCs and PRs for non-technical stakeholders, always surface four plain-English sections up top: Scope & Non-Goals, Data Entities & State Changes, Failure/Rollback Behavior, and Plain-English Edge-Case Test Coverage.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The 12-Page RFC Tag That Makes Business Leaders Freeze

**Clara:** Welcome to Episode Three of Decode Engineering. Today we decode two artifacts that sit at the heart of every serious engineering team: the Engineering RFC, short for Request for Comments, and the GitHub Pull Request. You do not need to write a single line of Python or TypeScript to catch million-dollar mistakes in both.

**Sam:** Be honest, how many of us have done this? A staff engineer tags you in Slack saying: 'Hey Sam, dropped the RFC for the new billing migration, please review by Thursday!' You open a twelve-page doc filled with sequence diagrams, Redis keys, and Kafka topics. You feel totally out of your depth, leave two polite thumbs-up emojis, and type 'Looks great to me!'

**Sam:** Then three months later it ships. And Finance is shocked to discover partial refunds are no longer supported because line fourteen of the Non-Goals section quietly cut them out! Nobody caught it when it was free to fix!

**Clara:** Picture an Engineering RFC as a Building Permit and Blueprint Review before concrete gets poured. As the business owner, you are NOT inspecting electrical wire gauges! You are checking whether the loading dock fits our delivery trucks, whether emergency exits exist, and whether the contractor accidentally removed the second floor!

### Act 2: The Four Sections Of An RFC That Belong To You

**Sam:** Give me the ten-minute blueprint scan. When a twelve-page RFC lands in my inbox, which sections can I safely skim, and which four sections demand my sharp attention?

**Clara:** Skim low-level library comparisons and internal class diagrams first. Go straight to Checkpoint one: Problem Statement, Goals, and especially NON-GOALS. Every unspoken assumption hides inside Non-Goals! Check whether anything Finance, Legal, or Sales actually expects in launch month got parked out of scope.

**Clara:** Checkpoint two: Data Model and Lifecycle States. Ignore column syntax and read the plain nouns! If a table links one Customer to one Contract, ask immediately: 'Wait, our enterprise customers sign THREE separate contracts across subsidiaries! Does this schema block multi-contract accounts?' Catching one cardinality mistake in an RFC saves six weeks of painful refactoring.

**Sam:** What about Checkpoints three and four? How does a non-engineer evaluate Failure Modes and Alternatives Rejected?

**Clara:** Checkpoint three is Failure Modes and Rollback: ask what our customer or employee sees on screen when Stripe, NetSuite, or the AI vendor goes down for twenty minutes. And how fast Engineering can flip back to the old version if launch day breaks. Checkpoint four is Alternatives Rejected: read why the simpler option was rejected. Sometimes an engineer built a complex rocket ship solely because they assumed a product requirement was rigid when you would happily flex it!

### Act 3: The Five-Minute Non-Coder GitHub Pull Request Inspection

**Sam:** Now move from pre-build RFCs to actual code delivery: GitHub Pull Requests. Today, both engineers AND AI coding agents open Pull Requests asking for approval. When I open a PR with four hundred green and red code lines, where on earth do I even look?

**Clara:** Skip ninety percent of the boilerplate syntax and inspect four specific spots in five minutes flat. Spot one: the PR Description and Screenshots. Does it clearly state what changed, why, and how it was tested? If a PR touching money or UI has a blank description, ask for two sentences before approving.

**Sam:** Spot two: database migration files, usually inside a folder named migrations or schema. Look for scary words like DROP TABLE, DROP COLUMN, or ON DELETE CASCADE! Even without coding, spotting ON DELETE CASCADE on an invoices table catches a compliance disaster instantly.

**Clara:** Spot three is my personal favorite: scroll straight to the test files and read ONLY the English test titles! Good tests read like plain business sentences. 'rejects manager approval above one thousand dollars', 'returns 403 when user requests another department report', 'blocks duplicate payout on retried Idempotency-Key'. If all tests only check happy paths, you just caught a massive gap!

**Sam:** And Spot four: config files and user-facing strings. Make sure zero API keys or NEXT_PUBLIC private secrets slipped in, and check that error messages actually tell users what to do instead of 'Error 500 undefined'.

### Act 4: Six Questions That Make Senior Engineers Respect Your Review

**Sam:** Tone matters hugely here. Some business leaders worry that commenting on an RFC or PR makes them look clueless or annoying to senior engineers. What exact questions make engineers genuinely glad you read their doc?

**Clara:** Senior engineers LOVE reviewers who protect them from surprise business edge cases. Keep six golden questions ready. One: 'What happens to existing historical records created before launch day?' Two: 'Which Finance dashboards, ERP syncs, or external partners consume this data downstream?' Three: 'What does a user see if that third-party API stalls for thirty seconds?'

**Sam:** Four: 'If we relax requirement X for Version One, does this shrink from three weeks to four days?' Engineers almost NEVER hear a stakeholder proactively offer to simplify scope! Five: 'How will we know in production if this starts failing quietly?' Six: 'What is our clean rollback button if launch morning goes sideways?'

**Clara:** Ask Question Four just once in an RFC review. And every staff engineer in the room stops seeing you as a ticket-filer and starts treating you as a strategic engineering ally.

### Act 5: Three Review Anti-Patterns That Destroy Trust

**Sam:** Now give us the flip side: what are the three review habits that frustrate engineers instantly?

**Clara:** Anti-pattern one: rubber-stamping LGTM without reading, then raising major objections two days before release. Anti-pattern two: sneaking brand-new feature requests into the comment section of a finished Pull Request instead of opening a follow-up ticket. Anti-pattern three: bikeshedding tiny cosmetic button labels while ignoring the core data model and rollback risks.

**Sam:** Pro tip borrowed straight from engineering teams. Prefix minor optional comments with 'Nit:' or 'Non-blocking:' and reserve 'Blocking question:' strictly for real customer, financial, or compliance risks!

### Act 6: Using AI As Your Private RFC & PR Translator

**Clara:** Here is one huge superpower you already hold inside your approved enterprise AI tool. Whenever a dense twelve-page RFC or massive Pull Request lands on your desk, NEVER use public consumer AI. Yet inside your company's approved Enterprise AI workspace, use it as a private four-lens translator!

**Sam:** Paste the RFC or PR diff inside your approved enterprise workspace and ask: 'Translate this for a business owner across four bullets. Explicit non-goals, every database table or deletion rule changed, what happens when external dependencies fail. And which business edge cases lack automated tests.'

**Clara:** In ninety seconds you understand the entire architecture landscape, walk into the review calm and prepared, and ask two razor-sharp questions that protect the business.

### Act 7: Applying The Exact Same Lens To Your Own AI-Built PRs

**Sam:** And notice the double payoff: this exact five-minute PR inspection does NOT just help you review Engineering's work. It is the exact skill you need every single day when your OWN AI coding agent finishes a branch and asks you to merge!

**Clara:** Before clicking Merge on any AI-generated branch, run the exact same four-spot check. Read the migration file for unsafe drops or cascades, read the plain-English test names for 403 and edge-case proofs, verify zero private secrets entered frontend config. And confirm the PR actually stayed inside your slice scope.

### Act 8: The 10-Minute Review Habit That Pays Off All Year

**Sam:** Next time you get tagged on a twelve-page RFC or a GitHub Pull Request, do not freeze and do not rubber-stamp LGTM. Spend ten focused minutes on Non-Goals, Data Entities, Failure Modes, and Plain-English Test Names!

**Clara:** The printable 10-Minute RFC & PR Inspection Scorecard and our Enterprise AI Translator prompt are waiting in the companion Markdown guide. You do not need to read wire gauges to catch a missing loading dock. See you in Episode Four of Decode Engineering!
