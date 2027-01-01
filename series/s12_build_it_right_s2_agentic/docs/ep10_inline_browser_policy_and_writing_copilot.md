# S12 Ep 10: Blueprint 26: Inline Browser-Extension Compliance & Writing Evaluator

> **Series:** Build It Right S2: Agentic & Vertical AI Apps (Season 2 · Embedded Semantic Micro-Apps)  
> **Mental Model:** Quiet Copy Editor Leaving Sticky Flags In The Margin Without Touching Your Pen  
> **Target Runtime:** ~7.2 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Sales reps and marketers accidentally paste unapproved ROI guarantees, restricted customer names, or compliance violations into Gmail, LinkedIn, and Google Docs before Legal ever sees them. Inspired by Shubham Saboo's awesome-llm-apps (`needle` and `ripple`), Clara and Sam build a fast, non-intrusive browser evaluator that waits for typing pauses, highlights risky passages first, and never mutates text without an explicit click.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Firing an LLM API call on every single keystroke (burning tokens and flashing latency), shipping vendor API keys inside extension JavaScript, or silently rewriting paragraphs while the employee is mid-sentence.
- **Production Rule:** Use a 1.5-second typing-pause debounce sending only the changed paragraph diff to an authenticated company backend (zero API keys in the browser extension), run a single-pass structured evaluator returning exact character offsets and policy IDs, highlight flagged spans first, and apply fixes strictly on explicit user click.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Build our internal Compliance Writing Extension modeled on `needle` and `ripple` from Shubhamsaboo/awesome-llm-apps: (1) trigger after a 1500ms typing pause sending only paragraph diffs to our SSO-authenticated backend with zero extension API keys, (2) return strict JSON span offsets + policy clause citations + optional rewrite, (3) highlight risky phrases first and NEVER mutate DOM text until the user explicitly clicks Apply, and (4) restrict host_permissions to approved company domains only.
```

### Architecture / InfoSec Review Question

> Does our Chrome extension request the wildcard all-URLs permission read access across employees' personal banking tabs, or is it locked strictly to corporate domains with zero persistent draft logging?

### Drop-In `AGENTS.md` Rule

- **S12-10:** In embedded browser writing copilots, trigger on debounced diffs via an authenticated server proxy, scope `host_permissions` strictly to approved work domains, highlight affected spans first, and never mutate user text without an explicit click.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [needle](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_llm_apps/needle) — Embedded single-pass semantic evaluator triggering on typing pauses, highlighting affected spans first, and never mutating user documents without an explicit click
- [ripple](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_llm_apps/ripple) — Diff-and-context live writing assistant streaming targeted suggestions to a lightweight local/private backend without intrusive cursor hijacking

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Stopping Unapproved Claims Before Send

**Clara:** Welcome to Episode Ten of Build It Right Season Two! Today we build Blueprint Twenty-Six: an Inline Browser-Extension Compliance and Writing Evaluator! This design is directly inspired by `needle` and `ripple` inside Shubham Saboo's `awesome-llm-apps` repository.

**Sam:** Every week, well-meaning sales reps type forbidden promises into emails and proposals! Things like 'guaranteed 99.999 percent uptime,' naming an NDA customer without permission, or quoting outdated pricing! Nobody copies every email into a separate compliance portal! Legal wants a quiet Chrome extension that flags risky sentences right inside Gmail and Google Docs!

**Clara:** Hold this mental model: A Quiet Copy Editor Leaving Sticky Flags In The Margin Without Ever Grabbing Your Pen! The second an AI plugin hijacks your cursor and rewrites your paragraph mid-thought, employees uninstall it in sixty seconds!

### Act 2: Debounced Diff Triggering (Why Keystroke Calls Melt Budgets)

**Sam:** Watch how naive prototypes blow up on day one! They attach an event listener to every keystroke and re-send the entire three-page email on every letter typed! Following `needle` and `ripple`, we wait for a crisp 1.5-second typing pause, hash each paragraph, and send ONLY the single modified paragraph plus a tiny context window!

**Clara:** Layer a fast hybrid check on our backend! First: instant deterministic rules catch exact banned customer names, SSN patterns, and forbidden legal phrases in two milliseconds for zero cents! Second: a single-pass fast LLM evaluates subtle tone or implied SLA guarantees and returns strict JSON character offsets plus the exact policy ID!

### Act 3: Highlight First, Stream Suggestion, Click To Mutate

**Clara:** Here is the golden UX invariant from `needle` and `ripple`: First, render a calm amber underline on the exact risky clause! Second, when the writer hovers or clicks that flag, show the one-line policy reason and a suggested clean rewrite! Third, NEVER mutate a single character in the editor until the human explicitly clicks Apply, and preserve native browser Undo!

**Sam:** Legal loves that rule too! The employee stays the conscious author of every outgoing sentence. If they override a warning on a custom deal, they click 'Legal Waiver Approved' with a quick note!

### Act 4: Browser Extension InfoSec: Zero Keys & Narrow Domain Scope

**Sam:** Every CISO panics when they hear 'Chrome extension,' and for great reason! Never put an OpenAI or Gemini API key inside extension code, because anyone can right-click Inspect and steal it! And NEVER put the wildcard all-URLs permission in `manifest. json`, or your compliance tool can read an employee's personal bank login!

**Clara:** Lock `host_permissions` strictly to approved work origins like `mail. google. com`, `docs. google. com`, and your CRM hostname! Authenticate via short-lived corporate SSO cookies to your own backend proxy, process paragraph diffs strictly in memory, and store ZERO raw email bodies in database logs!

### Act 5: Policy Updates Without Re-Publishing Through the Chrome Web Store

**Sam:** Smart operational trick: never hardcode Legal's banned-claims list inside the Chrome extension bundle! Chrome Web Store reviews can take days! Keep the policy rulebook versioned on your backend server so when Legal adds a new NDA client at ten AM, every employee's extension enforces it by ten-oh-one!

**Clara:** And give every backend check a strict two-second timeout! If Wi-Fi drops on an airplane, the extension silently backs off and NEVER lags or freezes the user's keyboard!

### Act 6: Metrics That Prove Value Without Spying On Employees

**Clara:** For telemetry, log ONLY aggregated counts: rule ID `NDA_NAME_04` triggered twelve times, accepted ten times, dismissed twice! Zero raw text! If any rule crosses a forty percent dismiss rate, Legal knows that rule is too noisy and tightens it on Friday!

**Sam:** IT pushes the private extension cleanly via Chrome Enterprise force-install to Sales and Comms laptops, with zero manual setup and instant one-click rollback!

### Act 7: Takeaway: Quiet, Scoped, Click-Only Assistance

**Clara:** That is Blueprint Twenty-Six! Wait for typing pauses, send only paragraph diffs to an SSO proxy, lock extension domains tightly, highlight first, and NEVER invade the user's text without an explicit click! Next up: Blueprint Twenty-Seven, building a live Deep Research Account Dossier Canvas!

**Sam:** Check the Episode Ten study guide for the Manifest V3 template, `needle` and `ripple` links, and our ARB security checklist!
