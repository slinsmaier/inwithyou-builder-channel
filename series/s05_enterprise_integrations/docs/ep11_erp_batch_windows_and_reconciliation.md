# S05 Ep 11: ERP & Finance Glue (NetSuite, SAP, Workday): Batch Windows & Tie-Outs

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 2 · Reliability, Webhooks & Core Systems)  
> **Mental Model:** The Armored Brinks Truck & Sealed Ledger Close  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

An internal expense app tries to post a backdated March 29 reimbursement into NetSuite on April 5 after Accounting closed March books, throwing a silent period-locked rejection that leaves $18,500 out of balance.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** AI-built tools assume an ERP works like a normal CRUD database where any historical invoice or journal entry can be updated or deleted anytime in real time.
- **Production Rule:** Design ERP bridges around three accounting laws: respect closed fiscal periods (post late items into the open period or use reversing entries, never mutate closed history), prefer scheduled audited batch exports over fragile real-time chatty writes, and generate an automated penny-for-penny control-total tie-out report on every batch.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before integrating with NetSuite, SAP, or Workday: define how we handle locked accounting periods without dropping late expenses, implement immutable reversing entries instead of mutating posted journal rows, group exports into idempotent numbered batches with row counts and BIGINT cent control totals, and emit a daily Finance tie-out report.
```

### Architecture / InfoSec Review Question

> What happens when a manager approves a March expense on April 6 after Finance locked the March accounting period, and how does Finance verify every cent synced cleanly?

### Drop-In `AGENTS.md` Rule

- **S05-11:** Never mutate or delete posted ERP records or assume closed fiscal periods accept backdated writes; use immutable reversing entries, idempotent numbered batches, and automated count-plus-cent reconciliation tie-outs.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The April 5 Rejection: Why ERPs Hate Backdated Edits

**Sam:** Our internal expense app worked smoothly all through March. Then on April fifth, three managers finally approved eighteen thousand five hundred dollars of late March travel receipts. Our app tried posting them into NetSuite dated March twenty-ninth, and NetSuite slammed the door shut with 'Accounting Period Closed!'

**Clara:** Welcome inside the Finance Vault! Unlike Slack or Jira, an Enterprise Resource Planning system like NetSuite, SAP, or Workday is a legally audited general ledger. Once Controllers sign off on March books, March is sealed in wax. No script on earth may sneak backdated edits or DELETE commands into closed books!

### Act 2: Law 1 & Law 2: Never Mutate Posted Entries & Respect Open Periods

**Clara:** Law one: NEVER update or delete a record once it posts to the ERP! If an employee accidentally coded a five-hundred-dollar hotel under Software instead of Travel. Accounting software records a minus-five-hundred reversing entry and a new plus-five-hundred entry. History stays immutable.

**Sam:** And Law two for those late March receipts approved in April: separate the transaction_date, March twenty-ninth, from the posting_date, April fifth! Our app preserves the true receipt date for tax audits while stamping the current open fiscal period so NetSuite accepts it smoothly without manual repair.

### Act 3: Law 3: Numbered Batches & Penny-For-Penny Control Totals

**Sam:** Builders often assume pushing every single expense into SAP or NetSuite in real time is fancier and better. Why do Finance Controllers almost always prefer numbered daily or weekly batches instead?

**Clara:** Think about auditing an Armored Brinks Truck! Instead of two thousand scattered individual journal entries trickling into NetSuite all day. You group approved claims into ONE immutable batch like EXP-2026-04-05 containing exact row count forty-two. And exact control total eighteen thousand five hundred twelve dollars and forty cents. After import, your tie-out script queries NetSuite for batch EXP-2026-04-05. And confirms row count forty-two and penny-exact total match before emailing Finance a green confirmation slip!

**Sam:** Plus if one single employee picked an inactive GL account or invalid cost center. Your pre-export validator catches it BEFORE the batch hits NetSuite and routes only that claim back to Finance Ops for quick cleanup!

### Act 4: AI Default Trap vs. Controller-Grade ERP Bridge

**Clara:** Watch one more practical ERP detail: NetSuite and SAP strictly limit concurrent API sessions, often five to fifteen simultaneous connections across the whole enterprise. And run overnight payroll or close windows. Scheduling your batch export outside payroll close keeps Finance happy and avoids sudden lock timeouts.

**Sam:** And if your company operates across US dollars and Euros, freeze the official Finance FX rate and currency code on every batch line at export time! That prevents Euro-to-Dollar conversion drift between Tuesday's export and Friday's audit tie-out.

**Clara:** Exact exchange rate, exact BIGINT cents, exact open posting period, and exact batch ID. Hand that report to external auditors and month-end close flies by in half the time!

### Act 5: Win Over The Corporate Controller On Day One

**Sam:** Show your Controller three things before launching any Finance sync: open-period posting dates, immutable reversing entries. And a numbered batch tie-out proving count and exact cents match.

**Clara:** Finance books are tied out cleanly. Next in Episode Twelve: building Slack, Teams, and transactional email notifications that help humans act without spamming channels or landing in junk folders!

**Clara:** Always rehearse your first three batch exports inside NetSuite or SAP Sandbox with Finance sitting beside you. Let Accounting verify every GL code, tax line, and cost center before turning Production on!
