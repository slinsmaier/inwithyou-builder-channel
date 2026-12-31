# S11 Ep 12: The Daylight Saving Time Bug That Double-Billed Europe and Skipped APAC

> **Series:** Outage Autopsies: Corporate Software & AI Meltdowns (Season 2 · Clocks, Money & Silent Math Bugs)  
> **Mental Model:** NTSB Black-Box Investigation of Air Traffic Towers Running on Local Wristwatches Instead of Zulu Time  
> **Target Runtime:** ~5.0 min

---

## 1. The Workplace Incident

Twice every year when clocks spring forward or fall back, a global subscription billing scheduler running on server local time runs its 2:15 AM job TWICE in autumn (double-charging European renewals) and SKIPS it completely in spring (missing APAC invoices). Meanwhile, floating-point math drops pennies on split allocations so the ledger never balances to zero. Clara and Sam lock down UTC `TIMESTAMPTZ`, IANA timezones, and `BIGINT` cents.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Storing local server timestamps without timezones, scheduling cron billing jobs during local DST transition hours, and storing currency amounts as binary `FLOAT`/`DOUBLE` numbers.
- **Production Rule:** Store every backend timestamp strictly in UTC (`TIMESTAMPTZ`), run all schedulers on UTC with explicit IANA timezone names (`America/Los_Angeles`) only for display or local calendar dates (`DATE`), store all currency as exact integer minor units (`BIGINT` cents + ISO currency code), and unit-test spring-forward, fall-back, and Feb 29 dates.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our schema, cron jobs, and billing math for timezone, DST, and floating-point bugs. Convert timestamps to UTC `TIMESTAMPTZ`, separate calendar `DATE` from instants, convert money columns to `BIGINT` cents plus `currency_code`, and add unit tests for DST spring-forward, fall-back, and leap-day renewals.
```

### Architecture / InfoSec Review Question

> Does every backend timestamp and billing job run strictly on UTC, are all currency fields stored as integer cents (`BIGINT`) instead of floats, and have we tested DST and leap-year edge cases?

### Drop-In `AGENTS.md` Rule

- **S11-12:** Store all instants in UTC (`TIMESTAMPTZ`), run cron schedules in UTC with idempotent run keys, store money strictly as integer cents (`BIGINT`) plus currency code (never `FLOAT`), and test DST spring-forward, fall-back, and Feb 29 boundaries in CI.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Black Box 02:15 AM: Clocks Fall Back and Invoices Fire Twice

**Clara:** Welcome to Autopsy Twelve! Today we open the black box on two tiny, boring technical choices that silently break corporate finance twice every single year: Local Timezones and Floating-Point Money!

**Sam:** Black-box timestamp: two fifteen AM on Autumn Fall-Back Sunday! The billing team scheduled nightly renewal invoices for two fifteen AM local server time because traffic is quiet then. When the clock hits two AM, it jumps BACK to one AM! At two fifteen AM the SECOND time, the cron job fires AGAIN and double-bills six hundred European accounts!

**Clara:** And six months earlier on Spring-Forward Sunday, two fifteen AM literally NEVER HAPPENED! The clock jumped straight from one fifty-nine to three AM, silently skipping every single renewal scheduled for that window!

### Act 2: The Mental Model: Aviation Runs on Zulu Time, Never Local Watches

**Clara:** Picture our mental model: Global Air Traffic Control Never Schedules Flights on Local Wristwatches! Every pilot, tower, and flight computer on Earth runs on ONE universal clock: UTC, also called Zulu Time! UTC has ZERO Daylight Saving jumps, ZERO duplicate two AM hours, and ZERO missing hours! You ONLY convert UTC into Tokyo or New York local time at the very last millisecond on the user's screen!

**Sam:** And remember one subtle distinction Finance loves! An audit event timestamp like 'approved at 14:22:09 UTC' is an exact instant (`TIMESTAMPTZ`). A contract renewal date like '2027-03-01' is a pure calendar `DATE` with ZERO clock time! Mixing the two makes a March 1 contract accidentally look like February 28 in California!

### Act 3: Forensic Evidence: Naive `TIMESTAMP` + `0.1 + 0.2 = 0.30000000000000004`

**Sam:** While auditing that billing table, forensics caught a second classic AI shortcut right next to it: storing dollar amounts as `FLOAT`! In binary computer math, `0.10 + 0.20` equals `0.30000000000000004`! Across ten thousand split enterprise invoices, rounding errors leaked four dollars and seventeen cents every month, causing automated accounting reconciliation to fail every single close!

**Clara:** Bank vaults NEVER store money as floating-point decimals! Store every dollar amount as an exact `BIGINT` integer in minor units (cents!), paired with an explicit three-letter `currency_code` like `USD` or `EUR`! `10 + 20` cents ALWAYS equals exactly `30` cents!

### Act 4: The 4-Rule Global Clock & Money Standard

**Clara:** Lock all four standards into your `AGENTS. md` before writing a single billing or scheduling feature! Standard One: every server, container, cron schedule, and Postgres timestamp column uses UTC (`TIMESTAMPTZ`) strictly! Standard Two: store human calendar dates like invoice due dates as pure SQL `DATE` plus the customer's IANA timezone string (like `Europe/Berlin`, never a fixed offset like `-08:00`)!

**Sam:** Standard Three: store every money column as `BIGINT` cents with explicit currency and deterministic penny-allocation rounding! Standard Four: stamp every scheduled billing run with a unique `UNIQUE(account_id, billing_period)` key in Postgres! Even if a scheduler accidentally triggers twice on any day of the year, Postgres blocks the duplicate invoice cold!

### Act 5: The 4 Calendar Torture Tests Every Finance App Must Pass

**Sam:** Drop four tiny offline torture tests into CI! Test One: Spring-Forward missing hour. Test Two: Fall-Back repeated hour. Test Three: monthly renewal signed on January thirty-first rolling smoothly onto February twenty-eighth or leap-year twenty-ninth! Test Four: split one hundred dollars three ways! Allocate thirty-three thirty-four plus two shares of thirty-three thirty-three so the sum equals EXACTLY one hundred dollars and zero cents.

**Clara:** All four tests run offline in ten milliseconds and protect your company's finance ledger for the next decade.

### Act 6: Local Clocks & Floats vs. Zulu Time & Integer Cents

**Sam:** Choosing `TIMESTAMPTZ` and `BIGINT` cents on Day One takes literally the same typing speed as picking broken `TIMESTAMP` and `FLOAT`! Retrofitting a live global ledger two years later takes three months!

**Clara:** Run your backend on Zulu time and count every dollar in exact integer cents, just like planes and central banks.

### Act 7: Autopsy Closed: UTC Backends, Integer Cents, Calendar Tests

**Sam:** Store UTC `TIMESTAMPTZ`, keep contract dates as pure `DATE`, count money strictly in `BIGINT` cents, enforce unique billing period keys, and test DST plus leap days in CI!

**Clara:** Grab our Case 12 Time & Money Torture-Test Checklist in the guide. Next in Autopsy Thirteen, we open the black box on a Dead-Letter Queue nobody monitored for nineteen days, quietly hiding three hundred forty thousand dollars of uninvoiced customer orders!
