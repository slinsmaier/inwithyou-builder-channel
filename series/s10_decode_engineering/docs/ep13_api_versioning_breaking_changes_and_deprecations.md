# S10 Ep 13: Why 'Just Rename That Field' Breaks 14 Partner Apps (API Versioning)

> **Series:** Decode Engineering: Executive Tech Fluency (Season 1 · Bridging Business & Engineering)  
> **Mental Model:** Changing Highway Exit Numbers While Semi-Trucks Are En Route  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

Marketing rebrands 'Customer Tier' to 'Account Plan' and asks Engineering to rename `customer_tier` in the JSON API before Friday's launch. Two hours after deploy, fourteen enterprise customers' billing exports and your own mobile app crash simultaneously. Clara explains backward compatibility, additive changes vs. breaking changes, and the 90-day sunset playbook that keeps partner ecosystems unbroken.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Renaming, deleting, or changing the data type of an existing API JSON field or webhook payload in place because the team only checked its own web frontend.
- **Production Rule:** Treat every live API contract as immutable for existing callers: make additive changes only (return both old and new fields during transition), version breaking structural shifts explicitly (`/v1/` to `/v2/`), track live caller telemetry, and enforce a documented 90-day sunset window before removal.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our proposed API schema update for breaking changes (renamed keys, deleted fields, changed types, stricter required inputs, altered enum values). Rewrite the rollout as a backward-compatible additive migration with `/v1` compatibility and a sunset tracking plan.
```

### Architecture / InfoSec Review Question

> Does this API or webhook update preserve 100% backward compatibility for existing mobile builds, ERP jobs, and partner clients, and how are we measuring remaining v1 traffic before sunset?

### Drop-In `AGENTS.md` Rule

- **S10-13:** Never rename, delete, or change the type of a live API or webhook field in place. Ship additive fields first, isolate structural breaks behind explicit `/v2/` versions, and sunset old contracts only after telemetry confirms zero active callers.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Five-Minute Marketing Rename That Broke 14 Customers

**Clara:** Welcome to Episode Thirteen of Decode Engineering! Today we decode why engineers look terrified whenever someone casually asks, hey, can we just rename that one field in the API before Friday?

**Sam:** This happens after almost every corporate rebrand! Marketing updates the product label from Customer Tier to Account Plan. Someone asks Engineering to change `customer_tier` to `account_plan` in the API response so everything stays tidy. Two hours after deploy, your iOS app crashes and fourteen enterprise customers' nightly ERP scripts fail!

**Clara:** Picture our mental model: Changing Highway Exit Numbers While Semi-Trucks Are En Route. You do not control every truck on the interstate! Customers have older iPhone builds, Zapier flows, PowerBI scripts, and Workday connectors hardcoded to take Exit 42. If you swap the sign to Exit 88 overnight, every truck misses its turn!

### Act 2: What Counts as a Safe Change vs. a Breaking Change

**Clara:** Every product and ops leader should memorize the four silent API breakers! Breaker One: renaming ANY existing JSON key. Breaker Two: deleting a field or endpoint. Breaker Three: changing a data type, like turning a plain number `50` into a text string `"50.00"`. Breaker Four: making an optional input suddenly required!

**Sam:** And what IS completely safe to ship on a Tuesday afternoon without waking up partners? Additive changes! Adding a brand-new optional field alongside the old one, or adding a brand-new endpoint, while leaving every existing key untouched.

**Clara:** Remember this easy trick for rebrands too: your frontend UI text is completely decoupled from your backend API keys! You can change the screen label to Account Plan in ten minutes while leaving `customer_tier` rock-solid in the API forever.

### Act 3: Dual-Publishing and Explicit /v1 to /v2 Versioning

**Sam:** Okay, but what if our old Version One API design is genuinely broken and we truly need a cleaner Version Two contract? How do top platforms move partners safely?

**Clara:** Run the four-step highway transition! Step One: open the new lane beside the old one by launching `/v2/` or sending BOTH `customer_tier` and `account_plan` side by side. Step Two: publish a clear Sunset Date ninety days to six months out, depending on customer tier. Step Three: log which exact API keys still call `/v1/` every week and proactively email those specific accounts with copy-paste migration examples. Step Four: close `/v1/` only when telemetry drops near zero!

**Sam:** Look how respectful that telemetry check is! Instead of discovering your biggest enterprise client broke on Sunset Day, Account Managers reach out thirty days early with an exact list of the three endpoints that client still hits.

### Act 4: Internal Apps Break Too (Webhooks, BI & Mobile)

**Clara:** Do not assume this only matters for external public APIs! Even inside one company, your own mobile app users sit on versions from three months ago. Your finance team has a Snowflake pipeline parsing JSON fields at midnight, and Ops built six Workato recipes reading your webhook payload!

**Sam:** Coding agents love to 'clean up' messy old field names during a refactor because the agent only reads the current repo! If your prompt does not explicitly lock existing API field names, an AI refactor can quietly break five downstream warehouse tables in one pull request.

### Act 5: Rename in Place vs. Additive Sunset Discipline

**Sam:** An API is not internal scratch paper. It is a live commercial promise to every customer script, mobile phone, and BI dashboard wired to your company!

**Clara:** Ask Engineering to run automated OpenAPI contract diff checks in CI! If any pull request accidentally deletes or retypes a live field, CI blocks the merge automatically before a single truck misses Exit 42.

### Act 6: Keep Old Exits Open Until Every Truck Moves Over

**Sam:** Change screen labels freely, keep API changes strictly additive, isolate real breaks in Version Two, and retire Version One only when caller telemetry hits zero!

**Clara:** Grab our Episode Thirteen Breaking-Change Audit Checklist in the guide. Next in Episode Fourteen, we dissect the SaaS Customization Trap, when innocent low-code workflows silently turn into unmaintainable corporate spaghetti!
