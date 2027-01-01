# S14 Ep 11: AI Center Of Excellence vs. Federated Builders (Hub-And-Spoke Playbook)

> **Series:** Enterprise AI Governance, Legal, Procurement & Org Playbooks (Phase 4 · Org Design, Training & Red-Teaming)  
> **Mental Model:** City Transit Authority Maintaining Safe Subway Tracks While Every Neighborhood Runs Local Shops  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

Centralized AI Centers of Excellence turn into 6-month ticket queues disconnected from real customer pain, while pure decentralized 'let every team build alone' spawns 40 insecure shadow apps. Clara and Sam lay out the winning Hub-and-Spoke operating model.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Creating either an ivory-tower centralized AI Center of Excellence (slow 6-month intake queue building demos nobody uses) OR pure chaotic decentralization with zero shared auth, gateway, or security guardrails.
- **Production Rule:** Run a lean Hub-and-Spoke model: a tiny central Platform Hub owns paved roads (AI Gateway, SSO/RLS starter templates, `AGENTS.md` packs, eval CI, fast ARB intake), while federated embedded Builders inside Sales, Finance, Ops, and Legal build and own domain workflows directly on those rails.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design a Hub-and-Spoke AI Operating Model for our 500-person enterprise: define the exact 5 paved-road deliverables owned by a lean 3-person central Enablement Hub, define ownership and guardrails for embedded domain builders across Finance/Ops/Sales, and write a clean Graduation Path for handing successful apps to Core Engineering.
```

### Architecture / InfoSec Review Question

> When Finance or Operations builds a high-value AI app using our Hub starter templates, who owns day-two uptime, model upgrades, and security patches once usage crosses 50 daily employees?

### Drop-In `AGENTS.md` Rule

- **S14-11:** Scale corporate AI via a lean Hub-and-Spoke model where a small central Hub builds secure paved roads (`AGENTS.md`, AI Gateway, SSO templates) and federated domain builders ship real business workflows on top.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why Both Pure Central CoEs And Wild-West Decentralization Fail

**Clara:** Welcome to Episode Eleven! Companies swing wildly between two broken AI org structures! First they create a centralized AI Center of Excellence. five smart researchers locked in a separate room with a six-month ticket queue building flashy prototypes that Finance never adopts! Frustrated, leadership swings to the Wild West. letting every department buy random tools alone until InfoSec discovers forty leaky shadow apps!

**Sam:** Hold this mental model: A City Transit Authority Maintaining Safe Subway Tracks While Local Neighborhoods Run Thriving Shops Above! That winning middle ground is the Hub-and-Spoke AI Operating Model!

### Act 2: What The Lean Central Hub Owns (Paved Roads, NOT Department Apps)

**Clara:** Keep your central Hub tiny. two to four platform and security engineers. and ban them from becoming an agency taking random app requests! Their sole job is building PAVED ROADS: one governed AI Gateway, a one-click starter repo wired with corporate Okta SSO and Postgres RLS, your shared company `AGENTS. md` rules and 5-Tier Eval CI, plus twice-weekly live builder office hours!

**Sam:** Using the Hub's pre-cleared starter template gets a Finance builder live in two days instead of fighting SSO for months! Every department gladly chooses the safe road!

### Act 3: What Federated Domain Builders Own (Real Pain & Business Outcomes)

**Sam:** Meanwhile, federated Builder Champions sit right INSIDE Sales Ops, Finance, Legal, Support, and Supply Chain! They know the messy exceptions, customer edge cases, and P&L levers intimately! Using AI coding tools on the Hub's paved starter kit, they ship real pilots in two weeks and measure hard ROI directly!

**Clara:** Host a lively thirty-minute monthly AI Builder Demo Day where Spokes show working five-minute demos and share reusable skills! One killer workflow built in Sales Ops gets cloned cleanly by Customer Success by Friday! Keep a searchable internal gallery of cleared Spoke apps so Finance and Ops spot proven patterns before starting new builds from zero!

### Act 4: The Graduation Contract: When A Spoke Prototype Hands Off To Core Eng

**Clara:** Prevent the biggest corporate handoff fight upfront with a written Graduation Rule! Small internal tools under fifty users stay cleanly with the Spoke Builder on Hub rails! Watch the clear handoff trigger! The instant a proven app crosses fifty daily users, touches external customers, or moves money, Core Engineering adopts it with full on-call SLAs!

**Sam:** Because the Spoke built on the Hub's standard Postgres, SSO, `AGENTS. md`, and offline test suite from day one, Core Engineering can inherit that repo cleanly in one week instead of rewriting spaghetti from scratch! Both sides celebrate Graduation together rather than treating handoff as a political turf battle!

### Act 5: How To Launch Hub-And-Spoke In 30 Days Without New Headcount

**Sam:** You do NOT need twenty new hires to launch this! Start lean with ONE Staff Engineer and ONE Security partner at twenty percent time! Nominate five department builders as founding Spokes, ship your starter repo in week two, and run Demo Day in week four!

**Clara:** Grade your central Hub on two clear metrics: how fast a Spoke goes from idea to cleared pilot, and zero critical security incidents across paved-road apps! Pair Hub office hours with a shared internal Slack channel where Spokes share working templates, saving other teams weeks of repeated setup work!

### Act 6: Takeaway: Tiny Central Hub Owns Rails; Embedded Spokes Ship Value

**Clara:** Lock in Episode Eleven! Keep a tiny central Hub building secure paved rails while embedded domain Spokes ship measurable value fast. backed by a clear Engineering Graduation rule! Next up in Episode Twelve: running a fun, high-impact half-day Corporate AI Red-Team Bash before launch!

**Sam:** Grab our Hub-and-Spoke Charter and App Graduation Rubric inside the Episode Eleven study guide!
