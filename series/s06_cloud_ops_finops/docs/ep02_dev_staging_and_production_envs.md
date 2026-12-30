# S06 Ep 02: Dev vs. Staging vs. Production Environments

> **Series:** Cloud Ops, Git, CI/CD, Deployments & FinOps (Phase 1 · Runways, Config & Pre-Flight Gates)  
> **Mental Model:** Flight Simulator, Empty Test Runway & Live Passenger Terminal  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A team saves $40/month by pointing their Staging preview site at the exact same Production Postgres database; during a Friday demo test, a builder runs a database reset seed script and wipes 14,000 real customer records.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders save $30/month by pointing local Dev or Staging deployments at the Production Postgres database, S3 bucket, or live Stripe account, risking catastrophic wipes and GDPR staging leaks.
- **Production Rule:** Isolate Dev, Staging, and Production completely with separate databases, separate S3 buckets, separate vendor sandbox keys, synthetic-only Staging data, and visually distinct Staging banners.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Verify strict environment isolation across Dev, Staging, and Production: confirm each environment uses its own separate Postgres database, separate S3 bucket, separate vendor API keys, synthetic seed data outside Prod, and a bright visible Staging header banner so no human confuses Staging with Production.
```

### Architecture / InfoSec Review Question

> Are your Staging database, S3 storage bucket, and API secrets 100% isolated from Production, and is Staging populated strictly with synthetic non-PII data?

### Drop-In `AGENTS.md` Rule

- **S06-02:** Never share databases, S3 buckets, or live vendor API keys across Dev, Staging, and Production; keep all three isolated with synthetic-only non-prod data and a visible non-prod UI banner.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The $40/Month Shortcut That Wiped 14,000 Live Customer Records

**Sam:** Watch how trying to save forty dollars a month causes a ten-thousand-dollar emergency! A team launched their internal app cleanly, then spun up a Staging preview link so Finance could test new features. To avoid configuring a second database, they pasted the EXACT same Production Postgres URL into Staging! Two weeks later, someone clicked Reset Demo Data on Staging and wiped fourteen thousand live records!

**Clara:** Never test new landing gear on a runway packed with real passengers! Every production corporate app operates across three completely walled-off runways: Dev is your laptop Flight Simulator, Staging is your empty full-scale Test Runway. And Production is your live Passenger Terminal.

### Act 2: What Each Runway Owns (And Why Zero Pipes May Cross Walls)

**Clara:** Dev runs locally on your machine or cloud sandbox with tiny fake seed data so you break things freely ten times an hour. Staging mirrors Production's exact cloud setup, Postgres version, and SSO flow, yet sits on its OWN separate database, OWN separate S3 bucket, and vendor Sandbox keys! Production serves real employees and real data behind strict change control.

**Sam:** Wait: what about teams who clone a live Production Postgres backup straight down into Staging so tests feel 'realistic'? InfoSec and Privacy flag that immediately!

**Clara:** Never dump raw unmasked Production PII into Dev or Staging! Lower environments have looser access and noisy debug logs. Populate Staging using an automated synthetic seed generator creating realistic fake records like Cedar LLC and Jane Test, OR strictly anonymized snapshots approved by Privacy.

### Act 3: Visual Environment Banners & Read-Only Production Discipline

**Sam:** Here is a hilarious real-world human mistake. A manager opens BOTH Staging and Production side by side in two browser tabs, forgets which tab she is looking at. And deletes twenty real vendor accounts thinking she was on Staging!

**Clara:** Render a bright amber top bar across EVERY non-production environment reading 'STAGING ENVIRONMENT, SYNTHETIC TEST DATA ONLY', and give Staging its own distinct browser favicon! Plus restrict direct Production database write shells so normal humans only touch Prod through audited deploys.

**Sam:** Notice how clean the whole runway becomes when every piece respects the wall. Staging connects to Salesforce Sandbox, Stripe Test Mode, an internal email sink inbox, and its own Staging Postgres! Your whole Operations team can click Approve, Reject, and Export fifty times on Friday afternoon with zero chance of touching one real customer or real dollar!

**Clara:** AND always run every database migration on Staging FIRST! If a migration script hits a constraint snag, you fix it calmly on the empty test runway rather than mid-flight with passengers aboard.

### Act 4: AI Default Trap vs. Isolated Runways

**Sam:** And remember our FinOps trick: Staging does NOT need an expensive giant server! Run Staging on a tiny scale-to-zero or auto-sleeping cloud tier costing fifteen to thirty dollars a month. Cheap insurance against wiping Production!

**Clara:** Same Postgres version, same code, tiny cheap compute, zero shared pipes. That is clean Staging done right.

**Clara:** Register separate Okta OIDC apps for Staging and Production too! Keeping separate client IDs and callback URLs guarantees a Staging login cookie can NEVER accidentally replay against your live Production server.

### Act 5: Never Let A Test Pipe Touch Live Passengers

**Sam:** Three separate databases, three separate storage buckets, synthetic seeds in Staging, and a bright amber Staging banner.

**Clara:** Now if the EXACT same code deploys cleanly onto Dev, Staging. And Production without editing a single code file, how does it know which database and API key to use? Next in Episode Three: Environment Variables!
