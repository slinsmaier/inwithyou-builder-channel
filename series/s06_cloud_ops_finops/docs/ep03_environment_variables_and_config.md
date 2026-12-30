# S06 Ep 03: Environment Variables & Why Config Never Lives in Code

> **Series:** Cloud Ops, Git, CI/CD, Deployments & FinOps (Phase 1 · Runways, Config & Pre-Flight Gates)  
> **Mental Model:** Cockpit Instrument Dials vs. Welded Airplane Wings  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A builder accidentally commits a local .env file containing an OpenAI and Postgres password into a GitHub repository; automated scraper bots harvest the key in 40 seconds and rack up $6,800 in crypto/AI abuse before breakfast.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders hardcode Staging URLs or API keys inside source files, accidentally commit .env files into Git, or prefix private keys with NEXT_PUBLIC_ or VITE_ exposing them in browser bundles.
- **Production Rule:** Separate welded code from runtime environment variables strictly: gitignore .env permanently, commit a safe placeholder .env.example, load Production secrets from a managed Secrets Manager, validate all required env vars at boot (fail fast), and never prefix private secrets with NEXT_PUBLIC_ or VITE_.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our app's configuration and environment variables: verify .env is listed in .gitignore and absent from Git history, generate a clean .env.example with placeholder values only, add a strict startup Zod/Pydantic env validator that fails fast if any required variable is missing, and verify zero private keys use NEXT_PUBLIC_ or VITE_ prefixes.
```

### Architecture / InfoSec Review Question

> If an attacker downloads your entire Git repository or inspects browser DevTools network bundles, can they recover a single database password or vendor API key?

### Drop-In `AGENTS.md` Rule

- **S06-03:** Keep 100% of environment-specific URLs and secrets out of source code and Git; gitignore .env, maintain .env.example, validate required env vars at startup, store Prod secrets in a Secrets Manager, and never use NEXT_PUBLIC_/VITE_ on private keys.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Forty Seconds From 'git push' To $6,800 In Stolen API Charges

**Sam:** Here is a terrifying statistic every builder should memorize: automated bots scan public GitHub commits continuously every single second. When a builder accidentally commits a dot-env file holding an AI or cloud API key. Bots scrape it in under forty seconds and run up six thousand eight hundred dollars in charges before you even spot your mistake!

**Clara:** And remember: Git is a permanent Flight Recorder! Simply deleting dot-env in your NEXT commit does NOT erase the key from Git history! Any exposed key must be assumed compromised and rotated immediately. Picture welded airplane wings versus cockpit dials: your CODE is welded steel identical on every flight. Environment Variables are the cockpit dials set differently for Dev, Staging, and Production!

### Act 2: Four Rules For Clean Environment Variables (.gitignore, .env.example & Vaults)

**Sam:** Give us the exact four-step config hygiene checklist to run on minute one of every new project!

**Clara:** Rule one: add dot-env and dot-env-local to dot-gitignore BEFORE your very first commit, and turn on GitHub Secret Scanning! Rule two: commit ONE safe template file named dot-env-example containing variable names with blank placeholders so teammates know what settings exist without seeing real keys. Rule three: in Staging and Production, inject secrets strictly from your cloud Secrets Manager, never pasting keys into Slack or Dockerfiles. Rule four: validate every required variable on server boot. So a missing key crashes immediately on startup with a clear message instead of throwing mysterious errors at two AM!

### Act 3: The Sneakiest Frontend Leak: NEXT_PUBLIC_ And VITE_ Prefixes

**Sam:** Watch out for the number-one mistake builders make in Next.js or Vite! Your frontend code cannot read a server variable called OPENAI_API_KEY. So the AI agent helpfully 'fixes' the error by renaming it NEXT_PUBLIC_OPENAI_API_KEY or VITE_SUPABASE_SERVICE_KEY!

**Clara:** Anything prefixed with NEXT_PUBLIC_ or VITE_ gets baked literally in plain text straight into the JavaScript file downloaded to EVERY user's browser! Reserve public prefixes strictly for harmless public values like your app logo URL or public analytics ID. Every single secret, LLM key, database URL, and Stripe secret stays 100% server-only!

**Sam:** Wait: what if someone watching this realizes they ALREADY pushed a key to a repo last week? Do NOT panic and waste ten minutes trying fancy Git history scrubbing first! Step one, in sixty seconds flat: REVOKE and rotate the exposed key in Stripe, OpenAI, or AWS immediately so it becomes worthless! THEN scrub Git history and alert InfoSec transparently.

### Act 4: Config vs. Code: Zero Re-Editing When Moving Staging To Prod

**Sam:** Notice how clean deployments become when ZERO URLs or keys live inside code! The exact same tested build artifact moves from Staging to Production untouched; only the environment dials swap from Staging Postgres to Prod Postgres!

**Clara:** Software engineers call that Principle Three of the Twelve-Factor App: strict separation of config from code. Open any PR containing zero hardcoded hostnames or keys and InfoSec nods immediately.

**Clara:** Environment variables hold more than passwords! Put feature limits, rate-limit thresholds. And safe email-sink addresses in environment config too so you can tune staging and production independently without editing code or redeploying.

### Act 5: Weld The Code, Dial The Config

**Sam:** Gitignore dot-env on minute one, commit clean dot-env-example, validate vars at startup, and NEVER attach NEXT_PUBLIC_ or VITE_ to a private key!

**Clara:** Now what checks EVERY pull request automatically for leaked secrets, broken tests, and bad SQL BEFORE any plane gets cleared for takeoff? Next in Episode Four: CI/CD Pipelines!
