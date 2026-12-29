# S03 Ep 09: Encryption in Transit vs. At Rest (What Actually Protects You)

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 2 · Identity, Access & Secrets)  
> **Mental Model:** Armored Truck vs. Locked Warehouse Safe  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A builder proudly tells InfoSec 'do not worry, our database is encrypted with AES-256 at rest!' The reviewer smiles and points out that an SQL injection bug or stolen app password still reads every single row in clear text because disk encryption only stops stolen physical hard drives.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders repeat 'we have HTTPS and AES-256 encryption' as a magic security blanket while leaving broken authorization, unencrypted internal webhooks, or plaintext sensitive tokens exposed inside app queries.
- **Production Rule:** Verify TLS 1.2+ in transit across every external and database hop, AES-256 encryption at rest on managed Postgres and Object Storage, and understand that encryption protects wires and disks while AuthZ protects active app requests.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Verify our app enforces HTTPS with HSTS for clients, requires SSL/TLS on the Postgres connection string, uses encrypted cloud Object Storage, and encrypts ultra-sensitive third-party OAuth tokens at the application column level.
```

### Architecture / InfoSec Review Question

> Is traffic encrypted end-to-end including internal database hops, is storage encrypted at rest, and what protects sensitive rows against a compromised app query?

### Drop-In `AGENTS.md` Rule

- **S03-09:** Enforce HTTPS/HSTS on all public routes, require SSL/TLS on database connections, enable managed AES-256 encryption at rest, and use application-level encryption for stored third-party OAuth tokens.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The AES-256 Blanket That Didn't Stop an IDOR Bug

**Sam:** Every corporate security questionnaire asks: is data encrypted in transit and at rest? So a builder checked both boxes proudly, walked into review, and said, do not worry, Postgres encrypts everything with AES-256!

**Sam:** The InfoSec architect smiled and said: awesome, now what happens if a bug lets an intern query another department's salary row? Does AES-256 stop them? And the builder realized he had no idea.

**Clara:** Encryption is essential baseline hygiene, never a replacement for access control. Understanding the exact two jobs encryption actually does takes sixty seconds and prevents embarrassing ARB answers.

### Act 2: Armored Truck vs. Locked Warehouse Safe

**Clara:** Picture moving diplomatic pouches from our airport terminal to the central vault. Encryption in transit, called HTTPS or TLS, is the armored truck locking the pouch while it travels over coffee-shop Wi-Fi and internet cables.

**Sam:** And encryption at rest, like AES-256, is locking those boxes inside a steel safe once they sit on hard drives and backup tapes in the cloud warehouse.

**Clara:** Now see the limit instantly: once your own application server uses its valid database password to open the vault, Postgres automatically unlocks and hands back clean readable text. So disk encryption stops a thief stealing a physical drive from a data center; it NEVER stops a broken API route or weak RBAC.

### Act 3: Don't Forget the Hidden Internal Hop: App to Database

**Sam:** Wait. Most modern cloud hosts give us HTTPS between the user's browser and our app automatically. What hop do coding agents forget to encrypt?

**Clara:** The hop between your backend server and your database or Redis cache. AI templates often generate a Postgres connection string with SSL turned off for convenience. Require sslmode equal to require or verify-full on every staging and production database connection.

### Act 4: When Do You Need Extra Field-Level Encryption?

**Sam:** Is there ever a case where a corporate app needs a third layer, encrypting one specific column before saving it into Postgres?

**Clara:** Yes, for two ultra-sensitive items: third-party OAuth refresh tokens stored for users, and government tax IDs if legally required. Encrypting those specific columns with a separate cloud KMS key means even a stolen SQL backup dump cannot read them.

**Sam:** And leave normal columns like status, amounts, and department names unencrypted inside Postgres so sorting, filtering, and B-Tree indexes keep running at full speed.

**Clara:** Also rely on managed automatic TLS certificate renewal from Cloudflare, AWS, or your cloud host. Expired manual certificates cause preventable Monday morning browser warnings.

### Act 5: The Three-Line Encryption Checklist

**Clara:** On managed cloud platforms like AWS, GCP, Azure, or Cloudflare, you never invent your own encryption math. Never roll custom crypto. Just turn on three managed switches: HTTPS with HSTS at the edge, TLS required to Postgres and Redis, and managed AES-256 encryption at rest on databases and S3 buckets.

**Sam:** And when InfoSec asks what protects active requests, you answer calmly: TLS and AES-256 protect transit and storage, while SSO, RBAC, and Postgres RLS protect active queries.

**Clara:** Confirm your automated database backups and S3 log archives inherit that exact same AES-256 encryption automatically with zero manual scripts required.

### Act 6: Your Encryption Hygiene Prompt

**Clara:** Run this fast verification before your next security intake. Verify HTTPS with HSTS on all routes and enforce SSL on our database connection string. Confirm managed encryption at rest on storage buckets, and encrypt stored OAuth refresh tokens separately.

**Sam:** Armored truck, locked safe, and clear boundaries. Next in Episode Ten, we finish Phase Two by decoding VPNs, firewalls, and Zero Trust networking in plain English.
