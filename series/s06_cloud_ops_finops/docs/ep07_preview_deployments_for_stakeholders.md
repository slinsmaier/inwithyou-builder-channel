# S06 Ep 07: Preview Deployments: Testing Changes Safely With Stakeholders

> **Series:** Cloud Ops, Git, CI/CD, Deployments & FinOps (Phase 2 · Fearless Releases, Monitoring & Recovery)  
> **Mental Model:** The Private Test-Flight Cabin Before Boarding Passengers  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A builder describes a new Finance approval flow over Slack screenshots, merges straight to Production, and discovers five minutes later that VPs hate the layout and need two extra fields.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders either merge UI and workflow changes straight to Production based on static screenshots OR leave temporary PR preview URLs wide open on the public internet with zero SSO login.
- **Production Rule:** Configure CI/CD to spin up an ephemeral Preview Deployment URL on every Pull Request behind corporate SSO, pointed strictly at isolated synthetic Staging data, and auto-destroy the preview container the second the PR merges or closes.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Configure ephemeral Preview Deployments for our Pull Requests: automatically spin up a unique preview URL on every PR, require corporate SSO login (never public anonymous URLs), connect strictly to isolated synthetic Staging data, and tear down the preview instance automatically when the PR closes.
```

### Architecture / InfoSec Review Question

> Are your temporary Pull Request preview URLs gated behind corporate authentication and completely isolated from live Production data?

### Drop-In `AGENTS.md` Rule

- **S06-07:** Enable ephemeral Preview Deployments on Pull Requests for stakeholder sign-off before merge, strictly behind corporate auth, pointed at synthetic non-prod data, and auto-destroyed on PR close.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why Static Screenshots Always Miss Real Workflow Bugs

**Sam:** Welcome to Phase Two of Cloud Ops and FinOps! Think about how corporate builders usually ask Finance or Sales to review a new feature. You snap three static screenshots, paste them into Slack, and ask: 'Looks good?' The VP glances at them on her phone, drops a thumbs-up, and you merge straight to Production!

**Sam:** Five minutes later, Finance actually clicks through the real screens, hits a clumsy dropdown, notices the approval button sits below the fold, and wants two changes immediately! Now you are scrambling in live Production instead of catching it cleanly beforehand!

**Clara:** Picture inviting your Finance VP into a Private Test-Flight Cabin before a single paying passenger boards! That exact superpower is called a Preview Deployment. Every single Pull Request automatically gets its OWN temporary, clickable live URL like pr-42-expenses.staging.company.com!

### Act 2: How Ephemeral PR Preview Links Transform Stakeholder UAT

**Clara:** Watch how effortless modern CI/CD makes this! The moment you or your AI coding agent opens Pull Request number forty-two, GitHub Actions builds the branch and deploys a tiny isolated container automatically. Two minutes later, a bot comments right inside the PR: 'Preview live at pr-42.staging.company.com!'

**Sam:** You drop that single link into Slack! Your Finance VP opens it on her laptop, clicks through two fake expense approvals, immediately spots a missing Cost Center column, and replies in two minutes! You tweak the branch, the exact same preview URL updates automatically, she confirms it feels great, and ONLY THEN do you click Merge! The second the PR merges, the temporary preview deletes itself cleanly!

### Act 3: Three Non-Negotiable InfoSec Locks On Preview URLs

**Sam:** Hold on! Here is a real corporate InfoSec trap! Out of the box, many cloud hosting platforms generate public preview URLs with ZERO login password! If someone shares a preview link or a crawler discovers it, unannounced pricing pages or internal prototypes sit exposed on the open internet!

**Clara:** Lock every Preview Deployment with four simple rules from day one! Lock one: gate every preview URL behind corporate SSO, Cloudflare Access, or platform deployment protection so outsiders hit a login wall immediately. Lock two: add a robots noindex header so search engines never index staging screens. Lock three: point previews strictly at synthetic Staging data, NEVER Production Postgres! Lock four: enforce automatic teardown when the PR closes so fifty zombie preview containers never rack up surprise cloud bills!

### Act 4: AI Default Trap vs. Protected Preview Sign-Off

**Sam:** Notice how well Preview Deployments pair with AI coding agents! You never have to clone branches locally just to inspect a UI tweak. Open the PR preview link, click through three real user journeys, verify mobile and desktop layouts, and sign off with total confidence.

**Clara:** When a PR includes a database schema change. Either spin up a tiny ephemeral Postgres branch per PR or test schema migrations cleanly on shared Staging right after merge before touching Production.

**Sam:** Drop three crisp bullet points right above your preview link in Slack: what changed, which two buttons to test, and by what time you want feedback! Busy VPs click immediately when you hand them a two-minute guided test.

### Act 5: Let Stakeholders Fly Before Merging

**Sam:** Stop collecting sign-offs from static screenshots! Wire SSO-protected Preview Deployments pointed at synthetic data, let real users click the PR link, and auto-delete on merge.

**Clara:** Now what if a big feature is merged cleanly. Yet you want to turn it on for just ten pilot users before all three thousand employees see it? Next in Episode Eight: Feature Flags and Gradual Rollouts!
