# S03 Ep 08: Secrets Vaults, Environment Variables & Key Rotation

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 2 · Identity, Access & Secrets)  
> **Mental Model:** Locked Key Safe vs. Sticky Note on Glass  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A builder pastes a real OpenAI API key inside a script while debugging, commits it to GitHub, realizes the mistake two minutes later, and deletes the line in a second commit. Automated scraper bots had already stolen the key in forty seconds and burned six thousand dollars overnight.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders paste API keys into source files or chat prompts to fix a quick error, commit `.env` by mistake, and think deleting the line in a follow-up commit removes the exposed secret from Git history.
- **Production Rule:** Store every secret strictly inside cloud secret managers or `.env` (gitignored), verify `.env.example` holds placeholder names only, enable secret scanning, and rotate immediately if any key ever touches Git or chat.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Scan our entire repository and git status for any hardcoded API keys, tokens, database passwords, or committed .env files. Ensure .gitignore excludes .env*, keep .env.example placeholder-only, and verify zero secrets are prefixed with NEXT_PUBLIC_ or VITE_.
```

### Architecture / InfoSec Review Question

> Where are database passwords and vendor API keys stored at runtime, how do you prevent accidental Git commits, and how quickly can you rotate a compromised key without downtime?

### Drop-In `AGENTS.md` Rule

- **S03-08:** Never hardcode secrets in code, logs, or prompts; keep .env strictly gitignored, maintain placeholder-only .env.example, and immediately rotate any secret exposed to Git history or unapproved chats.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Forty-Second GitHub Bot Scrape

**Sam:** A builder pasted a live cloud API key into a Python script for one quick test and pushed to GitHub. Two minutes later, she deleted the line and pushed a clean commit. Problem solved, right?

**Sam:** Not even close. Automated scraper bots scan GitHub commits continuously. They grabbed her key in forty seconds and burned six thousand dollars of compute overnight. Why did deleting the line in commit two not save her?

**Clara:** Because Git remembers every single historical commit forever. Deleting a secret in commit two just hides it on the top page while leaving it wide open one click back in history. Once a key touches Git, consider it burned immediately.

### Act 2: Locked Key Safe vs. Sticky Note on Glass

**Clara:** Think of building blueprints again. You photocopy your floorplans for engineers, inspectors, and contractors. You never write the basement vault combination on the corner of the floorplan.

**Sam:** Code in Git holds only a slot name like DATABASE_URL or STRIPE_SECRET_KEY. At startup, the running server reads the real secret from locked environment variables.

**Clara:** On your laptop, keep two distinct files. Dot-env holds your real local dev secrets and MUST sit inside dot-gitignore so Git never uploads it. Dot-env-example holds only the blank key names and gets committed so teammates know which slots exist.

### Act 3: The Four Places Secrets Quietly Leak

**Sam:** Beyond Git commits, where else do non-technical builders accidentally leak secrets while building fast?

**Clara:** Watch three more traps. First, frontend prefixes like NEXT_PUBLIC_ or VITE_ ship any variable straight into public browser JavaScript. Second, pasting raw API keys into chat windows or Slack messages. Third, printing full environment objects when an API call crashes.

### Act 4: Separate Dev, Staging, and Production Keys

**Clara:** Never put a production database password or live billing key on a builder's laptop. Local development uses isolated sandbox keys with fake data, while production keys live exclusively inside your cloud host's encrypted Secret Manager.

**Sam:** Even if an experimental local script goes sideways on my laptop, it literally lacks the key to touch production data.

**Clara:** When rotating a production key on schedule, keep both the new and old keys valid for ten minutes while servers reload. Then delete the old key cleanly with zero dropped requests.

**Sam:** Zero downtime during rotation also makes ninety-day key rotation policies painless instead of scary.

### Act 5: The Five-Minute Leak Response Drill: Rotate First

**Sam:** Be real: what should a builder do in the first sixty seconds if they ever accidentally push a key or paste one into Slack?

**Clara:** Never waste twenty minutes trying to rewrite Git history first. Step one: go straight to the vendor console and revoke that exposed key immediately. Step two: generate a fresh key and drop it into your Secret Manager. Step three: check usage logs for unauthorized calls and turn on GitHub Secret Scanning push protection.

**Sam:** Turning on GitHub Secret Scanning takes one checkbox in repo settings and physically blocks pushes containing recognized API keys before they ever land.

**Clara:** Pair GitHub secret scanning with a local pre-commit check so accidental keys get blocked right on your laptop before they ever touch the network.

### Act 6: Your Zero-Secret Audit Prompt

**Clara:** Run this check before your very first Git push on every repo. Scan all files for hardcoded keys or passwords, verify dot-env is gitignored with a placeholder-only dot-env-example, and confirm zero private secrets use browser-exposed prefixes.

**Sam:** Blueprints in Git, combinations in the vault. Next in Episode Nine, we demystify encryption in transit versus encryption at rest so you know what each shield actually protects and what it does not.
