# AGENTS.md — Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue Guardrails Pack

Drop these rules into your project's `AGENTS.md`, `CLAUDE.md`, or `.cursorrules` so your coding agent probes you on every Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue risk before writing code.

## Mandatory Pre-Flight Checklist

- [ ] **S05-01 (Why Enterprise Integrations Break Silently At 2 AM):** Never build fire-and-forget cross-system sync scripts; enforce explicit field ownership, schema validation, durable retry plus dead-letter queues, and automated daily count reconciliation.
- [ ] **S05-02 (REST, GraphQL, SOAP & Bulk APIs in Plain English):** Never sync >1,000 enterprise records via single-record REST loops; check vendor daily API quotas first and use Bulk/Batch endpoints for high-volume backfills and nightly syncs.
- [ ] **S05-03 (API Keys, OAuth Apps & Dedicated Service Accounts):** Never authenticate production integrations under a personal employee account or wildcard admin API key; provision dedicated least-privilege service accounts or OAuth Client Credentials stored in a Secrets Manager with rotation.
- [ ] **S05-04 (Rate Limits, HTTP 429 & Exponential Backoff With Jitter):** Never fire unbounded parallel API calls against SaaS vendors; bound outbound concurrency, obey Retry-After headers, apply capped exponential backoff with random jitter on 429/5xx, and never retry non-transient 4xx errors.
- [ ] **S05-05 (Pagination, Cursor Tokens & Why Page 2 Drops Records):** Never assume one API GET returns all records or rely on shifting OFFSET page loops on live feeds; loop vendor cursor tokens to exhaustion, track incremental updated_at watermarks with overlap, and upsert idempotently.
- [ ] **S05-06 (Webhooks vs. Polling: Choosing Push, Pull, Or Both):** Never rely solely on webhooks for financial or compliance state changes; pair instant signature-verified webhooks with a scheduled incremental reconciliation sweep so dropped push events always self-heal.
