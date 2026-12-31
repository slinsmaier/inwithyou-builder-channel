# S11 Ep 15: The Nightly Backup That Failed Silently for 9 Months Until Ransomware Hit

> **Series:** Outage Autopsies: Corporate Software & AI Meltdowns (Season 2 · Backups, Immutability & Restore Drills)  
> **Mental Model:** NTSB Black-Box Investigation of Fire Extinguishers Never Inspected Until the Kitchen Catches Fire  
> **Target Runtime:** ~5.0 min

---

## 1. The Workplace Incident

A mid-market company pays for automated nightly database backups and proudly checks 'Backups Enabled' on its SOC2 questionnaire. Nine months later, a compromised cloud admin key encrypts production and deletes accessible snapshots. When responders pull the backup bucket, every nightly dump since April is a 0-byte empty file because a Postgres version upgrade broke `pg_dump` silently! Clara and Sam decode the 3-2-1 immutable backup standard and automated restore drills.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Assuming 'automated backups enabled' in a cloud dashboard means you can actually recover your business, while storing snapshots in the same admin account and never running a live restore test.
- **Production Rule:** Use managed Point-in-Time Recovery (PITR) plus cross-account, Object-Lock immutable (WORM) backups that even a compromised production root key cannot delete, monitor backup size & exit status daily, and run an automated weekly restore-and-query drill proving real RPO and RTO.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design our Disaster Recovery and Backup Verification plan: configure managed Postgres PITR (35 days), replicate immutable Object-Lock snapshots to an isolated security AWS/GCP account, define exact RPO/RTO targets, and write an automated weekly staging restore script verifying row counts and checksums.
```

### Architecture / InfoSec Review Question

> When did our team last restore a real production backup into a clean test server, how many minutes did it take (RTO), and can a compromised production admin key delete our backups?

### Drop-In `AGENTS.md` Rule

- **S11-15:** Treat every untested backup as a nonexistent backup. Use managed PITR plus immutable cross-account WORM snapshots that production admins cannot delete, and run automated weekly restore-and-query smoke drills measuring exact RPO and RTO.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Black Box 06:30 AM: Production Is Gone and Backups Are 0 Bytes

**Clara:** Welcome to Autopsy Fifteen! Today we open the black box on an existential nightmare that hits far more real companies than anyone admits publicly: the Silent Zero-Byte Backup!

**Sam:** Black-box timestamp: six thirty AM on a Wednesday! A leaked cloud admin credential lets an attacker wipe the production database AND delete all standard cloud snapshots inside the same AWS account! Responders stay calm because they built a nightly backup script dumping into S3! They open the S3 bucket and their stomachs drop: every single nightly file since April is ZERO BYTES empty!

**Clara:** Nine months earlier, an engineer upgraded Postgres from version 14 to version 16! The old `pg_dump` script threw a version-mismatch error to stderr, piped empty stdout into gzip, uploaded a zero-byte file cleanly, and exited without paging a single human!

### Act 2: The Mental Model: Uninspected Fire Extinguishers in a Kitchen Fire

**Clara:** Picture our mental model: Hanging Fire Extinguishers on the Wall and Never Checking the Pressure Gauge Until the Kitchen Catches Fire! In enterprise operations, there is ONE iron law every SRE repeats: you do NOT care about backups; you ONLY care about RESTORES! An untested backup is Schrödinger's box, and during a real crisis it is empty half the time!

**Sam:** Notice the second fatal mistake in that black box too! Storing your database snapshots inside the EXACT same AWS or GCP account as production means one stolen admin token wipes BOTH live data AND every backup in thirty seconds!

### Act 3: Forensic Evidence: Broken Cron Pipe + Shared Admin Keys

**Sam:** Every executive and PM should know two simple recovery numbers before any Tier-2 app launches! RPO, Recovery Point Objective, asks: how many minutes of data can we afford to lose? RTO, Recovery Time Objective, asks: how many minutes until the company is back online? Without drills, nobody knows either number until disaster strikes!

**Clara:** Modern ransomware crews spend their first five minutes searching for backup vaults to encrypt or delete them BEFORE touching production! That is why immutability is non-negotiable.

### Act 4: The 4-Pillar Immutable Recovery Architecture

**Clara:** Build an unbreakable recovery vault with four pillars! Pillar One: turn on managed cloud Point-in-Time Recovery for thirty-five days so you can rewind accidental deletes down to any exact second! Pillar Two: replicate daily encrypted snapshots into a SEPARATE isolated Security Backup Account that production engineers and CI runners hold ZERO delete keys for! Pillar Three: enable WORM Object Lock (Write Once, Read Many) so not even a compromised root admin can delete snapshots before retention expires!

**Sam:** And Pillar Four is the crown jewel: an automated Sunday Night Restore Drill! Every Sunday at two AM, a bot spins up a clean staging Postgres box and restores Saturday's snapshot! It checks row counts, logs exact restore duration, destroys the test box, and posts 'Verified RTO: 11 min' in Ops Slack.

### Act 5: What Gets Measured Every Quarter by Auditors and Boards

**Sam:** Think how fast cyber-insurance and SOC2 audits fly when you hand them fifty-two consecutive Sunday logs proving exact restore times, off-account WORM immutability, and verified row counts!

**Clara:** Remember: a database dump is useless without your app code, schema migrations, and KMS encryption keys! Keep infrastructure definitions in Git and document the step-by-step restore runbook where on-call can read it even if company Slack is down.

### Act 6: Checkbox Cron Script vs. Immutable Verified Restores

**Sam:** Ask one calm question in your next quarterly review! On what exact date did we last restore a live production backup into a clean box, and how many minutes did it take?

**Clara:** Check the fire extinguisher gauge every Sunday while the kitchen is cool, never when flames hit the ceiling.

### Act 7: Autopsy Closed: Enable PITR, Lock Off-Account WORM, Test Weekly

**Sam:** Enable 35-day managed PITR, ship immutable WORM snapshots to an isolated security account, and automate a weekly restore-and-query drill proving real RPO and RTO!

**Clara:** Grab our Case 15 Disaster Recovery Checklist in the guide. Next is Episode Sixteen, our Outage Autopsies Capstone: turning all fifteen black-box crashes into ONE fifteen-minute Pre-Mortem Ritual you can run before every major launch!
