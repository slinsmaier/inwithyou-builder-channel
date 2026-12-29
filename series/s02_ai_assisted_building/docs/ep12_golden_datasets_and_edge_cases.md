# S02 Ep 12: Seed Data & Edge Cases That Expose AI Lies

> **Series:** AI-Assisted Building & Context Engineering (Phase 3 · Verification Without a CS Degree)  
> **Mental Model:** Stress-Testing Plumbing at Peak Load  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Supply Chain portal looks instant and spotless with the AI's five sample rows named Alice and Bob. On launch morning, uploading four thousand real suppliers with accents, empty tax IDs, and long legal names freezes the browser tab and breaks every table layout.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Coding agents seed local apps with five pristine rows (short English names, clean integers, zero nulls), hiding pagination bugs, slow queries, broken layouts, and CSV encoding crashes until launch day.
- **Production Rule:** Generate a synthetic seed script with realistic corporate scale (2,000+ rows) and deliberate ugliness: long names, Unicode accents, null optional fields, duplicate dates, and boundary dollar amounts.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Write a synthetic seed script inserting 2,000 realistic non-PII records including empty optional fields, accented international names, 80-character vendor titles, zero and max dollar amounts, and duplicate timestamps so we can test pagination and search.
```

### Architecture / InfoSec Review Question

> Did you test this app with realistic row counts and messy international inputs using synthetic data rather than copying real production PII?

### Drop-In `AGENTS.md` Rule

- **S02-12:** Never test against 5 pristine sample rows or copied production PII; maintain a synthetic seed script with >= 1,000 messy, international, boundary-case records.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Five-Row Alice-and-Bob Illusion

**Sam:** Picture a Supply Chain supplier portal that looked crisp and instant all week on staging. The AI had seeded it with five tidy sample vendors named Alice, Bob, and Acme Supply.

**Sam:** At nine Monday morning, Operations imported four thousand real global suppliers. The screen froze for twelve seconds because the app had no pagination, German umlauts scrambled in CSV export, and long legal entity names blew every button off the screen.

**Clara:** Five clean toy rows hide almost every real engineering flaw. Queries look fast without indexes, screens look clean without pagination, and math looks accurate when zero fields are blank.

### Act 2: Stress-Testing Plumbing at Peak Load

**Clara:** Before a commercial plumber signs off a building, they never test pipes with one teacup of water. They pump real operating pressure through the entire system to see which joint sweats before tenants move in.

**Sam:** Wait. Does that mean I should export our real production vendor database and load it onto my laptop to test?

**Clara:** Never copy real production customer or employee PII into local dev laptops or AI coding sessions. Instead, ask your agent to generate a synthetic seed script that mirrors real scale and ugliness using one hundred percent fake names and fake IDs.

### Act 3: The Five Ugly Inputs Every Seed Script Must Include

**Sam:** Give me the exact five ugly data shapes I should ask the AI to put inside every synthetic seed script.

**Clara:** First, real volume: at least two thousand rows so missing pagination and slow search jump out immediately. Second, ugly text: eighty-character German or Japanese legal names, apostrophes, and accented characters like O'Connor and Muller.

**Clara:** Third, blank optional fields so null values never crash a screen. Fourth, boundary numbers: zero dollars, one cent, ninety-nine million dollars, and negative refunds. Fifth, exact date boundaries like midnight New Year's Eve across timezones.

### Act 4: What Breaks Immediately (And Saves Your Launch)

**Sam:** Load two thousand ugly synthetic rows and refresh your browser. Within ten seconds, four hidden bugs scream at you: missing page controls, clipped headers, broken apostrophe search, and slow sorting.

**Clara:** And fixing those four issues on Thursday afternoon with your coding agent takes fifteen minutes. Fixing them Monday morning while forty buyers sit on an outage call feels like ten years.

**Sam:** One more ugly check: open those two thousand rows on a narrow laptop window. Eighty-character vendor names expose broken text wrapping right away.

**Clara:** Right. Fixing column truncation and UTF-8 CSV headers takes five minutes when you see the bug live on realistic synthetic data.

### Act 5: Keep One Repeatable Seed Command in Your Repo

**Clara:** Commit that synthetic seed script right into your repository with one simple command, like seed stress data. Every time you add a search bar, filter, or CSV export, run it against those two thousand ugly rows.

**Sam:** And when InfoSec asks what data lives in your staging environment, you smile and point straight to the synthetic seed script: zero production PII anywhere.

**Clara:** Also test opening every exported CSV directly inside Excel on Windows and Mac. Adding a UTF-8 byte order mark stops accented international supplier names from turning into garbled symbols.

### Act 6: Your Synthetic Stress-Seed Prompt

**Clara:** Run this prompt before any stakeholder demo. Write a synthetic seed script inserting two thousand realistic non-PII records. Include blank optional fields, accented international names, eighty-character titles, and boundary dollar values. Then test pagination and exports.

**Sam:** Pressure-test your pipes before moving tenants in. Next in Episode Thirteen, we show you how to escape the dreaded infinite AI bug-fix loop when your agent keeps apologizing and failing.
