# S03 Ep 06: Least Privilege & Designing Clean Role Matrices

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 2 · Identity, Access & Secrets)  
> **Mental Model:** Airport Terminal Zone Badges  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Procurement tool ships with only two roles, User and Admin, so the team grants Admin to forty regional buyers just so they can approve invoices. One hacked buyer account instantly exports all global vendor contracts and alters bank routing numbers.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Coding agents create a binary `isAdmin` boolean flag by default, forcing teams to hand super-admin powers to dozens of normal managers just to unlock one approval or export button.
- **Production Rule:** Design a clean four-role matrix on one grid (Viewer, Contributor, Approver, System Admin) mapping every role against Read, Create, Approve, Export, and Admin actions, plus explicit row-level ownership.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Replace any binary isAdmin flag with an explicit RBAC permission matrix covering Viewer, Contributor, Approver, and Admin roles. Enforce exact role and object-ownership checks on every backend endpoint with automated 403 tests.
```

### Architecture / InfoSec Review Question

> Show me your role-action matrix: why does each role exist, who can grant Admin access, and how do you prevent privilege bloat over time?

### Drop-In `AGENTS.md` Rule

- **S03-06:** Never model enterprise authorization as a single isAdmin boolean; define an explicit role-permission matrix in SPEC.md and verify every route against server-side role and ownership checks.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Forty-Admin Procurement Disaster

**Sam:** Welcome to Phase Two: Identity, Access, and Secrets. A Procurement team launched a clean internal portal with just two roles the AI created: normal User and Admin. Forty regional buyers needed to approve supplier invoices, so the team made all forty of them Admins.

**Sam:** Two months later, one regional buyer got phished on a travel laptop. Because that single account carried full Admin power, the attacker exported every global contract and attempted to edit supplier bank details.

**Clara:** That happens every time a team lets an AI coding tool create one lazy isAdmin boolean flag. Binary roles force you to hand out nuclear launch codes just so a manager can click Approve.

### Act 2: Airport Terminal Zone Badges

**Clara:** Picture badges inside an international airport. Gate agents open boarding doors, baggage crews reach the tarmac, mechanics enter the hangar, and only two directors open the security control room. Nobody hands the gate agent a tarmac fuel key.

**Sam:** That is Least Privilege in one plain sentence: every role gets the strict minimum permissions needed to do today's job and zero extra doors.

**Clara:** When one phished account holds only Regional Approver rights, the damage stays strictly contained to one region's pending approvals. Global exports, user role changes, and bank wiring settings stay locked behind steel doors.

### Act 3: The Four-Role Matrix That Fits 90% of Internal Apps

**Sam:** Wait. I also do not want thirty confusing custom roles nobody understands. What is the cleanest starting role set for almost any internal app?

**Clara:** Four crisp roles cover ninety percent of corporate apps. Viewer reads approved dashboards or audit logs with zero edits. Contributor creates and edits only their own drafts. Approver reviews and signs off requests inside their own department up to their dollar cap. System Admin manages settings and never self-approves payouts.

**Sam:** Wait, catch what you just snuck in on Admin: Separation of Duties! Even a System Admin should not be able to submit an invoice AND approve their own payout.

### Act 4: Default Deny Beats Default Allow

**Clara:** Enforce Default Deny across your entire backend. Every new API route starts locked returning 403 Forbidden unless a developer explicitly declares which roles are permitted to call it.

**Sam:** Suppose your coding agent adds a new export route on prompt nineteen and forgets a permission check. With Default Deny, that route fails closed instead of exposing company data.

**Clara:** Name your roles after plain business jobs like finance_approver and regional_viewer instead of mystery numbers like level_3. Clear names stop mistakes during audits.

**Sam:** Anyone opening the permission matrix six months later knows immediately who can touch what without decoding secret level numbers.

### Act 5: Quarterly Access Reviews Keep Admins Rare

**Clara:** Tie those four roles directly to Okta or Entra ID security groups instead of editing database flags by hand. Keep System Admins to two or three named owners, and review that tiny list once a quarter.

**Sam:** SOC2 auditors specifically ask for quarterly admin access reviews. With SSO groups and three admins, that entire audit task takes two minutes.

**Clara:** Document a clear break-glass procedure too, so if your main admin is on vacation, a designated backup can grant emergency access with an audit log entry.

### Act 6: Your RBAC Matrix Prompt

**Clara:** Drop this prompt into your repo before adding a second user. Replace any binary isAdmin boolean with a four-role RBAC matrix covering Viewer, Contributor, Approver, and Admin. Enforce Default Deny on every route and write automated 403 tests.

**Sam:** Clean badges, zero accidental super-admins. Next in Episode Seven, we unpack SSO, SCIM, and why HR offboarding must kill employee access in seconds.
