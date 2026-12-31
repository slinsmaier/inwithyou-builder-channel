# S11 Ep 03: The Single CDN Cache Header That Exposed Executive Salaries to Every Employee

> **Series:** Outage Autopsies: Corporate Software & AI Meltdowns (Season 2 · Caching, Edge & Identity Leaks)  
> **Mental Model:** NTSB Black-Box Investigation of a Photocopier Taping One VIP's Medical Chart to the Lobby Wall  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

To speed up a sluggish internal HR benefits portal before open enrollment, a builder enables 'Cache Everything' on the CDN and adds `Cache-Control: public, max-age=300` in middleware. The CFO logs in at 8:01 AM to check her equity vesting. For the next five minutes, every employee who opens the portal receives the CFO's exact compensation JSON straight from the CDN edge without ever hitting the backend! Clara and Sam open the black box.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Adding blanket `Cache-Control: public` headers or aggressive CDN 'Cache Everything' page rules to speed up an app that serves authenticated, user-specific JSON or HTML.
- **Production Rule:** Strictly separate public hashed static assets (`/assets/app-a91f.js`, CDN-cached 1 year) from authenticated routes (`/api/*`, `/app/*`), enforce `Cache-Control: private, no-store` plus `Vary: Cookie, Authorization` via global auth middleware, and add an automated CI test checking headers on every private route.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our web framework middleware and CDN rules to guarantee zero authenticated HTML pages or API responses can ever be stored by a shared proxy or CDN edge. Add global `Cache-Control: private, no-store` on all logged-in routes plus an automated test verifying it.
```

### Architecture / InfoSec Review Question

> Does every authenticated API and SSR route emit `Cache-Control: private, no-store`, and does our CDN explicitly bypass edge caching whenever a session cookie or Authorization header is present?

### Drop-In `AGENTS.md` Rule

- **S11-03:** Never edge-cache authenticated user data. Serve only immutable hashed static assets on the CDN, enforce `Cache-Control: private, no-store` globally on every logged-in route, and assert that header in automated CI tests.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Black Box 08:02 AM: An Intern Opens Benefits and Sees the CFO's Pay

**Clara:** Welcome to Autopsy Three! Today we dissect one of the scariest breaches in modern web architecture. Your database, Okta login, and Postgres RLS can all be 100 percent perfect, yet you can STILL leak executive payroll!

**Sam:** Black-box timestamp: eight oh-one AM on Open Enrollment Monday! The HR portal felt sluggish during testing, so a well-meaning builder flipped on aggressive CDN caching to make pages snap open fast! At eight oh-one, the CFO logs in and loads her compensation and equity summary. At eight oh-two, an intern in Austin refreshes the portal and stares directly at the CFO's salary, bonus target, and vesting schedule!

**Clara:** For the next five agonizing minutes, every single employee routed through that regional CDN edge received the exact same cached snapshot of the CFO's private JSON! Not a single request even reached the backend authorization code!

### Act 2: The Mental Model: Taping a VIP's Chart to the Lobby Photocopier

**Clara:** Picture our mental model: A Lobby Receptionist With a Photocopier! A Content Delivery Network sits OUTSIDE your bank vault to hand out public brochures like your company logo and JavaScript files in twenty milliseconds. Now suppose you tell that lobby receptionist `Cache-Control: public` on `/api/my-comp`. The receptionist photocopies the first person's private chart, tapes it up, and hands copies to everyone for five minutes!

**Sam:** Notice why `/api/my-comp` triggered the catastrophe! Every employee calls the EXACT same URL path! The server tells Jane apart from the CFO using a private session cookie, NOT the URL! By default, a shared CDN ignores cookies when `Cache-Control: public` is turned on, so it treats the URL as one shared public page!

### Act 3: Forensic Evidence: One Copy-Pasted Performance Snippet

**Sam:** Look at the prompt that created this breach! The builder asked their coding assistant, 'make my Next. js portal load faster on Cloudflare!' The AI dropped global middleware stamping `Cache-Control: public, s-maxage=300` onto EVERY GET response, including authenticated HR APIs!

**Clara:** On localhost there is NO CDN edge sitting in front of your server! Even in staging, if only ONE developer logs in to test speed, seeing their own cached profile looks completely normal! The cross-user bleed ONLY exposes itself when User B hits the exact same edge server right after User A!

### Act 4: The Hard Architectural Wall Between Public Assets and Private Data

**Clara:** Prevent this forever by enforcing a razor-sharp two-lane rule! Lane One is Public Immutable Static Assets: logos, CSS, and hashed JavaScript files under `/assets/` or `/_next/static/`. Cache those on the CDN for a full year! Lane Two is EVERY authenticated HTML page and API route: wire global auth middleware that stamps `Cache-Control: private, no-store` on every single logged-in response!

**Sam:** Add belt and suspenders right at your CDN config too: explicitly bypass edge cache whenever a session cookie or `Authorization` header is present! If an HR dashboard truly needs speed, cache safe lookups inside your backend in user-prefixed Redis keys behind server AuthZ. Never put private responses on a public CDN edge!

### Act 5: The Two-User Staging Drill That Catches Edge Bleed Instantly

**Sam:** Put two checks into automated CI! Check One inspects the HTTP response header on every authenticated route and FAILS the build if `Cache-Control` does not contain `no-store`! Check Two logs in as User A and User B back-to-back through your staging CDN. It verifies User B never receives User A's payload or a shared cache `HIT`!

**Clara:** Bonus win: `no-store` also tells shared office computers and conference-room laptops never to save sensitive HR screens onto local disk cache after someone signs out.

### Act 6: Blanket Public Caching vs. Strict Private No-Store

**Sam:** Never let a last-minute speed tweak override security boundaries! A fast page that serves someone else's payroll data is a board-level crisis.

**Clara:** CDNs cache public brochures, never private bank statements. Always stamp `private, no-store` on every authenticated byte!

### Act 7: Autopsy Closed: Lock Every Authenticated Route to No-Store

**Sam:** Keep CDN caching strictly on hashed public static files, bypass edge cache on cookies, stamp `Cache-Control: private, no-store` on every logged-in route, and assert it in CI!

**Clara:** Grab our Case 03 Edge Caching Audit Checklist in the guide. Next in Autopsy Four, we open the black box on an AI customer support bot. It invented a generous 90-day refund policy and triggered one hundred eighty thousand dollars in legal claims!
