# S16 Ep 26: Field Clinic 26: The 15-Minute Security Self-Audit Before You Ever Call InfoSec

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 4 · AI Security, Cost Blowups & Day-2 Survival)  
> **Mental Model:** Checking Your Own Teeth In The Mirror Before Stepping Into A Job Interview  
> **Target Runtime:** ~4.2 min

---

## 1. The Workplace Incident

Never ask InfoSec to find obvious beginner holes you could have caught yourself in 15 minutes! Clara and Sam walk through 8 fast self-checks you can run right from your terminal and Chrome DevTools before submitting any security ticket.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Filing a corporate InfoSec ticket on an un-audited AI prototype containing committed `.env` keys, `localStorage` tokens, open CORS `*`, and zero rate limits.
- **Production Rule:** Run the 15-Minute 8-Point Self-Audit locally BEFORE booking InfoSec: (1) `gitleaks` secret scan, (2) Search bundle for `NEXT_PUBLIC_` secrets, (3) Inspect DevTools Application tab confirming zero auth tokens in `localStorage` and `HttpOnly Secure SameSite` cookies, (4) Verify `Cache-Control: private, no-store` on auth routes, (5) Test cross-user IDOR `403`, (6) Scan SQL for string interpolation, (7) Check `CORS` allowlist (no wildcard `*` + credentials), and (8) Confirm rate limits fire `429`.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Run a strict 8-Point Pre-InfoSec Self-Audit across this codebase right now: check secret exposure (`gitleaks` + `NEXT_PUBLIC_`), cookie flags vs `localStorage`, `Cache-Control` headers, IDOR `403` enforcement, parameterized SQL, strict CORS origins, rate limiting (`429`), and SBOM license hygiene, output a Pass/Fail table with exact file/line fixes.
```

### Architecture / InfoSec Review Question

> Did the build team already run automated secret, SQL-injection, cookie-flag, header, and IDOR checks before opening this InfoSec review ticket?

### Drop-In `AGENTS.md` Rule

- **S16-26:** Run an 8-point local Security Self-Audit (Secrets, Bundle Keys, HttpOnly Cookies, Cache Headers, IDOR 403, Parameterized SQL, Strict CORS, Rate Limits) BEFORE submitting any app to corporate InfoSec.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why Catching Easy Holes Yourself Earns Instant VIP Fast-Track Status!

**Clara:** Welcome to Clinic Twenty-Six! Want corporate InfoSec to put your future apps on the VIP fast track? NEVER waste a security engineer's hour letting them find obvious beginner holes like a `localStorage` token or wildcard CORS! Spend fifteen minutes running these eight self-checks first!

**Sam:** Hold this mental model: Checking Your Own Collar And Teeth In The Mirror BEFORE Stepping Into A Boardroom Interview! Catch all eight classic issues calmly on your own laptop!

### Act 2: Checks 1–3 (Terminal · 4 Min): Secrets, Client Bundle & Parameterized SQL

**Sam:** Checks One through Three take four minutes straight from your terminal! Check One: run `gitleaks` across full Git history confirming zero committed `. env` keys or database passwords! Check Two: grep your frontend for `NEXT_PUBLIC_` or `VITE_` verifying ZERO vendor API secrets leak into browser JavaScript! Check Three: scan backend queries confirming 100 percent parameterized SQL (`$1`) with zero string concatenation!

**Clara:** Run `npm audit` or `pip-audit` right beside it to patch any known critical dependency CVEs before InfoSec's automated scanner flags them!

### Act 3: Checks 4–6 (Chrome DevTools · 5 Min): Cookies, Cache Headers & CORS Lock

**Clara:** Checks Four through Six take five minutes inside Chrome DevTools! Check Four: open the Application tab -> confirm `localStorage` holds ZERO JWTs or session tokens, and your session cookie carries `HttpOnly`, `Secure`, and `SameSite`! Check Five: click any authenticated API call in the Network tab -> verify response headers include `Cache-Control: private, no-store`! Check Six: confirm `Access-Control-Allow-Origin` names your EXACT corporate domain, NEVER wildcard `*`!

**Sam:** Quick extra glance in frontend search: zero `dangerouslySetInnerHTML` calls rendering unescaped user or AI markdown, plus a clean `Content-Security-Policy` header! Save the exact four bash commands from this fifteen-minute self-audit inside a tiny `scripts/pre_infosec_check. sh` file in every repository you launch. Run it locally before opening your Security Review ticket and paste the clean terminal output right into the Jira description. InfoSec reviewers remember the one business builder who proactively tests their own code before asking for sign-off.

### Act 4: Checks 7 & 8 (Live Proof · 6 Min): Cross-User IDOR 403 & Burst Rate Limit 429!

**Sam:** Finish with Checks Seven and Eight live in staging! Check Seven: log into two separate browsers as User A and User B, swap a record ID in the URL. Confirm clean HTTP `403` with zero data in the body! Check Eight: fire thirty rapid requests against your login, search, or AI endpoint and verify your rate limiter responds cleanly with HTTP `429 Too Many Requests`!

**Clara:** Paste that clean eight-for-eight Pass table straight onto page one of your InfoSec request ticket! Notice why running this fifteen-minute self-audit before submitting your InfoSec ticket changes your corporate reputation permanently. Ninety percent of internal projects arrive at Security Review missing basic hygiene: hardcoded staging tokens, wide-open CORS headers, zero rate limits, and missing cross-user authorization tests. InfoSec has to bounce them back three times over six weeks.

### Act 5: Watch How Fast InfoSec Approves When Zero Basic Holes Exist!

**Clara:** Once InfoSec sees your team NEVER wastes their time on basic cookie, CORS, or IDOR blunders, you earn permanent VIP trust across the entire company! When you attach a crisp one-page Pre-Audit Evidence Bundle right on your very first intake ticket. Show zero `gitleaks` findings, clean SBOM scan, live HTTP 403 IDOR test proof. Live HTTP 429 burst throttle proof, your reviewer can verify your controls in twenty minutes instead of three weeks. Security shifts from roadblock to fast-track approval.

**Sam:** Next up in Clinic Twenty-Seven: you are about to take a two-week vacation, or accept a big promotion. You realize YOU are the only person who knows how the app runs! Let us kill Bus-Factor-Of-One cleanly!

### Act 6: Clinic 26 Prescribed: Run All 8 Self-Checks Before Filing Any InfoSec Ticket!

**Clara:** Clinic Twenty-Six prescription locked! Check the mirror across all eight security basics in fifteen minutes before ever calling InfoSec! See you in Clinic Twenty-Seven!

**Sam:** Grab our copy-paste 8-Point Pre-InfoSec Audit Prompt inside the Clinic Twenty-Six study guide! See you in Clinic Twenty-Seven!
