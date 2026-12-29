# S02 Ep 01: Why Vibe-Coding Breaks Inside Real Companies

> **Series:** AI-Assisted Building & Context Engineering (Phase 1 · Blueprint Before Concrete)  
> **Mental Model:** The Architect's Drafting Table & General Contractor  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

A Regional Operations manager spends a weekend vibe-coding a slick vendor onboarding tool with an AI coding agent. The demo wins applause on Monday morning, and by Wednesday afternoon IT shuts it down because the agent improvised flat-file storage, fake login checks, and hardcoded vendor credentials.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Coding agents optimize for the fastest working demo on localhost, so they silently fill every blank in your prompt with fragile defaults: mock auth, local JSON files, loose permissions, and zero error handling.
- **Production Rule:** Treat the AI as a fast General Contractor, never as the building architect. Hand it an explicit four-box blueprint covering users, data rules, security boundaries, and failure modes before asking for a single screen.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before writing any code, list every assumption you would have to make about authentication, data storage, user permissions, and failure recovery. Stop and ask me to confirm each decision first.
```

### Architecture / InfoSec Review Question

> Which architectural defaults did the AI coding tool choose on its own, and where is the written spec proving a human reviewed them?

### Drop-In `AGENTS.md` Rule

- **S02-01:** Never scaffold application code from a vague feature prompt; list all unspecified auth, data, and error-handling assumptions and require builder sign-off first.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Monday Demo That Died on Wednesday

**Sam:** Welcome back to the studio. Picture a Regional Operations manager who spent last weekend building a vendor onboarding portal with an AI coding tool. No engineers, zero ticket queue, and a live working demo by Monday morning.

**Sam:** The VP applauded on Monday. By Wednesday afternoon, corporate IT shut the server down and flagged a security incident. Why does vibe-coding feel effortless at home and explode inside a real company?

**Clara:** Because a weekend side project only has to impress one person on localhost. A corporate app sits inside an organization with audits, shared data, and real budgets. Every blank you leave in a prompt gets filled by the AI's fastest guess.

**Sam:** And the tricky part is the AI never raises its hand to tell you it made a guess. It just smiles and prints a green check saying your app is ready.

### Act 2: The Architect's Table & General Contractor

**Clara:** For this whole series, hold onto one physical picture. You sit at the Architect's Drafting Table. Your AI coding agent is a blazing-fast, hyper-literal General Contractor.

**Sam:** Wait. If I walk onto a construction site and tell a crew, build me a nice three-story office by Friday, they will start pouring concrete in ten minutes.

**Clara:** Exactly right. A contractor never stops to ask where fire exits belong unless the blueprint requires them. Coding agents do the same thing. They optimize for a smiling screenshot right now, so they improvise plumbing, locks, and load-bearing walls silently.

**Sam:** Look at our Operations manager's vendor portal. The AI picked three silent defaults. It saved vendors to a local JSON file, checked login in browser code, and pasted a secret key into frontend JavaScript.

**Clara:** On her laptop, every click worked cleanly. Inside the company network, any employee could inspect the browser tab, copy that secret key, and pull every vendor bank record.

### Act 3: The Three Silent Traps of Vibe-Coding

**Clara:** When we audit stalled corporate AI prototypes, the same three traps show up almost every single week. First, demo storage. The agent saves records in memory or a local file that wipes clean on the next deploy.

**Sam:** Second, cosmetic security. The agent hides the Approve button for junior staff inside the screen layout, while leaving the real backend endpoint wide open to anyone on the company network.

**Clara:** And third, silent prompt drift. On prompt twelve, you ask the agent to add a CSV export. While editing three files, it quietly deletes your spending cap check from prompt four because that older rule fell out of its active focus.

**Sam:** Every non-engineer using Cursor, Claude Code, or Antigravity knows that exact feeling. You fix one bug on screen three, and two features from yesterday mysteriously break. It turns into endless whack-a-mole.

### Act 4: Vibe-Coding vs. Spec-Driven Building

**Sam:** Hold on. Does fixing this mean non-engineers have to go learn TypeScript syntax and read every single line the agent writes?

**Clara:** Not at all. An architect does not weld steel beams by hand, yet the architect owns every structural decision on the drawing. Your job is controlling context, constraints, and verification in plain English.

**Clara:** Vibe-coding starts by asking for a shiny screen and chasing bugs afterward. Spec-driven building starts with a one-page blueprint, explicit standing orders, small vertical slices, and plain-English checks that prove nothing broke.

**Sam:** And ironically, spending twenty minutes on the blueprint saves four days of circular debugging and three weeks of InfoSec back-and-forth.

### Act 5: The Four-Step Builder Loop

**Clara:** Here is the repeatable four-step loop we will master across these twenty episodes. Step one: write a crisp one-page spec before prompt one. Step two: pin permanent rules in an AGENTS.md file on the jobsite wall.

**Clara:** Step three: build one thin vertical slice at a time instead of scaffolding twelve screens at once. Step four: run automated plain-English acceptance tests before moving to the next slice.

**Sam:** Plus saving a clean Git checkpoint after every verified slice, so if the contractor ever knocks down the wrong wall, you rewind in two seconds.

**Clara:** In Series One, you learned how the Private Central Bank rooms work. In Series Two, you learn how to manage the AI crew building those rooms day to day.

### Act 6: Your Day-Zero Interrogation Prompt

**Sam:** Before we wrap Episode One, what is the single prompt a listener can paste into Cursor, Claude Code, or Antigravity today to stop silent guesswork?

**Clara:** Paste this line at the bottom of your very first prompt. Before writing any code, list every assumption you would have to make about authentication, data storage, permissions, and failure recovery, and wait for my sign-off first.

**Sam:** Force the contractor to read the blueprint before touching the saw. Next up in Episode Two, we lay out the exact four-box one-page spec you can write in ten minutes.
