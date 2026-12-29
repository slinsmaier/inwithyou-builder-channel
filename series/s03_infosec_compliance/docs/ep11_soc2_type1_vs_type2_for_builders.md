# S03 Ep 11: SOC2 Type I vs. Type II: What Auditors Actually Check

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 3 · Compliance, Audits & Privacy Laws)  
> **Mental Model:** One-Day Photo vs. Six-Month Security Camera  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A business unit launches an AI customer portal right before the company's annual SOC2 Type II audit. When the external auditor asks for six months of Git pull request approvals and quarterly access reviews, the team realizes they pushed directly to main with zero PR trail.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** AI builders push straight to the main branch, grant access via ad-hoc Slack DMs, and skip change tickets, failing SOC2 Type II's continuous operating-effectiveness checks months later.
- **Production Rule:** Bake four effortless SOC2 evidence trails into normal work from day one: branch protection with peer PR review, SSO group access logs, automated cloud backups with tested restores, and structured security alerts.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our repository and deployment setup against the four core SOC2 Type II engineering controls: peer-reviewed pull requests on main, SSO group access control, automated backups and monitoring alerts, and dependency vulnerability scanning.
```

### Architecture / InfoSec Review Question

> If an external SOC2 Type II auditor samples five random production changes from the last six months, can you prove every change was reviewed, tested, and authorized?

### Drop-In `AGENTS.md` Rule

- **S03-11:** Enforce branch protection on main (all changes via peer-reviewed PR with passing CI checks), manage access via corporate SSO groups, and retain automated backup and dependency-scan evidence.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Five Random Pull Requests That Failed Audit

**Sam:** Welcome to Phase Three: Compliance, Audits, and Privacy Laws. An Operations team launched a helpful partner portal that ran cleanly for six months. Then the external SOC2 auditor arrived and asked for five random production deployments.

**Sam:** The portal had zero bugs and zero hacks. Yet it triggered an audit finding because the builder had pushed every AI edit straight to the main branch with no pull request review and no test record.

**Clara:** SOC2 sounds intimidating until you realize its core secret. Auditors are not grading your code elegance. They simply check whether you wrote down sensible security rules and kept clean receipts proving you followed them.

### Act 2: One-Day Photo vs. Six-Month Security Camera

**Clara:** Here is the entire difference between SOC2 Type One and Type Two. Type One is a single photograph taken on Tuesday afternoon proving your airport security checkpoints exist and are switched on.

**Sam:** And Type Two is reviewing six to twelve months of continuous security camera footage to prove your team actually used those checkpoints on busy Friday afternoons too.

**Clara:** That is why enterprise buyers demand SOC2 Type Two reports. Anyone can tidy a room for one photograph; Type Two proves your security habits run automatically every single day.

### Act 3: The Four Everyday Habits Auditors Actually Sample

**Sam:** Strip away the two-hundred-page auditor binder. What are the exact four engineering receipts an auditor asks an app owner for?

**Clara:** Receipt one, Change Management: every change merged to main went through a pull request approved by someone other than the author, with passing automated tests. Receipt two, Access Control: logins run through SSO, departed staff lose access fast, and admin lists get reviewed quarterly.

**Clara:** Receipt three, Availability: automated daily database backups plus one documented backup restore drill per year. Receipt four, Vulnerability Management: automated dependency alerts like Dependabot turned on, patching critical flaws on schedule.

### Act 4: Automated Receipts vs. End-of-Year Screenshot Panic

**Sam:** Notice you do not have to manually write compliance binders! Checking 'Require a pull request and passing checks before merging' in GitHub automatically creates audit-grade receipts for the entire year.

**Clara:** And if your company uses Vanta, Drata, or Sprinto, those tools pull your GitHub branch rules, SSO logs, and cloud backup status automatically with zero manual screenshots.

**Sam:** Wait: what if I am a solo Ops builder without another coder on my team to approve my pull requests?

**Clara:** Pair with one business teammate or partner engineer who reviews your plain-English PR summary, diff file list, and passing test output before clicking Approve. Auditors care about independent review and separation of duties.

### Act 5: The One-Time 10-Minute Repo Hardening Setup

**Clara:** Spend ten minutes on day one protecting main, enabling automated test runs on pull requests, turning on Dependabot security alerts, and verifying cloud backup retention. Those four switches cover eighty percent of SOC2 Type Two engineering evidence automatically.

**Sam:** Ten minutes of setup on day one beats two weeks of frantic screenshot hunting when the external auditors book your calendar.

**Clara:** When your evidence lives natively inside GitHub and corporate SSO logs, annual SOC2 renewal becomes a routine export instead of an engineering fire drill.

### Act 6: Your SOC2 Readiness Check Prompt

**Clara:** Run this check before any production app enters SOC2 scope. Audit our repository and deployment pipeline against the four core SOC2 Type Two controls: peer-reviewed pull requests, SSO access sync, tested automated backups, and vulnerability scanning. List any missing evidence gaps.

**Sam:** Turn on four switches once, sail through audit week calmly. Next in Episode Twelve, we solve one of the trickiest puzzles in modern compliance: GDPR and CCPA Right to Delete without corrupting your financial audit logs.
