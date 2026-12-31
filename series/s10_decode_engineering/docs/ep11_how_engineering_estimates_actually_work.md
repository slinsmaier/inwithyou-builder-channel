# S10 Ep 11: Why Engineering Estimates Slip (Cone of Uncertainty & Spike Tickets)

> **Series:** Decode Engineering: Executive Tech Fluency (Season 1 · Bridging Business & Engineering)  
> **Mental Model:** Remodeling a 1920s House Before Opening the Drywall  
> **Target Runtime:** ~5.2 min

---

## 1. The Workplace Incident

A business leader asks how long a new billing integration will take, hears 'probably three weeks' in a hallway chat, and puts that date on the board slide. Six weeks later the team is still wrestling with undocumented NetSuite tax rules and trust evaporates. Clara decodes why software estimation behaves like opening drywall in a 1920s house, and gives leaders the exact three-step habit (Spikes, P50/P90 ranges, and Scope Dial) that turns fuzzy guesses into credible commitments.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Treating an AI builder's 40-minute prototype or an engineer's off-the-cuff hallway guess as a firm production launch date before inspecting legacy APIs, edge cases, and compliance gates.
- **Production Rule:** Fund a timeboxed 2-day Discovery Spike before locking external dates, ask for a P50 likely date plus a P90 safe commitment range, and keep one flexible Scope Dial (must-have vs. Phase 2) agreed upfront.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Break this project into known work versus hidden-wall unknowns (legacy API quirks, data edge cases, auth, migration, compliance). Propose a 2-day Discovery Spike checklist that eliminates the top three schedule risks before we commit to a launch date.
```

### Architecture / InfoSec Review Question

> Was this target launch date anchored after a real Discovery Spike on live sandbox APIs and data samples, or was it committed before checking integration and security unknowns?

### Drop-In `AGENTS.md` Rule

- **S10-11:** Never convert an unverified estimate or fast AI prototype into a firm external launch date. Run a timeboxed Discovery Spike first, communicate P50 and P90 ranges explicitly, and define a pre-approved Scope Dial for schedule safety.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Hallway Estimate That Landed on a Board Slide

**Clara:** Welcome to Episode Eleven of Decode Engineering! Today we untangle the single biggest source of friction between business leaders and engineering teams. Why software estimates slip, and how to get dates you can actually take to the board.

**Sam:** Every executive has lived this exact moment. You ask an engineer in the hallway how long a new NetSuite invoice sync will take. They squint and say, probably three weeks. You put three weeks on the Q3 board deck, and seven weeks later nothing has shipped!

**Clara:** Picture our mental model: Remodeling a 1920s House Before Opening the Drywall. If a contractor quotes a bathroom remodel from the driveway without opening the walls, they assume clean modern copper pipes. The day they swing the hammer, they find rusted galvanized plumbing and cloth wiring from 1924!

### Act 2: Why Software Looks Like Plumbing Behind Walls

**Clara:** Engineers call this physics the Cone of Uncertainty. On Day One, before anyone inspects the legacy database or tests the vendor sandbox, estimates routinely swing by four X in either direction! Not because engineers are lazy or hiding work. Because software is never identical factory assembly. You are wiring brand-new logic into ten-year-old pipes.

**Sam:** AI coding tools actually make this optical illusion even sharper! A PM builds a gorgeous working prototype in Cursor over a weekend using fake JSON data. Everyone assumes the real version takes five days. Then Engineering opens the drywall and discovers four EU VAT edge cases, broken ERP webhooks, and a SOC2 audit requirement!

**Clara:** The happy path is always twenty percent of the calendar time. The other eighty percent is dirty data, permission checks, failure retries, and vendor sandbox surprises.

### Act 3: The 2-Day Discovery Spike That Saves Six Weeks

**Sam:** So when I genuinely need a credible launch date for a sales kickoff or customer contract, what is the smarter habit?

**Clara:** Ask for a two-day Discovery Spike before anyone names a calendar date! A Spike is a tiny, timeboxed inspection ticket with one job: open the drywall. The engineer authenticates to the real NetSuite sandbox, pulls fifty ugly production records, checks the InfoSec gate, and writes a half-page findings note.

**Sam:** Spending forty-eight hours up front shrinks a wild four-X guess down to a tight twenty-percent window! That single habit beats six weeks of awkward status meetings.

### Act 4: P50 vs. P90 Dates and the Pre-Agreed Scope Dial

**Clara:** Next, stop asking for one single number! When you force one date, engineers usually give you their P50 estimate, meaning a fifty-fifty coin flip if zero surprises appear. Take a coin-flip date to a customer launch and you miss half the time!

**Sam:** Ask for two explicit dates instead. P50 is the internal team pace if pipes are clean, say four weeks. P90 is the high-confidence external commitment with real room for one nasty surprise, say six weeks! You push internally for four and promise customers six.

**Clara:** And always lock a Scope Dial on Day One! Agree upfront which features are Must-Ship for launch versus Phase Two nice-to-haves. If a surprise hits in Week Three, you do not silently slip the date or skip security tests. You turn the Scope Dial down cleanly and ship the core on time!

### Act 5: Hallway Guessing vs. Spike-Backed Commitments

**Sam:** Notice what happens to executive trust the instant you run Spike, P50/P90, and Scope Dial! Engineers stop padding estimates defensively because ranges are respected. Business leaders stop getting blindsided two days before launch!

**Clara:** Even with AI coding tools accelerating raw typing speed by two X, never cut the Spike! Faster drywall tools still cannot see rusted pipes before you look inside the wall.

### Act 6: Fund the Spike, Publish Ranges, Protect Trust

**Sam:** Never lock an external date from a hallway guess or a weekend prototype! Run a two-day Spike, separate internal P50 from external P90, and pre-agree your Scope Dial.

**Clara:** Grab our Episode Eleven Spike Checklist in the guide. Next in Episode Twelve, we walk straight into a Sev-1 Incident War Room and show how business leaders actually help instead of slowing responders down!
