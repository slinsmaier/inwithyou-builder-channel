# S15 Ep 11: Capstone Ch 11: NetSuite Invoice Sync, Idempotency Locks & Deterministic Variance Math

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 2 · Core Data Vault, Security, Async Workers & dbt)  
> **Mental Model:** Automated Bank Clearinghouse Checking Exact Ink Ledger Stamps Before Releasing A Single Dollar  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

Every night, NetSuite sends hundreds of supplier invoice lines into Meridian's Spend Hub. Clara and Sam build a rock-solid, zero-LLM deterministic engine with webhook signature checks, database Idempotency-Keys, integer-cent variance math, and automatic hard holds on bank-account swaps.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Feeding raw ERP invoices straight to an LLM asking 'Is this vendor overcharging us?' while skipping webhook HMAC verification and `Idempotency-Key` deduplication.
- **Production Rule:** Verify inbound NetSuite webhooks via raw-body HMAC signatures plus timestamp replay windows, enforce database `UNIQUE` `external_invoice_id` and `Idempotency-Key` constraints, run 100% deterministic Python integer-cent arithmetic against confirmed `rate_card_items` inside ACID transactions, and trigger automatic dual-control hard holds on any vendor bank-routing mismatch.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Build Meridian Global's deterministic NetSuite Invoice Reconciliation module (`invoices/reconcile.py`): verify HMAC webhook signatures and reject replays older than 5 minutes, deduplicate inbound events via a Postgres `UNIQUE` `event_id` table, compare invoice lines against confirmed `rate_card_items` in integer cents (zero LLM calls), flag >1% variances atomically, and hard-hold any bank IBAN mismatch.
```

### Architecture / InfoSec Review Question

> If NetSuite retries the exact same webhook 5 times during a network hiccup, or an attacker spoofs an invoice with a changed bank IBAN, what guarantees zero duplicate alerts and an instant payout freeze?

### Drop-In `AGENTS.md` Rule

- **S15-11:** Keep invoice arithmetic, ERP deduplication, webhook HMAC verification, and bank-change fraud holds 100% deterministic in code and SQL with database `UNIQUE` idempotency keys and zero LLM involvement.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Invariant One In Action: Deterministic Code Owns Math, Cron & Fraud Holds

**Clara:** Welcome to Chapter Eleven! Watch where most corporate AI teams burn budget and destroy CFO trust! They dump nightly NetSuite invoices straight into an LLM prompt asking 'Hey AI, did this supplier overcharge us?' The model rounds decimals differently every Tuesday, hallucinates discounts, and costs thousands in tokens!

**Sam:** Hold this mental model: An Automated Bank Clearinghouse Checking Exact Stamped Ledgers With Zero Guesswork! Remember our Universal Invariant One: LLMs help draft messy contract PDFs once; deterministic Python and SQL own EVERY SINGLE nightly invoice calculation!

### Act 2: Inbound Webhook & Sync Armor: HMAC Signatures + Replay Window + Event Dedup

**Sam:** First, armor our NetSuite invoice ingestion route! Never trust unsigned webhook JSON! Check One: verify the cryptographic HMAC signature over the raw request bytes using constant-time `compare_digest`. Check Two: reject any timestamp older than five minutes to kill replay attacks!

**Clara:** Check Three: handle shaky network retries! Enterprise ERPs routinely deliver the exact same invoice webhook three times during outages. We insert every `external_event_id` into a Postgres table with a strict `UNIQUE` constraint! Duplicate deliveries hit a clean no-op `200 OK`, guaranteeing zero duplicate variance alerts and zero double-counted savings!

### Act 3: Exact Integer-Cent Variance Math Inside One ACID Transaction

**Clara:** Now watch four lines of crystal-clear Python arithmetic catch Meridian's 1.4-million-dollar billing leak! For every incoming NetSuite line item, deterministic SQL joins the matching confirmed `rate_card_item` by vendor, SKU, and active date range. Python multiplies quantity times `unit_price_cents` in pure integers, compares against `billed_cents`, and flags any overcharge exceeding one percent!

**Sam:** Everything executes inside ONE Postgres `BEGIN/COMMIT` ACID transaction with zero Slack or email HTTP calls held inside open locks! Once Postgres commits, our async worker pings Finance AP with the exact dollar overcharge and highlighted contract PDF page number! Finance AP never wastes an afternoon hunting through folders just to verify one billed pallet fee!

### Act 4: Automatic Bank-Swap Fraud Hard Holds & Double-Tap Button Idempotency

**Sam:** Remember Threat Two from Chapter Four: business email compromise attackers slipping a fake bank IBAN onto a real vendor's invoice! Our deterministic engine compares the invoice's bank routing hash against Meridian's locked NetSuite master vendor table. ANY mismatch fires an immediate `BANK_MISMATCH_HOLD` blocking approval until Finance verifies by phone!

**Clara:** And when Finance AP clicks 'Open Supplier Dispute,' the browser sends a unique `Idempotency-Key` header enforced by a Postgres `UNIQUE` index plus `SELECT FOR UPDATE` row locking! Double-tapping on airport Wi-Fi creates ONE dispute, NEVER two! Every retry receives the exact original dispute receipt cleanly!

### Act 5: 100% Offline Deterministic Unit Tests Catching Every Edge Case

**Clara:** Because zero LLMs sit inside reconciliation, our pytest suite tests fifty tricky accounting edges offline in under two seconds! Multi-currency mismatches, expired contract dates, exact one-percent rounding boundaries, five-time duplicate webhook storms, and spoofed bank IBANs all pass with 100 percent mathematical repeatability!

**Sam:** Total AI token cost to reconcile ten thousand supplier invoice lines every month: ZERO dollars and ZERO cents! Deterministic math runs in milliseconds, scales linearly to millions of lines, and passes every external accounting audit without debate!

### Act 6: Chapter 11 Locked: Signed Webhooks, Idempotency & 100% Exact Cent Math

**Clara:** Chapter Eleven is locked! Signed webhooks, database idempotency keys, exact integer-cent math, and bank-swap fraud holds now guard Meridian's money deterministically! Next up in Chapter Twelve, closing Phase Two: building Meridian's `dbt` Bronze/Silver/Gold pipeline and Certified Semantic Layer so the CFO and AI Copilots report one exact savings number!

**Sam:** Grab `reconcile. py` and our 50-case offline pytest suite inside the Chapter Eleven study guide! See you in Chapter Twelve!
