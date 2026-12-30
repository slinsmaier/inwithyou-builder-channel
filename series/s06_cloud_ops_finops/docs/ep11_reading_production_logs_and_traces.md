# S06 Ep 11: Reading Production Logs & Error Traces Without Panic

> **Series:** Cloud Ops, Git, CI/CD, Deployments & FinOps (Phase 2 · Fearless Releases, Monitoring & Recovery)  
> **Mental Model:** Baggage Claim Barcode Tags Across Connecting Flights  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A CFO reports a blank error trying to approve a vendor bill; on-call digs through 400,000 unstructured console.log lines for three hours while accidentally discovering customer emails and auth headers dumped into Datadog.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** AI coding tools drop messy unstructured console.log('error', req.body, user) lines everywhere, making log search impossible during outages and leaking customer emails, SSNs, and Bearer tokens into log tools.
- **Production Rule:** Emit structured JSON logs carrying a unique request trace_id propagated across frontend errors, backend APIs, DB queries, and async workers; centrally scrub all PII, emails, cookies, and Authorization headers before log output; and show the trace_id calmly on UI error screens.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Replace all raw console.log calls with a structured JSON logger: generate and propagate a unique trace_id on every HTTP request and background job, display trace_id subtly on UI error banners so users can paste it in tickets, and configure a centralized redaction list stripping authorization headers, cookies, passwords, emails, and SSNs from every log line.
```

### Architecture / InfoSec Review Question

> When one user hits an unexpected error, how do you trace their exact request across API and worker logs in under a minute while proving zero PII or auth tokens ever land in Datadog or CloudWatch?

### Drop-In `AGENTS.md` Rule

- **S06-11:** Never dump raw request bodies, emails, or auth headers into unstructured console.log calls; emit PII-scrubbed structured JSON logs tagged with a propagated trace_id and display trace_id on user error screens.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Four Hundred Thousand Messy Log Lines & Leaked Passwords In Datadog

**Sam:** Picture Tuesday morning! Our CFO messages you on Slack: 'Hey, I got an error message clicking Approve on a vendor invoice ten minutes ago.' You open cloud logs and stare at four hundred thousand chaotic lines scrolling past: 'Error: failed', 'Trying update', 'undefined is not an object!' Which single line belonged to the CFO?!

**Clara:** Worse yet! Because the AI coding agent pasted console.log('Request failed:', req.headers, req.body) during debugging, your log archive now stores plain-text session cookies, Bearer tokens, and customer emails inside Datadog! InfoSec treats raw PII in logs as a full security incident.

**Clara:** Picture an international airport's Baggage Claim Barcode! The instant your bag hits check-in, one unique tag like trc_8f42a9 gets printed and scanned at security, loading, transfer, and arrival. Paste ONE tag number into the search bar and the exact journey of that single bag lights up in two seconds flat!

### Act 2: Structured JSON Logs + Propagated Trace IDs (90-Second Debugging)

**Sam:** Look how clean debugging becomes with structured JSON logs plus a propagated trace_id! Every incoming HTTP request gets a unique trace_id at the front door. Every backend log line emits clean searchable JSON keys: timestamp, level, trace_id, route, opaque user_id, status_code, and duration_ms! Even better, when an unexpected error happens, the UI banner prints calmly: 'Something went wrong · Reference ID: trc_8f42a9.'

**Clara:** Now when the CFO pastes trc_8f42a9 into Slack. You type trace_id:trc_8f42a9 into your log viewer and see ONLY the five exact steps of her single click across the web API, Postgres. And the async ERP worker in ten seconds flat! You spot 'NetSuite returned 400: Cost Center CC-14 inactive', fix it calmly, and look like a total pro!

### Act 3: Centralized PII & Secret Scrubbing (Never Rely On Human Memory)

**Sam:** We cannot just ask people to 'please remember not to log emails!' How do we make PII-safe logging automatic across the whole codebase?

**Clara:** Ban raw console.log in your CI linter and funnel EVERY log through one shared JSON logger configured with a centralized redaction allowlist! Automatically replace any field named authorization, cookie, password, token, api_key, email, phone, ssn, or bank_account with literal [REDACTED]. And log ONLY opaque internal IDs like user_id: u_4920 instead of human names or emails!

### Act 4: How A Non-Engineer Reads A Scary Error Stack Trace In 30 Seconds

**Sam:** Bonus superpower for non-technical app owners. When you open Sentry or cloud logs and see forty scary red lines of a stack trace, where do your eyes actually go?

**Clara:** Look at strictly TWO lines! First, read the very TOP message line in plain English, like 'ConnectionTimeoutError' or 'PermissionDenied'. Second, skip all thirty-five lines mentioning node_modules or site-packages and scan for the FIRST line showing YOUR OWN folder name, like src/billing/approve.ts line 84! Hand those two lines plus the trace_id to Engineering or your AI tool and root cause jumps right off the screen.

**Sam:** And set clean log retention limits like thirty days hot search plus ninety days cold archive! Keeping raw app logs forever bloats your Datadog bill and creates unnecessary GDPR privacy overhang.

### Act 5: Tag Every Bag, Scrub Every Secret

**Sam:** Structured JSON logs, one trace_id displayed cleanly on error banners, centralized PII redaction, and reading the top line plus your own file line!

**Clara:** Logs tell you what broke. Now what saves the entire company if an accidental script deletes ten thousand live rows at noon? Next in Episode Twelve: Backups, Point-in-Time Recovery, and Disaster Drills!
