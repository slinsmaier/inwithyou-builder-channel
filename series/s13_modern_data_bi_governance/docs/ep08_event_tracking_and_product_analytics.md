# S13 Ep 08: Clean Product Event Tracking & Schemas (Stop Breaking Funnels)

> **Series:** Modern Data Platforms, dbt, Warehouses & BI Governance (Phase 3 · Time Travel, Events & Operational Analytics)  
> **Mental Model:** Airport Baggage Barcode Standard Every Airline Reads Identically  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

iOS logs `Checkout_Done`, web logs `clicked_buy_btn_2`, and Android logs `purchase`, turning a simple conversion funnel into a two-week archaeology dig. Clara and Sam teach the Object-Action naming grammar, server-side key events, and automated tracking plans.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Letting engineers and AI coding assistants invent ad-hoc frontend event strings per feature (`btnClickNew`, `submit_form_3`) and relying solely on browser pixels (blocked by 30% of ad blockers) for revenue events.
- **Production Rule:** Maintain a single versioned Tracking Plan using strict `object_action` past-tense naming (`invoice_approved`, `report_exported`), emit critical revenue/milestone events from the backend server (immune to ad blockers), include `user_id` + `org_id` + `event_id` for deduplication, and validate event payloads in CI.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Create a clean product Tracking Plan for our new app: define 10 core events in strict lowercase `object_action` past tense with typed JSON property schemas, fire business-critical events from our backend API rather than browser JS, include `event_id` for dedupe, and scrub all raw PII from event properties.
```

### Architecture / InfoSec Review Question

> Are raw customer emails, SSNs, or free-text support messages accidentally leaking into third-party analytics tools like Amplitude or PostHog via auto-capture clicks?

### Drop-In `AGENTS.md` Rule

- **S13-08:** Standardize telemetry on a versioned `object_action` Tracking Plan, emit revenue and lifecycle milestones strictly from backend servers with deduplication IDs, and strip raw PII from all analytics payloads.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Funnel Archaeology Tax: 3 Platforms, 3 Event Names, 0 Answers

**Clara:** Welcome to Episode Eight! Ask any Product Manager why funnel conversion took two weeks to measure. On web, an engineer logged `buy_btn_clicked`. On iOS, another logged `CheckoutComplete`. On Android, an AI coding tool invented `purchase_v2_final`! Three apps, three totally incompatible strings for the exact same customer action!

**Sam:** Hold this mental model: An Airport Baggage Barcode Standard Every Airline Scanner Reads Identically! You do not let every gate agent scribble custom abbreviations on luggage tags! Clean product telemetry runs on one shared grammar and a one-page Tracking Plan!

### Act 2: One Universal Grammar: Lowercase `object_action` Past Tense

**Clara:** Lock one simple grammar across every repo and `AGENTS. md` file: lowercase snake-case `object_action` in past tense! Never name events after UI buttons like `clicked_green_save` because the button turns blue next sprint! Name the durable business fact: `invoice_approved`, `report_exported`, `seat_invited`! Put details like `channel`, `plan_tier`, and `amount_cents` cleanly inside structured event properties!

**Sam:** Resist tracking every mouse hover! Start every corporate app with ten to fifteen core lifecycle events covering sign-in, activation, core value action, errors, and exports! Focused tracking plans stay clean for years! Pair every event with one plain-English sentence explaining what user action fires it so PMs, analysts, and engineers share one mental dictionary!

### Act 3: Client-Side Pixels vs. Server-Side Truth (Beat Ad Blockers By 30%)

**Sam:** Watch out for a sneaky gap! Corporate browsers and privacy extensions block up to thirty percent of client-side analytics pixels! If you fire `order_completed` from browser JavaScript, thirty percent of your real enterprise conversions simply vanish from Amplitude or PostHog!

**Clara:** Split cleanly! Use browser events strictly for UI navigation and onboarding drop-offs! Fire every critical business milestone straight from your backend server right after Postgres commits! Include sign-up, approval, payment, and cancellation, each carrying a unique `event_id` so retries never double-count!

### Act 4: The Auto-Capture Privacy Trap: Stopping PII Leaks Into Analytics SaaS

**Clara:** One massive InfoSec warning! Many analytics SDKs ship with DOM autocapture turned on by default, grabbing text labels and form values off every clicked element! Suddenly patient names, salary figures, or confidential deal titles stream straight into a marketing tool! Disable raw text capture, strip emails from properties, and send opaque `user_id` and `org_id` tokens only!

**Sam:** Using opaque IDs makes GDPR Right-To-Delete requests ten times simpler too, because zero raw customer PII ever left your primary database! Keep a short allowlist of approved properties inside your analytics SDK wrapper so stray sensitive fields get dropped automatically!

### Act 5: Enforcing Your Tracking Plan In CI Before Broken Events Ship

**Sam:** Never let engineers type raw string event names scattered across fifty files! Define your Tracking Plan in one JSON or YAML spec and generate typed helper functions like `trackInvoiceApproved({ amountCents, orgId })`! Now typos fail at compile time before a single Pull Request merges!

**Clara:** And sync that exact clean event stream straight into your cloud warehouse so Product activation joins effortlessly with Stripe revenue and Salesforce renewals inside dbt! Run a weekly automated check flagging any event payload with unexpected free-text strings or email patterns! Catching one leaky form field early protects customer privacy and keeps your legal team calm!

### Act 6: Takeaway: Object-Action Grammar, Server Truth, Zero PII

**Clara:** Lock in Episode Eight! Enforce one `object_action` barcode standard in Git, fire revenue milestones from backend servers with dedupe IDs, and strip raw PII before anything leaves your app! Next up in Episode Nine: Reverse ETL. pushing certified warehouse insights safely back into Salesforce, HubSpot, and Slack!

**Sam:** Grab our starter 15-Event Corporate Tracking Plan template inside the Episode Eight study guide!
