# S15 Ep 02: Capstone Ch 02: Sizing Trade-Offs & Our Monolith-First Architecture Charter

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 1 · Discovery, Sizing & Architecture Blueprint)  
> **Mental Model:** Choosing A Solid 2-Story Steel Frame Over A 90-Story Skyscraper Rig For A 450-Person HQ  
> **Target Runtime:** ~7.2 min

---

## 1. The Workplace Incident

A well-meaning contractor proposes Kubernetes, Kafka, Pinecone, MongoDB, and six microservices for Meridian's 450-person internal Spend Hub. Clara and Sam apply Series 01's 4-Axis Trade-Off Lens to lock a fast, boring Modular Monolith + Single Managed Postgres + Object Storage stack.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Scaffolding Kubernetes, Kafka, a separate vector database, NoSQL, and 6 microservices for a 450-user corporate app. Or cutting SSO, Postgres backups, and audit logs to ship a fragile weekend demo.
- **Production Rule:** Size strictly to real load (450 staff, ~40 peak concurrent users, ~15,000 contracts/invoices): 1 stateless Modular Monolith container service (Cloud Run/ECS), 1 managed PostgreSQL database (+ `JSONB`, `pgvector`, RLS, PgBouncer), 1 Redis queue/cache, and encrypted S3/GCS Object Storage: with explicit numeric revisit triggers.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Produce a 1-page Architecture Sizing & Trade-Off Charter for Meridian Global (450 employees, 40 peak concurrent users, 15,000 PDFs, US+EU residency): reject resume-driven microservices, evaluate our Modular Monolith + single managed Postgres + Object Storage stack across Speed, Safety, Cost, and Simplicity, and define exact numeric revisit thresholds.
```

### Architecture / InfoSec Review Question

> Why are we running one modular service and one Postgres database instead of separate vector and microservice clusters: and what exact load metric would trigger splitting later?

### Drop-In `AGENTS.md` Rule

- **S15-02:** Size corporate stacks to verified user count and peak concurrency: default to a stateless Modular Monolith plus single managed Postgres (`pgvector` + `JSONB`) and encrypted Object Storage, documenting explicit numeric revisit triggers.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Contractor's 7-Microservice Proposal For 450 Employees

**Clara:** Welcome to Chapter Two of our Meridian Global Capstone! Yesterday we locked our Discovery Brief and CFO Pilot Charter. Today an external agency pitches their architecture diagram for our 450-person Spend Hub: six microservices on Kubernetes, Apache Kafka, MongoDB, Pinecone, and Elasticsearch! Annual infrastructure plus ops staffing: 320,000 dollars BEFORE processing a single contract!

**Sam:** Let us do thirty seconds of real arithmetic! Meridian has 450 total employees across twelve countries. Even during quarter-end close, peak concurrent users will sit around FORTY people clicking buttons at once! Total stored documents over five years: fifteen thousand PDFs! That traffic barely tickles ONE modern server!

### Act 2: Our Locked Meridian Stack: 4 Boring Pieces That Scale To 100x

**Clara:** Watch how we slash that 320,000-dollar monster down to roughly 600 dollars a month with BETTER security and ten-times faster shipping! Component One: a clean stateless Modular Monolith deployed on managed containers (Cloud Run or ECS) with auto-scaling from two to ten boxes! Component Two: ONE managed PostgreSQL database handling relational ledgers, `JSONB` metadata, `pgvector` embeddings, and Row-Level Security atomically! Component Three: encrypted S3 or Cloud Storage for raw PDF binaries! Component Four: managed Redis powering background PDF queues and rate limits!

**Sam:** Look at the massive hidden bonus of keeping relational contracts, permissions, AND `pgvector` embeddings inside ONE Postgres database! When Procurement archives an expired vendor contract, both the contract row and every AI vector chunk update inside ONE atomic transaction with zero cross-database drift!

### Act 3: What 'Modular Monolith' Actually Means (Clean Folders, Zero Network Hop Tax)

**Sam:** Why do we say MODULAR Monolith instead of giant spaghetti ball? Inside one clean Git repository and one deployable container, code splits cleanly into four isolated domain folders: `contracts`, `invoices`, `agents`, and `governance`! Each module exposes crisp typed Python interfaces with zero messy cross-table hacks!

**Clara:** You get one CI pipeline, one atomic deploy, and one clean database transaction boundary! Local tests run on a laptop in four seconds, yet any folder can split out cleanly three years from now!

### Act 4: The 4-Axis Trade-Off Matrix We Hand To The ARB & CFO

**Clara:** Document our four trade-off axes right in the Architecture Charter! Speed: pilot live in six weeks! Safety: ZERO shortcuts: full Okta SSO, Postgres RLS, PITR backups, ZDR cloud AI, and immutable audit logs on day one! Cost: under 600 dollars a month in base cloud spend! Simplicity: ONE engineer can debug the entire stack cleanly at two PM or two AM!

**Sam:** Notice what we refused to trade away for speed! Never drop SSO, encrypted backups, parameterized SQL, or human payout gates just because it is a sixty-day pilot! Boring simplicity cuts infrastructure theater, NEVER security!

### Act 5: Documenting Explicit Numeric Revisit Triggers (Answering 'Will It Scale?')

**Sam:** Every Architecture Review Board asks 'Wait: what happens if Meridian acquires three companies and grows ten times bigger?' Answer with three crisp numeric Revisit Triggers! We add a Postgres read replica ONLY if sustained DB CPU passes sixty percent! We split PDF workers onto a dedicated pool ONLY if queues exceed five hundred jobs per minute! We revisit dedicated vector databases ONLY past two million chunks!

**Clara:** Meridian serves Germany right alongside the United States. Our lean Terraform template deploys the exact same four-piece stack in US-East and Frankfurt EU-Central for strict regional residency!

### Act 6: Chapter 02 Locked: Boring Monolith, Single Postgres, Clear Revisit Math

**Clara:** Chapter Two is locked! We rejected a 320,000-dollar microservice rig for a crisp Modular Monolith, single Postgres with `pgvector`, encrypted Object Storage, and numeric revisit triggers! Next up in Chapter Three: writing our razor-sharp 1-Page PRD and Non-Functional Spec locking SLAs, latency, and exact acceptance tests!

**Sam:** Download Meridian Global's full 4-Axis Sizing Charter inside the Chapter Two study guide! See you in Chapter Three!
