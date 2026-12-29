# Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue

**Mental Model:** The Armored Postal Network & Customs Slips

| Ep | Lesson Guide | Phase | Review Board Check |
| :---: | :--- | :--- | :--- |
| `01` | [Why Enterprise Integrations Break Silently At 2 AM](docs/ep01_why_enterprise_integrations_break.md) | Phase 1 · Postal Protocols & Auth Contracts | If the downstream ERP returns HTTP 503 for twenty minutes at 2 AM, where do failed deal records sit and how does Ops know they were recovered? |
| `02` | [REST, GraphQL, SOAP & Bulk APIs in Plain English](docs/ep02_rest_graphql_and_soap_plain_english.md) | Phase 1 · Postal Protocols & Auth Contracts | How many vendor API calls per day will this integration consume against our shared corporate Salesforce or ERP quota, and why did you choose this API style? |
| `03` | [API Keys, OAuth Apps & Dedicated Service Accounts](docs/ep03_api_keys_oauth_and_service_accounts.md) | Phase 1 · Postal Protocols & Auth Contracts | If the builder who created this integration leaves the company tomorrow, will the integration keep running safely, and what is the maximum blast radius if its API token leaks? |
| `04` | [Rate Limits, HTTP 429 & Exponential Backoff With Jitter](docs/ep04_rate_limits_429_and_backoff.md) | Phase 1 · Postal Protocols & Auth Contracts | What happens in your integration when Slack or HubSpot returns HTTP 429 Too Many Requests during a large campaign sync? |
| `05` | [Pagination, Cursor Tokens & Why Page 2 Drops Records](docs/ep05_pagination_cursors_and_missing_rows.md) | Phase 1 · Postal Protocols & Auth Contracts | If our CRM grows from 90 accounts to 4,500 accounts and sales reps add records while your sync runs, prove your pipeline neither truncates nor skips rows. |
| `06` | [Webhooks vs. Polling: Choosing Push, Pull, Or Both](docs/ep06_webhooks_vs_polling_architecture.md) | Phase 1 · Postal Protocols & Auth Contracts | If our webhook endpoint goes offline during a deploy or network blip and the vendor gives up retrying, how does our system discover and heal missed billing or CRM events? |
