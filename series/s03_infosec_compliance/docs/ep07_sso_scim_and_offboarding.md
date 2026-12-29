# S03 Ep 07: SSO, SCIM & Why HR Offboarding Must Kill Access in Seconds

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 2 · Identity, Access & Secrets)  
> **Mental Model:** Central Airport Badge Deactivation Desk  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Sales Operations lead builds a commission portal with local email-and-password login because setting up corporate SSO felt slow. Six months later, an audit discovers four ex-employees who joined a competitor still have active logins downloading quarterly territory sheets.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Coding agents scaffold a local `users` table with custom passwords or magic links in 30 seconds, creating shadow orphan accounts that stay active forever after HR offboards an employee.
- **Production Rule:** Delegate login strictly to corporate SSO (OIDC/SAML via Okta, Entra ID, or Google Workspace), keep sessions short or centrally revocable, and use SCIM or group claims so HR termination kills access automatically.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Remove any local password or signup table. Wire authentication exclusively through corporate OIDC SSO with HttpOnly Secure SameSite cookies, map roles from SSO group claims, and document how HR deprovisioning revokes active sessions within minutes.
```

### Architecture / InfoSec Review Question

> When HR terminates an employee in Workday and Okta, how do we prove their access to this tool is revoked automatically without anyone remembering a manual checklist?

### Drop-In `AGENTS.md` Rule

- **S03-07:** Never build local email/password auth for internal corporate apps; wire corporate OIDC/SAML SSO with short-lived revocable sessions and SSO-driven role sync.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Four Ex-Employees Still Downloading Q3 Pricing

**Sam:** A Sales Ops lead built a handy commission portal with a coding agent. Because wiring corporate Okta looked slow, she let the AI build a simple email-and-password login screen in thirty seconds.

**Sam:** Six months later, an internal audit checked active accounts and found four departed reps still holding live logins. Two of them now worked at a direct competitor, and nobody had remembered to manually delete their rows.

**Clara:** Security teams call those orphan accounts, and they are the single fastest way to fail a SOC2 audit. Every separate password table you invent is one more door HR does not know exists when someone leaves.

### Act 2: Central Airport Badge Deactivation Desk

**Clara:** Imagine an airport where every single gate had its own separate brass padlock. When an employee quit, security would have to jog to forty gates changing locks by hand. Instead, one central badge desk clicks Deactivate once, and every card reader across the airport flashes red immediately.

**Sam:** Okay, everyone has heard of SSO, Single Sign-On. What is SCIM, and why do InfoSec engineers bring up both words together?

**Clara:** SSO checks your badge at the front door when you walk in. SCIM is the automated phone line from HR's badge desk to your app. It signals when Maya switches teams or David leaves at nine AM, disabling his profile right away.

### Act 3: OIDC vs. SAML Without Getting Lost in Acronyms

**Sam:** When I open an IT ticket asking for corporate SSO, they ask whether my app speaks OIDC or SAML. Which one should a modern AI builder request?

**Clara:** Ask for OIDC, OpenID Connect, first. It speaks clean modern JSON over HTTPS, every modern web framework supports it cleanly, and Okta, Microsoft Entra ID, and Google Workspace all issue OIDC client credentials in five minutes.

**Sam:** And what about emailing six-digit magic login codes to work emails as a quick substitute?

**Clara:** Better than local passwords, yet still weaker than corporate SSO because it bypasses company MFA hardware keys, device posture checks, and central sign-in logs. Stick to real OIDC SSO.

### Act 4: The Session Revocation Catch After SSO Login

**Clara:** Watch one subtle gap: SSO blocks a fired employee from signing in again. However, an already-open browser session stays alive until the cookie expires or hits a server revocation check.

**Sam:** Keep access tokens capped at fifteen minutes max, or back sessions with server-side Redis state plus an instant admin revoke button. Within minutes of HR clicking offboard, every active tab locks out.

**Clara:** Ask IT for one test SSO user during staging, log in, deactivate that test user, and confirm your app kicks them out within fifteen minutes. Screenshot that proof for InfoSec.

### Act 5: Sync Roles From SSO Groups Automatically

**Clara:** Even when nobody quits, employees switch teams every month. When your app reads roles directly from corporate SSO group claims on login and refresh, transferring from Finance to Marketing removes Finance approval rights automatically with zero manual admin clicks.

**Sam:** Zero password resets, zero orphan accounts, zero manual role chasing when people switch teams.

**Clara:** And insist that external contractors and agencies also log in through your corporate guest SSO directory, never through shared team accounts or personal Gmail addresses.

### Act 6: Your SSO-Only Enforcement Prompt

**Clara:** Paste this straight into your repo rules for every internal tool. Remove any local signup or password table and wire corporate OIDC SSO with HttpOnly Secure cookies. Cap access tokens at fifteen minutes, and sync roles from SSO group claims.

**Sam:** One badge desk, zero ghost accounts. Next in Episode Eight, we lock down secrets management, environment variables, and key rotation so an API key never leaks into GitHub.
