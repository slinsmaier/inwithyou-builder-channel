# S05 Ep 17: Testing External Integrations Safely Without Touching Prod

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 3 · Legacy Bridges, iPaaS & Governance)  
> **Mental Model:** The Flight Simulator Before Flying Real Passengers  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A builder tests a new billing webhook locally using a copied production Stripe and SendGrid key inside .env, accidentally emailing 320 real enterprise customers 'TEST TEST IGNORE' invoices during lunch.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders copy production API keys into local .env files to test faster, leaving zero automated failure tests (429/500/timeout) and risking sending real invoices or Slack blasts to live customers.
- **Production Rule:** Test external integrations across three safe layers: fast CI unit tests using recorded vendor JSON fixtures simulating 200, 429, 500, and timeout errors; dedicated vendor Sandboxes on Staging; and hard code startup guards that crash immediately if non-prod detects live production credentials.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Set up safe three-layer integration testing: (1) add startup environment assertions rejecting live prod keys (e.g. sk_live_) outside production, (2) create sanitized recorded JSON fixtures for our adapter tests covering 200 OK, 429 Retry-After, 503 outage, malformed JSON, and duplicate webhook replay, and (3) point staging email/Slack adapters at safe allowlisted sink addresses.
```

### Architecture / InfoSec Review Question

> Prove that running your automated test suite or testing in Staging can NEVER accidentally charge a real card, email a real client, or write into Production ERP.

### Drop-In `AGENTS.md` Rule

- **S05-17:** Never use production API keys in local or staging environments; enforce startup key-prefix guards, sink all non-prod outbound emails/alerts to safe internal mailboxes, and run CI tests against recorded fixtures simulating 429, 5xx, timeout, and duplicate events.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Lunchtime Test That Emailed 'TEST IGNORE' To 320 Real Clients

**Sam:** Every veteran operations team has a story like this! A builder wanted to test an invoice reminder sync quickly over lunch. The sandbox key threw a setup error, so he thought: 'I will borrow the production SendGrid key in my local .env file just for five minutes!' One typo in the WHERE filter later, three hundred twenty real enterprise CFOs received an email saying 'TEST TEST IGNORE, $0.01 PAST DUE!'

**Clara:** Pilots NEVER practice engine-failure drills on a full passenger jet! They fly a simulator first, then test on an empty runway, with bright red physical interlocks blocking live weapons or passenger doors. Testing corporate integrations works the exact same way across three clean layers.

### Act 2: Layer 1: Recorded JSON Fixtures In CI (Testing Chaos In 2 Seconds)

**Clara:** Layer one runs inside CI on every pull request with ZERO live internet calls: sanitized Recorded JSON Fixtures! Save real example responses from Salesforce, Stripe, and NetSuite (scrubbed of real PII) inside tests/fixtures. Then let your test suite replay five exact scenarios in under two seconds!

**Sam:** Think how cool this is! You cannot politely ask NetSuite's live sandbox to return HTTP 429 or drop a TCP socket mid-response on command. Inside your local fixture simulator, you test all five in two seconds. Happy path 200, HTTP 429 with Retry-After, HTTP 503 outage triggering backoff, renamed missing field triggering DLQ, and duplicate webhook verifying idempotency!

### Act 3: Layers 2 & 3: Dedicated Sandboxes & Hard Anti-Prod Startup Locks

**Sam:** Once CI fixtures pass, Layer two runs end-to-end against real vendor Sandboxes on Staging so we verify authentic OAuth and real custom fields. Now add Layer three: how do we make that lunchtime 'TEST IGNORE' email blunder physically impossible?

**Clara:** Write two five-line startup interlocks straight into your config loader! Interlock one: if APP_ENV is not production AND any secret starts with a live prefix like sk_live_ or points at a production ERP hostname. Crash on boot with a loud error! Interlock two: outside production, route EVERY outbound email and Slack webhook through a hard email allowlist or safe test sink like staging-sink@company.com so real customer emails can NEVER leave Staging!

**Sam:** And when building webhook handlers locally on your laptop, use official developer tools like Stripe CLI test mode! It forwards authentic signed test-mode webhooks cleanly into localhost so you verify real HMAC signatures before deploying to Staging, with zero live cards ever touched.

### Act 4: AI Default Trap vs. Three-Layer Safe Testing

**Sam:** And pair that with our Series Three privacy rule. Seed Sandboxes strictly with fake synthetic companies like Cedar LLC and Oak Corp, never copied production customer dumps carrying real Social Security numbers or live client addresses.

**Clara:** Offline fixture tests run fast, never flake when a vendor sandbox goes down for maintenance. And give InfoSec concrete proof that your retry, signature, and DLQ code truly works.

**Sam:** Notice the huge speed bonus! When your CI flight simulator tests every 429, 503. And duplicate webhook offline in two seconds, you can upgrade libraries and refactor adapters every month with zero fear of breaking Finance!

**Clara:** And ask IT to verify your Staging email sink once a quarter. One simple allowlist rule blocking any non-company domain outside Production protects your brand reputation from accidental test blasts forever.

### Act 5: Practice Emergencies In The Simulator First

**Sam:** Crash non-prod on live keys, redirect non-prod emails to a safe sink, and test every 429, 503, and duplicate webhook offline with recorded fixtures!

**Clara:** Ready to pull every rule from all seventeen episodes onto ONE single pre-launch page? Let us wrap Series Five in Episode Eighteen: The Enterprise Integration Contract Checklist!
