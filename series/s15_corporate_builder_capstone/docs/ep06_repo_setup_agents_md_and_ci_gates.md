# S15 Ep 06: Capstone Ch 06: Day-1 Repo Setup, Master AGENTS.md & CI Quality Gates

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 1 · Discovery, Sizing & Architecture Blueprint)  
> **Mental Model:** Automated Building Code Inspector Checking Every Brick On Delivery Before Any Mortar Dries  
> **Target Runtime:** ~7.0 min

---

## 1. The Workplace Incident

Before generating application code, Clara and Sam bootstrap Meridian Global's Git repository with branch protection, pre-commit secret scanning, license/SBOM checks, offline test harnesses, and a razor-sharp Master `AGENTS.md` so every AI coding session obeys corporate standards automatically.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Coding straight on `main` with zero branch protection, zero `.gitignore` secret guards, zero `AGENTS.md` standing orders, and promising 'we will add tests and CI right before launch.'
- **Production Rule:** Bootstrap the repo on Day 1 BEFORE writing features: lock `main` behind PR reviews, commit our tailored `AGENTS.md` + `docs/ARCHITECTURE.md`, wire 6 fast GitHub Actions CI gates (secret scan, linter/types, SBOM permissive-license check, offline unit tests, schema migration dry-run, and eval suite), and ship a working `/health` walking skeleton first.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Bootstrap Meridian Global's monorepo (`meridian-spend-hub`) BEFORE feature code: create clean folder structure (`web/`, `api/`, `dbt/`, `evals/`, `docs/`), drop a tailored `AGENTS.md` enforcing our 5-Layer Forbidden list and RLS/ZDR rules, configure `.env.example` + `.gitignore` + pre-commit secret scanning, and write a GitHub Actions workflow enforcing 6 fast PR gates on a minimal `/health` walking skeleton.
```

### Architecture / InfoSec Review Question

> Is our `main` branch locked against direct pushes, and does CI automatically reject leaked API keys, copyleft GPL packages, or failing offline tests on every Pull Request from Day 1?

### Drop-In `AGENTS.md` Rule

- **S15-06:** Bootstrap branch protection, secret scanning, license SBOM checks, tailored `AGENTS.md` standing orders, and a `/health` walking skeleton in CI on Day 1 before writing business features.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Walking Skeleton Rule: Wire All 6 CI Gates BEFORE Feature One

**Clara:** Welcome to Chapter Six: closing out Phase One of our Meridian Global Capstone! Watch the mistake almost every enthusiastic builder makes on Day One: they skip CI, push straight to `main`, and promise 'We will wire tests and secret scanning right before launch!' Six weeks later, leaked tokens sit in Git history and refactoring takes twice as long!

**Sam:** Hold this mental model: An Automated Building Code Inspector Checking Every Pallet Of Bricks On Delivery BEFORE Any Mortar Dries! Today takes two hours: and protects every single Pull Request for the next five years!

### Act 2: Meridian's Clean Monorepo Layout (`web/`, `api/`, `dbt/`, `evals/`, `docs/`)

**Sam:** We create ONE clean private repository inside Meridian's GitHub org: `meridian-spend-hub`! At the root sit `AGENTS. md` and `docs/ARCHITECTURE. md` so EVERY AI coding tool reads our standing orders automatically on turn one! Five tidy top-level folders separate every concern cleanly: `web/` for our Next.js lobby, `api/` for our Modular Monolith, `dbt/` for Gold spend marts, `infra/` for Terraform, and `evals/` mirrored cleanly outside runtime containers!

**Clara:** Commit `. env. example` showing required variable names with blank dummy values, add `. env*` strictly to `. gitignore`, and turn on GitHub Push Protection so an accidentally pasted Stripe or Vertex key is physically blocked from ever entering Git history!

### Act 3: Our Tailored `AGENTS.md`: Teaching AI Coding Tools Meridian's Exact Laws

**Clara:** Drop our crisp, tailored `AGENTS. md` right at repo root! Keep it tight and concrete, not a ten-page novel! Interrogate before schema or auth edits, store money in `BIGINT` integer cents, and attach `FORCE ROW LEVEL SECURITY` to every tenant table. Never expose `NEXT_PUBLIC_` secrets, keep LLMs strictly as proposers behind deterministic code, and require offline zero-API-key tests!

**Sam:** Symlink or mirror that exact rule file cleanly so whether Sam opens Antigravity, an engineer opens Cursor, or Security runs Claude Code, every single agent follows Meridian's exact laws identically!

### Act 4: The 6 Fast Automated GitHub Actions Gates Running On Every Pull Request

**Sam:** Lock the `main` branch so ZERO code merges without green checks across six fast CI gates running in under ninety seconds! Gate One: secret scanner (`gitleaks`)! Gate Two: strict TypeScript, Ruff, and static security lint! Gate Three: CycloneDX SBOM check allowing `MIT`, `Apache-2. 0`, and `BSD` while blocking `GPL`/`AGPL`! Gate Four: offline zero-API-key `pytest` suite! Gate Five: Postgres migration dry-run! Gate Six: our deterministic AI policy and refusal evals!

**Clara:** Keeping offline CI fast: under ninety seconds with zero paid API keys: means builders actually LOVE running checks locally before pushing!

### Act 5: Ship The '/health' Walking Skeleton End-To-End On Day 2

**Clara:** Finish Day Two with a 'Walking Skeleton'! Ship ONE tiny route: `GET /health` returning `{ status: 'ok', db: 'connected' }`: all the way through GitHub Actions into staging Cloud Run connected to staging Postgres! Proving DNS, HTTPS, IAM, migrations, and CI on Day Two kills ninety percent of last-minute deployment drama!

**Sam:** Our Walking Skeleton is green in staging and all six CI gates guard `main` cleanly! Phase One is 100 percent complete, and we are ready to pour Meridian's real Postgres database foundation in Phase Two!

### Act 6: Phase 1 Complete! Next Up: Phase 2: Postgres Schema, RLS, SSO & dbt

**Clara:** Phase One of our Meridian Global Capstone is complete! Discovery locked, Monolith sized, 1-page PRD and Threat Model signed, 5-Layer Diagram committed, and our Walking Skeleton live behind six automated CI gates! Next up in Chapter Seven: kicking off Phase Two: designing Meridian's normalized Postgres Ledger Schema, Foreign Keys, and Soft Deletes!

**Sam:** Grab Meridian Global's starter `AGENTS. md` and 6-Gate GitHub Actions YAML inside the Chapter Six study guide! See you in Phase Two!
