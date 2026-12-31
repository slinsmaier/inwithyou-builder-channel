# Outage Autopsies: Corporate Software & AI Meltdowns

**Mental Model:** NTSB Black-Box Investigation of a Highway Bridge Closure at Rush Hour

> **Open-Source Attribution:** Architectural patterns and canonical reference implementations credited to **Shubham Saboo** and [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps).

| Ep | Lesson Guide | Phase | Review Board Check |
| :---: | :--- | :--- | :--- |
| `01` | [The 5-Minute Database Migration Lock That Froze Global Payroll](docs/ep01_the_5_minute_db_lock_that_froze_payroll.md) | Season 2 · Database & Migration Meltdowns | Does our CI migration linter block plain `CREATE INDEX` and non-nullable backfills, and does every production migration enforce a short `lock_timeout` so it can never queue live requests? |
| `02` | [The Retried Webhook That Double-Charged 1,400 Enterprise Accounts](docs/ep02_the_retried_webhook_that_charged_40x.md) | Season 2 · Payments, Queues & Retry Storms | If our payment or CRM provider delivers the exact same webhook payload 10 times over 20 minutes during a slowdown, does our database guarantee zero duplicate charges, credits, or emails? |
| `03` | [The Single CDN Cache Header That Exposed Executive Salaries to Every Employee](docs/ep03_the_cdn_cache_header_that_leaked_ceo_pay.md) | Season 2 · Caching, Edge & Identity Leaks | Does every authenticated API and SSR route emit `Cache-Control: private, no-store`, and does our CDN explicitly bypass edge caching whenever a session cookie or Authorization header is present? |
| `04` | [The AI Support Bot That Invented a 90-Day Refund Policy ($180K Legal Bill)](docs/ep04_the_hallucinated_refund_policy_bot.md) | Season 2 · AI Hallucination & Commercial Liability | If a customer asks an edge-case policy question not clearly answered in our current signed Terms of Service, does our bot fail closed with a deterministic refusal and human escalation, or can it improvise a legally binding promise? |
| `05` | [The Runaway Multi-Agent Loop That Burned $48,000 Over a Holiday Weekend](docs/ep05_the_runaway_agent_loop_that_burned_48k.md) | Season 2 · Agent Loops, Tool Caps & FinOps Blowups | If an upstream MCP server returns HTTP 429 or malformed JSON all weekend, what exact hard dollar limit and max-step circuit breaker stops our agent loop inside 30 seconds? |
| `06` | [The ON DELETE CASCADE Click That Vaporized 5 Years of SOX Audit History](docs/ep06_the_cascade_delete_that_erased_audit_history.md) | Season 2 · Data Loss, Soft Deletes & Backup Drills | If an admin offboards a former manager or vendor tomorrow, does Postgres strictly block hard deletion of any linked approvals or invoices via `ON DELETE RESTRICT`, and is our `audit_logs` table append-only? |
