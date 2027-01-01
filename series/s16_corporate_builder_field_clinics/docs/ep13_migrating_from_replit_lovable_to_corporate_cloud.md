# S16 Ep 13: Field Clinic 13: Graduating A Lovable, Replit Or v0 Prototype Into Corporate Cloud

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 2 · AI Coding IDE & Prompt Rescue Clinics)  
> **Mental Model:** Moving A Hit Pop-Up Food Truck Menu Into A Permitted Commercial Kitchen Without Losing Recipes  
> **Target Runtime:** ~4.1 min

---

## 1. The Workplace Incident

Browser builders like Lovable, Replit, Bolt, and v0 let non-engineers build gorgeous UIs in an afternoon, yet corporate InfoSec blocks hosting company data on personal consumer accounts! Clara and Sam map the clean 5-step graduation.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Trying to paste live corporate customer data and production ERP keys straight into a personal Replit, Lovable, or Bolt sandbox because 'it already has a share link!'
- **Production Rule:** Execute the 5-Step Graduation cleanly: (1) Export code into a private corporate GitHub repo, (2) Keep validated frontend UI screens while stripping consumer backend/auth shortcuts, (3) Re-point database to corporate managed Postgres with `FORCE RLS`, (4) Swap DIY/Supabase login for corporate Okta OIDC SSO, and (5) Deploy via CI onto corporate Cloud Run/ECS with Secret Manager.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit this exported Lovable/Replit/v0 repository for corporate cloud graduation: list every hardcoded URL, client-side key, DIY auth hook, and direct browser DB call, then generate a clean migration plan preserving the React UI while moving auth, DB, and AI calls behind our corporate FastAPI + Postgres + Okta backend.
```

### Architecture / InfoSec Review Question

> Have we stripped every personal-account webhook, client-side Supabase anon key, and direct browser database query before deploying this exported prototype into corporate cloud?

### Drop-In `AGENTS.md` Rule

- **S16-13:** Treat browser AI builders (Lovable, Replit, Bolt, v0) strictly for dummy-data UX validation; graduate winners by exporting to corporate GitHub, keeping the UI, and replacing auth, database, and secrets with corporate SSO, Postgres RLS, and server-only proxies.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Pop-Up Food Truck vs. Permitted Corporate Kitchen (Both Have A Job!)

**Clara:** Welcome to Clinic Thirteen! Tools like Lovable, Replit, Bolt, and v0 are AMAZING for turning a napkin sketch into a clickable prototype in two hours on fake dummy data! The trouble starts Monday morning when leadership loves your demo and says 'Awesome, let us load live customer contracts into it! ' Stop right there!

**Sam:** Hold this mental model: Testing A Hit Menu Out Of A Weekend Pop-Up Food Truck, Then Moving Your Exact Winning Recipes Into A Permitted Commercial Kitchen! You KEEP the validated UI layout and user flows, and cleanly SWAP the backend plumbing!

### Act 2: Steps 1 & 2: Export To Corporate GitHub & Strip Client-Side DB Shortcuts

**Sam:** Step One: export the codebase straight into a private repository inside your company's GitHub organization and drop `MASTER_25H_AGENTS. md` at root! Step Two: hunt down every browser-to-database shortcut! Browser prototypes love putting Supabase or Firebase queries straight inside React components! Move ALL data fetching and business rules cleanly behind typed backend API routes!

**Clara:** Run `gitleaks` immediately to confirm zero personal OpenAI keys, personal database passwords, or hardcoded sandbox URLs rode along inside the export!

### Act 3: Steps 3 & 4: Swap Login To Corporate SSO & Move Data To Postgres FORCE RLS

**Clara:** Steps Three and Four rewire the two walls InfoSec inspects first! Step Three: rip out sandbox email-and-password signup screens completely and plug straight into corporate Okta or Entra ID OIDC SSO with `HttpOnly` cookies! Step Four: migrate your loose sandbox tables into normalized corporate managed PostgreSQL with `BIGINT` cents, `ON DELETE RESTRICT`, and `FORCE ROW LEVEL SECURITY`!

**Sam:** If your prototype let users attach PDFs or images, point those uploads cleanly at corporate KMS-encrypted S3 or Cloud Storage in the exact same step!

### Act 4: Step 5: Deploy Through Corporate CI To Cloud Run/ECS With Regional ZDR AI

**Sam:** Step Five: kill manual 'click Deploy' buttons in personal dashboards! Wire our six-gate GitHub Actions pipeline deploying straight into your company's AWS ECS or Google Cloud Run project. Pulling every credential from corporate Secret Manager and routing every AI prompt through your company's Zero Data Retention gateway!

**Clara:** Because every layout, screen flow, and button label was already validated in the pop-up prototype, graduating cleanly into corporate cloud typically takes just five to ten calm days! Watch out for the hidden trap during Step Three when migrating out of Replit, Lovable, or v0: authentication middleware mismatches. Sandbox tools often wire client-side Supabase or Firebase auth helpers straight inside browser components. Strip every single client-side database call out of the React frontend and route every read. Write through your clean backend API server verified by corporate Okta OIDC sessions.

### Act 5: Always Use Synthetic Dummy Data Inside Browser Prototypes, Zero Exceptions!

**Clara:** Write this rule in bold above your monitor: browser AI sandboxes touch ONLY fake synthetic dummy data, NEVER one real employee email, customer name, or vendor contract! Real corporate data enters strictly AFTER Step Five clears! Before inviting your first five corporate pilot users onto the graduated staging URL, run two concrete verification commands. First, run `gitleaks detect` across the full Git history to prove zero personal sandbox keys survived inside earlier commits. Second, inspect Chrome Network DevTools to confirm zero outbound calls go to legacy third-party sandbox domains. Once both pass green, your prototype has officially graduated.

**Sam:** Next up in Clinic Fourteen, wrapping Block Two: how to turn every annoying bug you ever catch into a permanent one-line `AGENTS. md` rule your AI never violates again!

### Act 6: Clinic 13 Prescribed: Keep Validated UI, Export & Swap Core Plumbing!

**Clara:** Clinic Thirteen prescription locked! Validate fast on dummy data in the pop-up truck, then graduate cleanly into your permitted commercial kitchen in five calm steps! Next up in Clinic Fourteen: crafting surgical one-line `AGENTS. md` rules from real bugs!

**Sam:** Grab our 5-Step Replit/Lovable-to-Enterprise Graduation Checklist inside the Clinic Thirteen study guide! See you in Clinic Fourteen!
