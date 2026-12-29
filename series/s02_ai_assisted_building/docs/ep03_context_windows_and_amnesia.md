# S02 Ep 03: Context Windows, Compaction & Agent Amnesia

> **Series:** AI-Assisted Building & Context Engineering (Phase 1 · Blueprint Before Concrete)  
> **Mental Model:** The Workbench Desk Surface Limit  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

On hour three of building an internal pricing tool inside one giant chat thread, a Strategy analyst asks the agent to add a discount column. The agent happily adds the column and silently deletes the SSO check it wrote on turn five because the old conversation was compacted out of its working desk.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders run forty-turn marathon chats until the model's context window fills with noisy logs and old errors, triggering silent compaction that drops early security and business constraints.
- **Production Rule:** Treat the context window like a physical workbench surface. Keep permanent rules in repo files (`SPEC.md`, `AGENTS.md`), open a fresh chat thread for every vertical slice, and pass only the relevant files.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before starting this new slice, read SPEC.md and AGENTS.md only. Summarize the three non-negotiable rules that apply to this change before touching any code.
```

### Architecture / InfoSec Review Question

> How do you prevent long AI coding sessions from silently regressing security checks or business rules established earlier in the build?

### Drop-In `AGENTS.md` Rule

- **S02-03:** Start a clean conversation thread per vertical slice, anchor every turn to repo-stored SPEC.md and AGENTS.md, and run automated regression checks after each edit.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Hour-Three Security Disappearance

**Sam:** Picture a Strategy analyst three hours into one giant marathon chat thread building a regional pricing calculator. Turn five wired corporate SSO cleanly. Turn forty-two asked for one extra discount column.

**Sam:** The discount column worked great, and somehow the SSO login check vanished completely. Why do coding agents feel brilliant on turn three and strangely forgetful by turn forty?

**Clara:** Because an AI coding agent does not have human long-term memory. Every time you press send, it re-reads one finite bundle of text called its context window. When that bundle gets crowded, older details blur or get trimmed away.

### Act 2: The Workbench Desk Surface Limit

**Clara:** Picture a physical wooden workbench inside our architect's studio. The context window is the flat top of that desk. Every prompt, error dump, and file the agent reads lays another thick binder onto the surface.

**Sam:** So by turn thirty, my desk is buried under ten failed stack traces, three old UI experiments, and four huge JSON files. Where does my original security rule from turn five go?

**Clara:** Two things happen. First, even before the desk overflows, attention gets diluted across the clutter. Second, once the desk fills up, the tool runs compaction: an automatic summary that sweeps old pages off the desk to make room.

**Sam:** And that automatic summary says something vague like, we added auth earlier, dropping the exact rule that managers cannot edit another region's prices.

### Act 3: Signal vs. Noise on the Desk

**Clara:** Many builders hear that modern models hold hundreds of thousands of tokens and assume they can dump everything into one endless chat. Bigger desks still turn useless when covered in trash.

**Sam:** So if I want sharp code on every turn, what actually belongs on the workbench?

**Clara:** Only three clean items. First, your permanent rule files: SPEC.md and AGENTS.md. Second, the two or three code files directly involved in today's task. Third, one tight description of the exact slice you want built right now.

**Sam:** Which means stop pasting five hundred lines of terminal logs when only the final five error lines explain what broke.

### Act 4: The Fresh-Thread Reset Habit

**Sam:** Starting a brand-new chat thread feels scary to non-engineers. We worry the AI will forget everything we already built together.

**Clara:** That fear only exists when your project knowledge lives inside chat history. Once your rules live in SPEC.md and your working code lives in the repository, a fresh thread is a superpower.

**Clara:** Here is the clean handoff ritual. Finish one small feature, ask the agent to update a short PROGRESS.md note, save a Git commit, and open a fresh thread for the next feature. Every new thread begins with a spotless desk.

**Sam:** Plus fresh threads run faster, cost fewer tokens, and stop the agent from copying dead code patterns from an error you fixed two hours ago.

### Act 5: When to Clear Mid-Task

**Sam:** Give me three unmistakable signals that tell me to wipe the workbench and start fresh right now.

**Clara:** Trigger one: you just finished one feature and are switching to another part of the app. Trigger two: the agent failed to fix the same bug twice in a row. Trigger three: your tool displays a context compaction warning.

**Sam:** Trigger two saves hours every week. Once an agent gets stuck on a wrong theory, fresh eyes in a clean thread solve the bug in thirty seconds.

**Clara:** Just paste the exact failing error message and the two files involved into the clean thread. Leave the failed history behind.

### Act 6: The Three-Rule Read-Back Prompt

**Clara:** Start every fresh thread with one five-second check. Tell the agent: read SPEC.md and AGENTS.md, summarize the three non-negotiable rules that apply to this slice, and only then propose your edit plan.

**Sam:** If the read-back misses a rule, you catch it before a single file changes. Next in Episode Four, we write the exact AGENTS.md jobsite rules you can post on every repo wall.
