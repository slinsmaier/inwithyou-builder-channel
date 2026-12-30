# S06 Ep 15: Right-Sizing Internal Apps: $20/mo vs. $4,000/mo Stacks

> **Series:** Cloud Ops, Git, CI/CD, Deployments & FinOps (Phase 3 · FinOps, Ownership & Go-Live Runbooks)  
> **Mental Model:** Renting A Sprinter Van Instead Of Buying A 747 For Local Deliveries  
> **Target Runtime:** ~5.2 min

---

## 1. The Workplace Incident

A team copies a Big-Tech microservices reference diagram for a 180-user internal intake portal, spending $4,100 a month on Kubernetes, Kafka, Elasticsearch, and multi-AZ clusters when an $85/month Cloud Run plus Postgres stack runs faster.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** AI tools copy internet-scale Big-Tech blog architectures (Kubernetes + Kafka + Elasticsearch + Redis Cluster + multi-region DBs) for tiny 200-employee internal apps, burning $4,000/month in idle overhead.
- **Production Rule:** Size cloud infrastructure strictly to actual active user count and peak requests per second: start internal apps (< 5,000 staff) on one Managed Container service + one right-sized Managed Postgres (with PITR) + Object Storage (~$50-$150/mo), and scale up only when measured metrics demand it.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Right-size our cloud architecture for our real traffic profile (user count, weekday business hours, peak concurrent clicks): compare a minimal Managed Container + Managed Postgres + S3 stack (~$80-$150/mo) against heavier components (Kafka, Elasticsearch, Kubernetes, Redis Cluster) and cut every component not justified by measured demand today.
```

### Architecture / InfoSec Review Question

> Does your proposed monthly cloud bill match the real user volume of this internal app, and which optional services can we remove before launch?

### Drop-In `AGENTS.md` Rule

- **S06-15:** Size every cloud stack strictly to measured user count and risk tier: default internal apps (< 5,000 users) to Managed Containers + single Managed Postgres + Object Storage (~$50-$150/mo) and skip Kafka, Kubernetes, and dedicated search clusters until metrics prove a bottleneck.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The $4,100/Month Cloud Bill For A 180-Employee Intake Form

**Sam:** I reviewed an architecture proposal last year for a clean internal IT equipment request portal used by one hundred eighty employees. The proposed cloud bill was four thousand one hundred dollars EVERY MONTH! Why? Because the template included a managed Kubernetes cluster, a three-node Kafka stream, an Elasticsearch cluster, a multi-region Redis cluster, and oversized databases!

**Clara:** Classic Big-Tech blog copy-paste! Picture buying a Boeing 747 and hiring six pilots just to deliver forty boxes across downtown Chicago! A tidy Sprinter Van costs eighty-five dollars, parks anywhere, and actually arrives FASTER because you skip two hours of airport security!

### Act 2: Three Honest Size Tiers (With Real Monthly Cloud Math)

**Clara:** Keep three honest cloud cost benchmarks in your pocket! Tier A, under two hundred internal staff: one Managed Container service, one small managed Postgres with PITR backups. And private S3 costs roughly twenty-five to eighty dollars a month! Tier B, up to five thousand internal staff: two stateless containers, PgBouncer, one medium Postgres, a small managed Redis. And a worker runs one hundred twenty to four hundred dollars a month!

**Sam:** Only Tier C, high-traffic external customer products needing Four Nines uptime, multi-AZ hot standbys. And WAF protection, legitimately starts around eight hundred to two thousand dollars a month! Ninety percent of internal corporate apps belong happily in Tier A or Tier B!

### Act 3: Four Services You Can Almost Always Cut Before Launch

**Sam:** Notice a brilliant pattern running through all six of our series! One boring, managed PostgreSQL box replaces FOUR expensive extra infrastructure tools on day one!

**Clara:** Watch four huge cloud bills vanish instantly! First, cut Kafka and use a Postgres Outbox table or lightweight SQS queue. Second, cut Elasticsearch and use Postgres built-in full-text tsvector search. Third, cut Pinecone and use Postgres pgvector right inside your same database! Fourth, cut self-managed Kubernetes and deploy your single Dockerfile straight onto Cloud Run or ECS Fargate!

**Sam:** Wait: how do you know when you genuinely outgrew your eighty-five-dollar Sprinter Van and SHOULD upgrade? Watch real numbers: sustained database CPU above seventy percent during weekday peaks, p95 latency climbing past five hundred milliseconds despite clean indexes, or storage crossing eighty percent!

### Act 4: Sleep Non-Prod Overnight & Climb Only When Gauges Demand It

**Sam:** Plus remember: internal Staging environments only get used roughly forty hours out of one hundred sixty-eight hours a week! Turning on scale-to-zero containers and auto-pausing Staging databases overnight cuts Staging cloud costs by seventy-five percent effortlessly!

**Clara:** And here is the secret bonus InfoSec loves most: cutting four unnecessary cloud services shrinks your security attack surface, cuts four vendor reviews to zero. And makes every single incident ten times simpler to debug!

**Clara:** And scaling managed Postgres from two CPUs to four CPUs takes literally three minutes inside AWS RDS or Cloud SQL! Paying eighty-five dollars today NEVER traps your future growth tomorrow.

**Sam:** Compare those numbers on one CFO slide! Replacing a forty-eight-thousand-dollar legacy tool with an eighty-five-dollar Sprinter Van saves over forty-six thousand dollars every year. A four-thousand-dollar Kubernetes cluster eats your entire savings before month twelve!

### Act 5: Drive The Sprinter Van Until You Outgrow It

**Sam:** Match your monthly stack to your true user count, let one managed Postgres replace four pricey extra clusters, and only upgrade when real Golden Signals prove demand!

**Clara:** Speaking of keeping stacks nimble, when is using a convenient cloud-managed service smart speed, versus dangerous vendor lock-in? Next in Episode Sixteen!
