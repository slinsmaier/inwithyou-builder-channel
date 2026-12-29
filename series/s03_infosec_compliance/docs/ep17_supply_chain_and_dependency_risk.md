# S03 Ep 17: Open-Source Dependencies & Supply-Chain Attacks

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 4 · Threat Modeling & Incident Readiness)  
> **Mental Model:** Inspecting Every Crate Entering the Terminal  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

An internal web app pulls in six hundred indirect npm sub-packages from just twelve top-level dependencies. When a critical remote vulnerability hits one buried PDF helper library, nobody notices for four months because automated security alerts were never turned on.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Coding agents install heavy convenience libraries without checking transitive dependencies, leaving unpinned versions and unpatched CVEs sitting quietly in production for months.
- **Production Rule:** Commit your lockfile (`package-lock.json` / `poetry.lock`), keep direct dependencies minimal and mainstream, enable automated GitHub Dependabot or Snyk alerts, and patch critical CVEs within corporate SLA windows.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our package manifest and lockfile: list direct dependencies, flag any unused or unmaintained libraries we can remove, run npm audit or pip-audit, and verify lockfiles are committed cleanly.
```

### Architecture / InfoSec Review Question

> How are third-party open-source vulnerabilities detected in this repository, and what is your process for patching critical CVEs?

### Drop-In `AGENTS.md` Rule

- **S03-17:** Commit exact dependency lockfiles, run vulnerability audits before release, minimize new libraries, and patch critical CVEs promptly.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Twelve Packages That Quietly Imported Six Hundred

**Sam:** An internal Operations web app listed only twelve clean libraries in its package file. When Security ran a dependency scan four months after launch, they found six hundred hidden sub-packages sitting inside the build. One buried PDF parser had a critical security flaw.

**Sam:** Wait: how did twelve normal packages quietly drag in six hundred pieces of stranger code nobody even typed into a prompt?

**Clara:** Because each library you install imports ten helper libraries of its own, which import ten more. Security engineers call those transitive dependencies, and watching them is what software supply-chain security is all about.

### Act 2: Inspecting Every Crate Entering the Terminal

**Clara:** At Airport Customs, every cargo plane hands over a complete manifest listing every single crate and inner box onboard. In software, your package lockfile and SBOM, Software Bill of Materials, act as that exact cargo manifest.

**Sam:** So committing your lockfile, like package-lock dot JSON or uv dot lock, pins every sub-package. Staging, production, and every teammate install the exact tested versions, never a surprise update pushed last night.

**Clara:** Hackers frequently hijack a maintainer's open-source account and slip malware into a minor Tuesday patch release. A committed lockfile plus automated vulnerability alerts stop silent poisoned updates cold.

### Act 3: Understanding CVEs & Patch SLAs Without Panic

**Sam:** Wait: the moment I turn on Dependabot in GitHub, sometimes twenty warning badges pop up at once. How do I tell a real five-alarm fire from low-priority noise?

**Clara:** Every known vulnerability carries a standard ID called a CVE and a severity rating: Critical, High, Medium, or Low. Drop everything for Critical flaws inside live server packages. Fix High flaws within one to two weeks, and bundle Medium warnings into monthly cleanups.

**Sam:** And check whether the flagged package actually runs on our live production server or only formats text on my laptop. That single question cuts alert panic in half.

### Act 4: The Three Habits That Keep Your Supply Chain Clean

**Clara:** Three habits keep supply-chain maintenance tiny. Habit one: keep your direct dependency list lean and mainstream, refusing random one-maintainer libraries. Habit two: always commit your lockfile. Habit three: turn on GitHub Dependabot security alerts and automatic patch pull requests.

**Sam:** When Dependabot opens a one-line security upgrade PR and your automated tests turn green in thirty seconds, you click Merge and stay compliant in under a minute.

**Clara:** Remember: coding agents love to install a whole library just to format one date string. Telling your agent to use built-in standard features eliminates dozens of risky packages up front.

### Act 5: Watch License Risk Inside Open-Source Crates Too

**Sam:** Quick reminder for corporate Legal teams too: open source does not always mean free for commercial software. Stick to permissive licenses like MIT, Apache 2.0, and BSD. Avoid restrictive copyleft licenses like AGPL unless Legal signs off.

**Clara:** A two-second automated license scanner in your pull request workflow catches restricted crates before they ever merge into main. Your Legal team will thank you on launch day.

**Sam:** Security vulnerabilities and software licenses checked automatically on every pull request. Zero surprise last-minute blockers from Legal or Security.

### Act 6: Your Supply-Chain Hygiene Prompt

**Clara:** Run this check once a month and before every release. Audit our dependency manifest and lockfile, run the security vulnerability scanner, flag any unused or non-MIT/Apache packages, and propose minimal safe patches.

**Sam:** Inspect every crate at the dock. Next in Episode Eighteen, we run the playbook nobody hopes to use yet every owner must know: what to do in the first thirty minutes of a real security incident.
