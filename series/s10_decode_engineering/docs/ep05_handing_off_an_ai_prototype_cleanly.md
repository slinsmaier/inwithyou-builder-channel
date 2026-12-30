# S10 Ep 05: Handing Off an AI Prototype to Engineering Without Friction

> **Series:** Decode Engineering: Executive Tech Fluency (Season 1 · Bridging Business & Engineering)  
> **Mental Model:** Handing Over An Architect's Scale Model vs. A Half-Built Shack  
> **Target Runtime:** ~12.0 min

---

## 1. The Workplace Incident

A PM builds an exciting AI prototype in Cursor over a weekend, pastes a zip file in Slack saying '90% done, can Engineering just deploy this to prod by Friday?', and immediately triggers a frosty three-week turf war. Clara reveals why raw prototype dumps backfire and gives the 5-artifact Handoff Kit that makes senior engineers genuinely celebrate business-built prototypes.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Non-technical builders hand Engineering a sprawling AI-generated prototype repo calling it '90% done, just deploy it', containing zero tests, hardcoded demo data, unapproved dependencies, and hidden edge-case gaps.
- **Production Rule:** Frame every AI prototype explicitly as a live interactive specification and deliver a crisp 5-artifact Handoff Kit: (1) 1-page SPEC.md + Non-Goals, (2) 3-minute clickable walkthrough video, (3) explicit Throwaway vs. Harden label, (4) documented business rules + edge-case table, and (5) clean repo with synthetic data only and zero secrets.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Prepare a clean Engineering Handoff Kit from our AI prototype: generate (1) a 1-page SPEC.md separating validated V1 requirements from explicit Non-Goals, (2) a table of every business calculation, role permission, and edge case we discovered with users, (3) an honest list of prototype shortcuts to discard in production, and verify zero real PII or secrets exist in the repo.
```

### Architecture / InfoSec Review Question

> Did the handoff clearly separate validated business behavior from throwaway prototype plumbing, and are zero production secrets or real customer records inside the prototype?

### Drop-In `AGENTS.md` Rule

- **S10-05:** Never hand off an AI prototype to Engineering as '90% production-ready'; deliver a 5-file Handoff Kit (SPEC.md, walkthrough clip, Throwaway vs. Harden intent, business edge-case matrix, and synthetic-only repo) so Engineering owns production architecture cleanly.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Four Words That Trigger An Instant Engineering Turf War

**Clara:** Welcome to Episode Five of Decode Engineering! Today we solve one of the brand-new workplace tensions exploding inside companies everywhere. Handing an AI-built prototype from Product or Ops over to Engineering without starting a turf war.

**Sam:** Picture this exact Slack message! A sharp Product Manager spends Saturday building a gorgeous clickable workflow app in an AI coding tool. Monday morning she drops the GitHub link in #eng-platform saying: 'Hey team, I already built ninety percent of this! Can you just wire Okta and push it to production by Friday?'

**Sam:** Instantly the Staff Engineer bristles and replies: 'We cannot deploy random unreviewed AI code into our production stack; this is going to take four weeks to rewrite.' Both people walk away frustrated thinking the other team does not get it!

**Clara:** Neither person had bad intent! The clash happened because of ONE framing mistake. Picture handing a structural engineer a cardboard scale model of a new office lobby and saying 'Just pour concrete inside this cardboard by Friday!' Engineers LOVE a clear scale model showing exact layout and user behavior. They rightly refuse to turn cardboard walls into a load-bearing skyscraper!

### Act 2: Why '90% Done' Prototype Code Usually Costs MORE To Patch Than Rebuild

**Sam:** Help business leaders see through an engineer's eyes for thirty seconds! Why is starting fresh inside the company's existing stack often FASTER than trying to salvage weekend prototype code?

**Clara:** Four real technical reasons! First, framework mismatch: your AI tool scaffolded a standalone Next.js plus SQLite app, while Engineering already maintains a hardened Go or Python platform with corporate SSO, Postgres pooling, logging, and deployment pipelines built in! Second, unapproved packages: the prototype pulled forty npm libraries that failed security scanning. Third, zero tests and browser-side business rules. Fourth, untangling tangled prototype code takes LONGER than rebuilding cleanly from a crisp visual spec!

### Act 3: The 5-File Handoff Kit That Makes Engineers Celebrate Your Prototype

**Sam:** Flip the script! What five exact artifacts turn a weekend AI prototype into the BEST product handoff an engineering team has ever received?

**Clara:** Artifact one: a crisp one-page SPEC.md stating the user problem, success metric, exact V1 scope, and explicit Non-Goals! Artifact two: a three-minute screen-recorded walkthrough video narrating the happy path AND showing user feedback you already gathered from five internal testers! Artifact three is the magic sentence that melts all ego: state explicitly up top, 'This prototype is a disposable interactive spec meant to clarify behavior. Throw away every line of code if rebuilding on our platform is cleaner!'

**Sam:** Artifact four: a plain-English Business Rules and Edge-Case Matrix listing exact dollar caps, user roles, rounding rules. And 'what happens when X fails' behaviors discovered during testing! Artifact five: a clean repository containing strictly fake synthetic sample data and ZERO real customer PII or copied production API keys!

### Act 4: The Opening Sentence That Transforms The Kickoff Meeting

**Sam:** Listen to the difference between those two Monday morning Slack openers! Bad opener: 'I already built ninety percent of this over the weekend, just push it live.' Winning opener: 'I built a clickable mockup with dummy data and tested it with eight Finance ops users. Here is a three-minute clip showing the exact workflow they approved, our edge-case table, and the throwaway repo. Can we pair for twenty minutes on the cleanest way to build this on your production rails?'

**Clara:** Engineers HATE ambiguous ten-page Word PRDs where requirements keep changing mid-sprint! Handing them a user-validated clickable model PLUS an explicit invitation to own the real architecture eliminates eighty percent of requirements ambiguity on Day One!

### Act 5: When Prototype Code CAN Be Kept (The Three Strict Conditions)

**Sam:** Wait: what if a business builder actually DID follow our Series One through Five rules. And wants Engineering to harden and merge their branch instead of starting from scratch? When does code survive handoff?

**Clara:** Code graduates directly when ALL three conditions hold! One: you started from Engineering's official Golden Template repository rather than a random blank scaffold. Two: you kept the approved database, auth, and AGENTS.md rules from commit one. Three: your pull request is small, clean, and already passes CI lint, schema checks, and automated authorization tests!

### Act 6: The 20-Minute Joint Handoff Walkthrough Agenda

**Clara:** Run ONE twenty-minute Handoff Kickoff instead of three vague meetings! Minutes one to five: click through the prototype showing what real users loved and what you already cut. Minutes six to ten: walk through your Edge-Case and Roles Matrix covering approvals, permissions, and downstream integrations.

**Sam:** Minutes eleven to fifteen: let the Engineering Lead make the Keep-versus-Rebuild call openly with zero ego! Minutes sixteen to twenty: lock Slice One's delivery date and agree on one shared Slack channel for quick five-minute product questions during the build!

### Act 7: Stay Engaged As Product Owner Through Slice One Testing

**Sam:** One last trust builder after handoff: do NOT toss the five-file kit over the wall and vanish for three weeks! Whenever Engineering drops a Staging preview link for Slice One, jump in within twenty-four hours. Test the real edge cases with two pilot users, and give crisp prioritized feedback.

**Clara:** Fast, decisive twenty-four-hour feedback on Staging previews turns you into Engineering's favorite business partner in the entire company!

### Act 8: Hand Over Scale Models, Ship Real Skyscrapers Faster

**Sam:** Drop '90% done' forever! Hand over a validated scale model with the Five-File Handoff Kit, let Engineering choose rebuild versus harden cleanly. And watch your projects ship twice as fast with zero friction!

**Clara:** Grab our ready-to-paste Five-File Engineering Handoff Kit template and AI Handoff Prompt inside the companion Markdown guide. Build fast in foam, hand off cleanly, and launch real steel together. See you in Episode Six of Decode Engineering!
