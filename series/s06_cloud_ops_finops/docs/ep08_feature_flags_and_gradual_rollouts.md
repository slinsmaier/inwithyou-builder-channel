# S06 Ep 08: Feature Flags & Gradual Rollouts Without Breaking Everyone

> **Series:** Cloud Ops, Git, CI/CD, Deployments & FinOps (Phase 2 · Fearless Releases, Monitoring & Recovery)  
> **Mental Model:** Circuit Breakers Inside The Terminal Electrical Panel  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A team ships a major new AI invoice extractor to all 2,000 employees simultaneously on Monday morning; a hidden PDF parsing bug hits 30% of claims and forces a frantic 40-minute full code rollback instead of a 2-second switch flip.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders couple code deployment directly to 100% live user launch, exposing every employee to risky new features or AI workflows simultaneously with zero instant kill switch.
- **Production Rule:** Decouple code deployment from feature release using server-evaluated Feature Flags: ship code dark (OFF), enable for internal testers -> 10% pilot group -> 100% rollout, keep a 2-second kill switch for risky AI or billing paths, and set an expiry date to delete old flags cleanly.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Wrap our new AI invoice workflow behind a server-evaluated Feature Flag stored in Postgres/config: default OFF in Production, support role/email allowlists and percentage rollouts (5% -> 25% -> 100%), allow instant 2-second kill-switch disable without redeploying, and add a cleanup TODO date 30 days post-launch.
```

### Architecture / InfoSec Review Question

> If this new AI or integration feature misfires ten minutes after launch, can Ops turn it OFF globally in five seconds without triggering a full code redeploy?

### Drop-In `AGENTS.md` Rule

- **S06-08:** Put every risky new workflow, AI model swap, or billing change behind a server-evaluated Feature Flag so deployment is decoupled from rollout (pilot -> 25% -> 100%) with an instant kill switch and scheduled flag cleanup.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Big-Bang Monday Launch vs. The Two-Second Circuit Breaker

**Sam:** Picture classic Big-Bang Launch Day! You spend three weeks building a sleek new AI invoice extractor, merge it Monday at nine AM. And instantly turn it ON for all two thousand employees at once! At nine-twelve, German VAT PDFs start throwing errors across Finance! Now everybody scrambles for forty stressful minutes rebuilding and redeploying code just to stop the bleeding!

**Clara:** Great engineering teams separate TWO totally different events: Deploying Code to servers, and Releasing A Feature to humans! Picture the electrical panel inside an airport terminal. Electricians finish wiring a new gate calmly on Tuesday while its circuit breaker stays OFF. When ready, they flip ONLY Gate B4 ON for one test crew, watch the gauges. And if anything sparks, they flip Gate B4 OFF in two seconds flat!

### Act 2: The Four-Stage Gradual Rollout Ladder (Dark -> Pilot -> 25% -> 100%)

**Sam:** Trace how calm a Friday deploy feels using Feature Flags! Stage one: merge the code dark at zero percent! Zero users see it yet, while Staging and Production pipelines prove the build boots cleanly. Stage two: add ten Finance Ops champions to the flag's allowlist so ONLY those ten real staff test live German VAT receipts Monday morning!

**Clara:** Stage three: once your ten champions report smooth results and error logs stay clean. Dial the rollout slider to twenty-five percent of employees for forty-eight hours and watch latency and AI token gauges! Stage four: dial smoothly to one hundred percent. If ANY anomaly spikes at any stage, one click returns the switch to zero percent in two seconds while the rest of the app stays 100% online!

### Act 3: Keep Feature Flags Simple (Start With A Postgres Table, Not Expensive SaaS)

**Sam:** Do we need to buy a twenty-thousand-dollar feature-flag vendor like LaunchDarkly on day one for a five-hundred-user internal app?

**Clara:** Not at all! Unless your company ALREADY pays for a central flag service, ONE tiny Postgres table called feature_flags holding flag_key, enabled boolean, allowed_emails. And rollout_percent cached for ten seconds in Redis works cleanly for years! Just enforce one security rule from Series One. Evaluate security or spending flags STRICTLY on the backend server so nobody can flip a browser flag in DevTools to unlock a beta payout route!

### Act 4: The Hidden Trap: Flag Debt (Always Set A 30-Day Expiry Date)

**Sam:** Wait: watch the one downside of feature flags! If you keep adding flags and never delete old ones after a launch hits one hundred percent. Twelve months later your codebase is packed with forty zombie IF-ELSE branches that confuse both engineers and AI coding agents!

**Clara:** Separate permanent Kill Switches, like disable_autonomous_ai_refunds, from temporary Rollout Flags! Every rollout flag gets a calendar cleanup ticket set thirty days after reaching one hundred percent. Open a tiny cleanup PR deleting the old flag and dead code path cleanly.

**Sam:** Log every production feature-flag toggle straight into your audit_events table with actor ID, old value, new value, and timestamp! When latency suddenly moves at two-ten PM, checking recent flag flips points straight to the cause in ten seconds.

### Act 5: Deploy Boring, Release Boldly

**Sam:** Ship big features dark behind server-checked flags, roll out smoothly from ten pilots to one hundred percent, keep two-second kill switches on risky AI paths. And delete temporary flags after thirty days!

**Clara:** And what if a core code deploy itself breaks outside a feature flag and you need to abort the landing right now? Next in Episode Nine: One-Click Rollbacks and Database Compatibility Rules!
