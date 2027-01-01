# S12 Ep 09: Blueprint 25: Pay-Per-Call x402 Market & Patent Research Agent

> **Series:** Build It Right S2: Agentic & Vertical AI Apps (Season 2 · Agent Economics & Metered APIs)  
> **Mental Model:** Prepaid Corporate Toll Transponder With a Hard Daily Spending Ceiling  
> **Target Runtime:** ~7.2 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Strategy and IP teams pay $180,000 a year for six rigid market-data subscriptions they barely open twice a month. Inspired by Shubham Saboo's awesome-llm-apps (`ai_x402_paying_agent`), Clara and Sam build a pay-per-call HTTP 402 research agent backed by strict testnet mocks, deterministic spend caps, and Finance-ready ledger receipts.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Handing an autonomous research agent a funded production wallet or corporate credit card with no per-call price check, no vendor allowlist, and no offline mock seller for CI testing.
- **Production Rule:** Wrap HTTP 402 payment negotiation inside a deterministic Treasury Policy Gate enforcing a vendor domain allowlist, max cents per request, rolling daily wallet cap, Base Sepolia testnet + local `seller.py` CI test suite, and immutable Postgres receipt logging.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design our pay-per-call Market Research Agent modeled on `ai_x402_paying_agent` in Shubhamsaboo/awesome-llm-apps: (1) handle HTTP 402 quotes inside a deterministic Treasury Gate checking domain allowlist, max $0.25/call, and $25/day cap before signing, (2) ship a local mock `seller.py` and Base Sepolia testnet config for zero-cost offline tests, and (3) record every receipt hash and cost-center tag in Postgres.
```

### Architecture / InfoSec Review Question

> If a malicious external data endpoint suddenly quotes $500 for one patent lookup or loops retries fifty times, what deterministic code outside the LLM blocks the payment signature before a single cent leaves our wallet?

### Drop-In `AGENTS.md` Rule

- **S12-09:** Treat autonomous x402 agent payments like corporate procurement cards: keep private keys strictly server-side, enforce vendor allowlists plus per-call and daily caps in deterministic code, develop against local mocks and testnets, and log every signed receipt.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [ai_x402_paying_agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/starter_ai_agents/ai_x402_paying_agent) — HTTP 402 Payment Required negotiation via x402 USDC facilitator, Base Sepolia testnet workflow, local mock seller.py, and hard per-session spend caps

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Killing $180K in Idle Seat Subscriptions

**Clara:** Welcome to Episode Nine of Build It Right Season Two! Today we build Blueprint Twenty-Five: a Pay-Per-Call Market and Patent Research Agent using the HTTP 402 protocol! This architecture draws directly from `ai_x402_paying_agent` in Shubham Saboo's open-source `awesome-llm-apps` repository.

**Sam:** Our Corporate Strategy and Patent teams spend 180,000 dollars a year on six niche data subscriptions! Most seats get opened twice a quarter before a board meeting! Now data providers are exposing metered HTTP 402 endpoints at five cents per patent filing! Strategy wants an AI research agent that buys only the exact filings it needs.

**Clara:** Picture our mental model: A Prepaid Corporate Highway Toll Transponder With a Hard Daily Spending Ceiling! You never hand a junior driver your company master bank routing number! You give them a prepaid transponder that only opens approved toll gates and locks shut at twenty-five dollars a day!

### Act 2: How HTTP 402 Negotiation Actually Works Under the Hood

**Sam:** How does the HTTP 402 handshake actually work? Step one: our agent calls a patent endpoint with zero API key! Step two: the server replies with status 402 Payment Required plus a machine-readable quote saying five cents in USDC! Step three: our backend signs that bounded payment through an x402 facilitator! Step four: our server retries the request with the signed receipt header and receives the JSON filing!

**Clara:** Notice where naive tutorials fail corporate Finance reviews! They wire the wallet signing key straight into the LLM tool wrapper! If a compromised endpoint quotes five hundred dollars instead of five cents, or the model retries in a confused loop, an unguarded agent drains the treasury in four seconds flat!

### Act 3: The Deterministic Treasury Policy Gate (Zero LLM Trust)

**Clara:** So our signing wallet lives behind a deterministic Python Treasury Policy Gate that the LLM can NEVER edit! Before signing any 402 quote, plain code verifies four rules! First: is the host on our Legal-approved vendor allowlist? Second: is the quote at or below twenty-five cents? Third: is the user's daily cost-center budget under twenty-five dollars? Fourth: have we already paid for this exact URL hash today?

**Sam:** That fourth rule is pure gold! Every paid response gets saved in our Postgres document cache keyed by vendor URL and filing version! If three analysts ask about the same competitor patent this week, we pay five cents ONCE and serve cached copies for free!

### Act 4: Zero-Cost Offline Testing: Local seller.py + Base Sepolia Testnet

**Sam:** Look at the testing pattern in `ai_x402_paying_agent`! Never develop or run CI tests against live mainnet funds! Run every unit test against a local mock `seller.py` server that simulates normal five-cent quotes, malicious five-hundred-dollar quotes, and timeout retries! Then run staging exclusively on the Base Sepolia testnet using free test tokens!

**Clara:** And before Accounting approves even a tiny fifty-dollar prepaid hot wallet, wire an immutable Postgres spend ledger! Every signed 402 call writes the SSO user ID, department cost center, vendor host, exact amount in cents, and facilitator settlement hash so month-end close reconciles automatically!

### Act 5: Handling Price Spikes & Graceful Fallback Without Crashing

**Sam:** What if a genuine deep legal report legitimately costs forty-five dollars? Our Treasury Gate rejects the auto-pay with `BLOCKED_OVER_CAP`, returns zero signature to the vendor, and shows the analyst a clean confirmation card with the exact quote! One human click approves that single purchase, or the analyst skips it!

**Clara:** And if the user clicks Skip, the research brief explicitly marks that section as 'Unpurchased Source' instead of fabricating guesses from memory! Honest gaps beat invented numbers every single time!

### Act 6: ARB & Finance Sign-Off: 5 Non-Negotiable x402 Controls

**Clara:** Walk into Treasury and InfoSec review with four locked controls! One: a strictly funded prepaid hot wallet holding no more than one week of budget! Two: a code-enforced vendor allowlist! Three: hard per-call and daily caps plus URL response caching! Four: an automated monthly CSV export for Accounting!

**Sam:** With those four walls in place, a 180,000-dollar annual subscription burden drops to a few hundred dollars of verified metered usage! Every cent ties directly to an employee, a project, and a cached document!

### Act 7: Takeaway: Your 30-Second x402 Builder Prompt

**Clara:** Lock in Blueprint Twenty-Five! Let the AI agent propose which research URL to fetch, while deterministic Treasury code owns the allowlist, the price cap, the cache, and the wallet signature! Next up: Blueprint Twenty-Six, building an inline browser-extension policy evaluator that highlights risk without ever touching the user's cursor!

**Sam:** Grab the full `ai_x402_paying_agent` attribution links, schema, and prompt pack inside the Episode Nine study guide! See you in Episode Ten!
