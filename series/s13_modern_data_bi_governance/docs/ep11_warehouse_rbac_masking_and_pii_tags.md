# S13 Ep 11: Warehouse RBAC, Dynamic PII Masking & Column-Level Security

> **Series:** Modern Data Platforms, dbt, Warehouses & BI Governance (Phase 4 · BI Governance, Security & Observability)  
> **Mental Model:** Redacted Legal Binder Where Clearance Badges Reveal Or Black Out Sensitive Lines Live  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

Every employee shares one giant `ANALYST_ROLE` in Snowflake, meaning a marketing intern running `SELECT *` can read executive salaries, customer emails, and SSNs. Clara and Sam break down role-based warehouse access, automated PII tagging, and dynamic column masking.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Granting one broad `ANALYST` or `BI_SERVICE_USER` role read access to raw schemas containing unmasked emails, salaries, and customer tax IDs, or manually maintaining duplicate 'safe' copies of every table.
- **Production Rule:** Classify sensitive columns using automated Warehouse Policy Tags (`PII_EMAIL`, `CONFIDENTIAL_COMP`, `RESTRICTED_SSN`), attach Dynamic Data Masking policies so unauthorized roles see hashed or masked values automatically (`***@domain.com`), enforce SSO-synced RBAC roles per domain, and audit every raw-PII query.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Harden our cloud data warehouse security model: (1) design least-privilege SSO-mapped roles (`ROLE_BI_READ`, `ROLE_FINANCE_RESTRICTED`, `ROLE_HR_COMP`, `ROLE_DBT_TRANSFORM`), (2) tag all PII and compensation columns in dbt YAML to trigger Snowflake/BigQuery Dynamic Masking policies automatically, and (3) block all human interactive access to `raw_*` landing schemas.
```

### Architecture / InfoSec Review Question

> If a Marketing analyst or BI service account runs `SELECT * FROM dim_employees`, does the warehouse automatically mask salary and personal email columns. or return raw plaintext?

### Drop-In `AGENTS.md` Rule

- **S13-11:** Never share one broad warehouse role across departments; bind SSO-synced least-privilege roles to automated PII policy tags and Dynamic Column Masking so unauthorized queries see masked tokens only.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The One Shared `ANALYST_ROLE` That Exposed Every Executive Salary

**Clara:** Welcome to Episode Eleven! Here is the number-one SOC2 audit failure inside fast-growing companies. Early on, someone creates ONE shared `ANALYST_ROLE` with read access to the entire Snowflake or BigQuery warehouse! Two years later, Workday payroll and customer support tickets land in that exact same warehouse. and every marketing contractor can suddenly query executive salaries!

**Sam:** Picture our mental model: A Smart Redacted Legal Binder Where Your Security Badge Automatically Blacks Out Or Reveals Sensitive Lines Live! Everyone opens the SAME clean `dim_employees` table, yet Marketing sees `department` and `start_date` while `salary_usd` appears strictly as masked stars unless your HR badge clears!

### Act 2: Dynamic Column Masking & Automated PII Policy Tags

**Clara:** In the old days, data teams maintained two painful copies of every table: `customers_raw` and `customers_safe`! Modern warehouses like Snowflake, BigQuery, and Databricks solve this with Tag-Based Dynamic Masking! Tag a column `policy: PII_EMAIL` or `CONFIDENTIAL_COMP` right inside dbt YAML! The warehouse evaluates the caller's role at query time: HR Comp sees real numbers, Finance gets hashed tokens for counting unique people, and Marketing sees `***`!

**Sam:** Notice how cool deterministic hashing is: analysts can still count unique customers or join activity across tables using `sha256_email` without EVER reading a single real person's email address!

### Act 3: The 4 Clean Warehouse Roles Mapped Directly To Corporate SSO

**Sam:** Sync warehouse roles strictly from Okta or Entra ID via SCIM. zero manual password accounts! Split access into four clean lanes! `SVC_ELT_LOADER` writes raw tables, and `SVC_DBT_RUNNER` transforms Silver and Gold. `ROLE_BI_GENERAL` reads masked Gold marts only, while narrow roles like `ROLE_HR_COMP` unlock specific columns with full logging!

**Clara:** Lock down `raw_*` landing schemas completely from interactive human queries! Only automated dbt transformation service accounts touch raw tables; humans and AI agents stay strictly in tested, policy-tagged Gold marts!

### Act 4: Row Access Policies + Blocking Shared Service Account Pass-Through

**Clara:** Watch out for one classic trap! If Looker or your AI analytics agent connects to Snowflake using ONE super-powered shared service user, every employee inherits that superuser's access! Wire OAuth identity passthrough. or pass verified SSO session attributes into Warehouse Row Access Policies. so regional managers only ever scan their own territory rows!

**Sam:** And the minute an employee is offboarded in Workday and Okta, SCIM revokes their warehouse role in under sixty seconds. zero orphaned accounts lingering in Snowflake! Pair SCIM deprovisioning with ninety-day key rotation on every service account so auditors sign off effortlessly!

### Act 5: Continuous PII Scanning & Audit Trail Verification

**Sam:** Run an automated nightly PII scanner over newly synced tables! Whenever Salesforce or Stripe adds a brand-new column matching email, phone, or SSN patterns, alert Data Ops immediately so it gets tagged and masked BEFORE any analyst queries it!

**Clara:** When SOC2 auditors ask who viewed payroll tables over the last twelve months, you export one clean immutable query log in thirty seconds and pass with zero findings! Test your masking policies automatically in CI by connecting as `ROLE_BI_GENERAL` and asserting `salary_usd` returns null while `ROLE_HR_COMP` sees verified test values! Automated proofs beat manual screenshots every time!

### Act 6: Takeaway: SSO Roles + PII Tags + Dynamic Masking = Calm Audits

**Clara:** Lock in Episode Eleven! Sync narrow warehouse roles from SSO and block human reads on raw schemas! Drive Dynamic Column Masking straight from dbt PII tags so every user's badge governs every cell live! Next up in Episode Twelve: Data Observability, Column Lineage, and Executive Freshness SLAs!

**Sam:** Grab our 4-Role Warehouse RBAC Matrix and dbt PII Tag starter YAML inside the Episode Eleven study guide!
