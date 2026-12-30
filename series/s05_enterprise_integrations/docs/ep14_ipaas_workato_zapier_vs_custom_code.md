# S05 Ep 14: iPaaS (Workato, Zapier, n8n) vs. Custom Integration Code

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 3 · Legacy Bridges, iPaaS & Governance)  
> **Mental Model:** Hiring FedEx Express vs. Operating Your Own Armored Fleet  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A team builds a 40-step nested financial billing workflow inside Zapier costing $4,200 a month in task overages with zero Git history, while another team spends three weeks coding a custom OAuth connector for a simple Slack-to-Jira alert that Workato solves in ten minutes.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders either push complex multi-table financial state machines into brittle 40-step no-code Zaps with zero Git version control and massive per-task bills, OR hand-code brittle OAuth plumbing for simple 3-step SaaS notifications.
- **Production Rule:** Choose iPaaS (Workato/Zapier/n8n) vs. Custom Code using four objective tests: volume and per-task cost, branching/transaction complexity, Git/CI testability requirements, and pre-built vendor connector maintenance.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Evaluate whether this integration belongs in our corporate iPaaS (Workato/n8n/Zapier) or custom backend code across four criteria: monthly event volume and task cost, need for ACID database transactions or complex branching, required Git/CI regression testing, and whether the vendor requires brittle legacy SOAP/OAuth connector maintenance.
```

### Architecture / InfoSec Review Question

> Why does this workflow live in an iPaaS recipe instead of version-controlled code (or vice versa), and how are secrets, retries, and task costs governed?

### Drop-In `AGENTS.md` Rule

- **S05-14:** Evaluate iPaaS vs. custom integration code before building: use approved iPaaS for low-volume, standard SaaS connector glue (<= 5 steps); move high-volume, stateful, transactional, or heavily tested business logic into Git-versioned code.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The $4,200/Month 40-Step Zap vs. The Three-Week Slack Script

**Sam:** I have seen BOTH sides of this debate go sideways inside real companies! On one team, Ops built a forty-step billing workflow in Zapier with nested loops and webhooks. Nobody could diff changes, one edit silently broke invoicing, and monthly task bills hit four thousand two hundred dollars! On another team, a builder spent three weeks hand-coding OAuth refresh logic just to copy a HubSpot form into Slack!

**Clara:** Picture an iPaaS platform like Workato, Zapier, Make. Or self-hosted n8n as FedEx Express: pre-built shipping labels, maintained OAuth connectors for five hundred SaaS tools, and instant dashboards. Custom code is running your own Armored Fleet. Neither wins everywhere; four clear tests pick the right answer in two minutes.

### Act 2: When Approved iPaaS (Workato, Zapier, n8n) Wins Hands-Down

**Clara:** Reach for your company's approved iPaaS first whenever three conditions hold. First, the workflow is linear, five steps or fewer, moving simple events between standard SaaS apps like Typeform, Slack, Jira, HubSpot, and Salesforce. Second, volume stays modest, under a few thousand tasks a day. Third, you want the iPaaS vendor to maintain annoying OAuth refresh cycles and SOAP connectors for you!

**Sam:** Quick InfoSec checkpoint from Series Three: NEVER sign up for a personal Zapier account on a credit card and pipe customer PII through it! Use ONLY your company's approved enterprise Workato, Tray, or VPC-hosted n8n instance connected to corporate SSO and scoped service accounts.

### Act 3: Four Triggers To Move Out Of iPaaS Into Custom Versioned Code

**Sam:** Now give us the four bright red lines saying: stop stretching no-code boxes and graduate this integration into clean Git-versioned code!

**Clara:** Four exact triggers! Trigger one: high volume where per-task iPaaS fees exceed five hundred dollars a month while a twenty-dollar cloud worker handles millions of events cheaply. Trigger two: financial or compliance writes needing Postgres ACID transactions, Outbox tables, and strict penny tie-outs. Trigger three: complex branching beyond ten steps where visual boxes turn unreadable. Trigger four: critical rules requiring Git pull-request diffs and automated CI tests before changes ship.

**Sam:** And even when an integration legitimately stays inside Workato or n8n, treat those recipes like real production systems! Put them in separate Dev and Prod workspaces, export recipe JSON snapshots to Git every week, wire error Slack alerts. And document an owner alias so zero zombie Zaps run unowned!

### Act 4: The Hybrid Pattern: Custom Code Core + Thin iPaaS Edge

**Sam:** Look how clean the hybrid split is! Keep your core pricing logic, Postgres ledger. And ACID approval rules inside clean Git-versioned backend code. Then emit one verified webhook into Workato for trivial downstream notifications like updating a Marketing Slack channel or logging a Google Sheet!

**Clara:** Exactly! Your core financial ledger stays tested, cheap. And audited in Git, while Ops teams still stay agile on lightweight edge notifications without begging Engineering for every new Slack alert.

**Clara:** Keep one shared company automation catalog listing every active Workato recipe AND every custom integration worker, its business owner, its data tier, and its monthly cost. Zero shadow automations hiding in personal accounts!

**Sam:** Review your iPaaS task invoice every single quarter! The day a noisy recipe crosses one hundred thousand tasks a month. Move that single high-volume loop to a tiny twenty-dollar cloud worker and keep the rest right in Workato.

### Act 5: Pick The Tool That Matches The Blast Radius

**Sam:** Check volume, transaction risk, step count, and Git testability before choosing. Simple SaaS glue stays in approved iPaaS; stateful money and high-volume syncs live in clean code.

**Clara:** Whether you run Workato or custom workers, failed envelopes WILL land in the corner eventually. Next in Episode Fifteen: building Dead-Letter Queues and safe Replay Dashboards!
