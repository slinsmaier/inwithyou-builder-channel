# S12 Ep 06: Blueprint 22: Least-Privilege Multi-MCP DevOps & On-Call Copilot

> **Series:** Build It Right S2: Agentic & Vertical AI Apps (Season 2 · Least-Privilege MCP Routers & Autonomous QA)  
> **Mental Model:** Hospital Specialist Referral Desk Giving Each Doctor Only Their Own Instruments  
> **Target Runtime:** ~8.2 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

When alerts fire at 2 AM or pull requests pile up before release, engineers waste 40 minutes tab-hopping across Datadog, GitHub, PagerDuty, Jira, and AWS CloudWatch. Connecting all 6 MCP servers to one single mega-agent creates massive schema bloat and catastrophic blast radius if a tool call goes wrong. Inspired by Shubham Saboo's awesome-llm-apps (`multi_mcp_agent_router`, `openai_remote_mcp_bridge`, and `ai_pr_review_agent_team`), Clara and Sam build a Least-Privilege Multi-MCP DevOps Copilot.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Mounting 6 different MCP servers (GitHub, AWS, Datadog, PagerDuty, Jira, Slack) with broad write tokens onto one giant agent, causing 120-tool schema confusion, context overflows from giant log dumps, and dangerous accidental mutations.
- **Production Rule:** Use a Least-Privilege Intent Router + Bounded MCP Bridge: (1) classify intent first (`Incident Triage`, `Security Audit`, `PR Verification`) and mount ONLY the 1–2 read-only MCP servers needed for that specialist, (2) allowlist exact safe tool names (`--tools`), truncate every raw log/diff payload to 4KB, and cap tool calls at 8 per turn, (3) run scheduled PR QA teams strictly read-only with a shared `review_id` verdict store, and (4) output local/Slack fix PR drafts requiring human merge.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design our Multi-MCP DevOps & On-Call Copilot based on `multi_mcp_agent_router`, `openai_remote_mcp_bridge`, and `ai_pr_review_agent_team` in Shubhamsaboo/awesome-llm-apps: (1) lightweight intent router isolating Triage, Security, and PR-QA specialists, (2) strict `--tools` allowlist with read-only credentials only, (3) 4KB bounded tool output truncation + 8-call turn budget + keyless `--list-tools` audit mode, and (4) shared verdict store bridging multi-step QA drafts before human approval.
```

### Architecture / InfoSec Review Question

> Does our DevOps MCP copilot hold zero production write, restart, or GitHub merge permissions, and how do we prevent one huge stack trace from blowing out context or looping across all 6 connected MCP servers?

### Drop-In `AGENTS.md` Rule

- **S12-06:** Never attach all corporate MCP servers to one mega-agent. Route intent to least-privilege specialists mounting only read-only allowlisted tools with bounded payload truncation, hard call budgets, and human-approved drafts for any change.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [multi_mcp_agent_router](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/mcp_ai_agents/multi_mcp_agent_router) — Intent router mounting ONLY the exact MCP servers needed by each specialist role to minimize schema bloat and blast radius
- [openai_remote_mcp_bridge](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/mcp_ai_agents/openai_remote_mcp_bridge) — Paginated tool discovery, --tools allowlisting, bounded model-safe tool outputs, hard per-turn tool-call budgets, and keyless --list-tools
- [ai_pr_review_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/multi_agent_apps/agent_teams/ai_pr_review_agent_team) — Strict PM -> Engineer -> Reporter read-only external bot team bridged via a shared verdict store keyed by review_id

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Cutting 2 AM On-Call Triage From 40 Minutes to 4

**Clara:** Welcome to Episode Six of Build It Right Season Two! Today we build Blueprint Twenty-Two: a Least-Privilege Multi-MCP DevOps and On-Call Copilot! This design distills three rock-solid implementations from Shubham Saboo's open-source `awesome-llm-apps`. `multi_mcp_agent_router`, `openai_remote_mcp_bridge`, and `ai_pr_review_agent_team`.

**Sam:** At two AM when checkout latency spikes, your on-call engineer opens six browser tabs: Datadog logs, GitHub recent deploys, PagerDuty history, AWS metrics, Jira incidents, and Slack! Putting an MCP copilot right in Slack that correlates those signals in sixty seconds sounds magical. Until someone hands ONE giant agent admin keys to ALL six MCP servers and watches it pick the wrong tool or accidentally restart the primary database!

**Clara:** Picture our mental model: A Hospital Specialist Referral Desk Giving Each Doctor Only Their Own Instruments! The radiologist holds ONLY the X-ray viewer, never a scalpel. The cardiologist reads ONLY the ECG monitor. Route the request first, then unlock ONLY the exact narrow read-only tools that specialist needs!

### Act 2: Why Mega-Agents Fail on MCP (Schema Bloat + Blast Radius)

**Clara:** Mounting six enterprise MCP servers onto one mega-agent triggers two immediate failures! Failure One is Schema Bloat: one hundred twenty JSON tool definitions eat fifteen thousand input tokens on EVERY single turn, confusing the LLM into picking wrong parameters! Failure Two is Blast Radius: a prompt injection buried inside an untrusted external error log or GitHub issue suddenly has live reach across your entire cloud estate!

**Sam:** Following `multi_mcp_agent_router`, our fast cheap classifier reads the Slack question FIRST and routes strictly to ONE of three narrow specialists. Specialist One (`Incident Triage`) mounts ONLY read-only Datadog + GitHub Commits! Specialist Two (`Security Audit`) mounts ONLY dependency scanners + IAM read-only! Specialist Three (`PR Quality`) mounts ONLY sandboxed git test runners!

### Act 3: The Framework-Free Bounded MCP Bridge (Allowlists, Truncation & Budgets)

**Clara:** Now inspect the MCP Bridge layer inspired directly by `openai_remote_mcp_bridge`! Guard One: always paginate `list_tools()` properly and enforce an explicit `--tools` allowlist! If a vendor adds a dangerous `delete_cluster` tool next month, our bridge NEVER exposes it. Guard Two: cap every raw tool output to four kilobytes of clean model-safe text so one giant fifty-megabyte stack trace never crashes the context window! Guard Three: enforce a hard eight-tool-call budget per turn! Guard Four: ship a keyless `--list-tools` discovery mode so InfoSec can audit every mounted tool offline in CI!

**Sam:** And keep server topology (`mcp_config. yaml`, committed cleanly in Git) strictly separated from read-only OAuth tokens (`mcp_secrets. yaml`, injected from Secrets Manager at runtime)!

### Act 4: The Read-Only Autonomous QA & PR Review Team + Shared Verdict Store

**Sam:** Alongside 2 AM triage, look how our copilot ALSO runs weekly autonomous PR testing straight from `ai_pr_review_agent_team`! Three clean roles run in sequence: a Product Manager role selects open PRs touching billing or auth. An Engineer role clones the branch into a disposable sandbox to run real unit tests and diagnose failures, and a Reporter summarizes the pass/fail brief! Because bot handoffs are one-way, all three roles write to ONE shared Verdict Store keyed by `review_id` so zero test evidence gets dropped in handoff!

**Clara:** Crucial safety boundary from `ai_pr_review_agent_team`: our GitHub token is strictly READ-ONLY! The QA team CANNOT approve PRs, CANNOT merge code, and CANNOT spam public customer comments! It posts a concise private summary into `#eng-triage` for human engineers to act on!

### Act 5: Observability, PII Log Scrubbing & Incident Action Drafts

**Clara:** Catch one huge InfoSec detail on log triage! Application logs occasionally contain stray customer emails, IP addresses, or bearer headers! Our MCP Bridge runs a fast regex PII scrubber across every Datadog log line BEFORE passing those four kilobytes to our Zero-Data-Retention LLM!

**Sam:** At two oh-three AM, the copilot hands the sleepy SRE a crystal-clear diagnosis: 'Commit `9f3a` deployed 6 minutes ago added a non-concurrent index locking `orders`. Suggested rollback command: `kubectl rollout undo deployment/api`. ' The human engineer verifies in ten seconds and runs the rollback cleanly!

### Act 6: Offline Testing & Keyless CI Tool-Allowlist Audits

**Sam:** Run `--list-tools` offline on every CI pull request! Assert that zero mounted tools match `write`, `delete`, `merge`, `restart`, or `exec`, assert that a mock 50KB log dump truncates cleanly to 4KB. Assert a looping mock tool stops cleanly at Call Eight!

**Clara:** And apply Invariant Twelve! If Datadog itself is degraded during an incident, the copilot marks `Datadog: UNREACHABLE` cleanly and still analyzes GitHub deploys and AWS CloudWatch without halting the whole triage run!

### Act 7: All-Keys Mega-Agent vs. Least-Privilege Scoped Specialists

**Sam:** SREs slash Mean Time to Diagnose from forty bleary-eyed minutes down to four calm minutes. InfoSec approves it rapidly because the copilot physically holds ZERO production write keys!

**Clara:** Great ops tools act like sharp diagnostic monitors, never unguarded hands near the production kill switch.

### Act 8: Blueprint 22 Approved: Route Narrowly, Allowlist Read-Only, Bound Everything

**Sam:** Route intent to narrow read-only specialists, enforce `--tools` allowlists, 4KB payload caps. 8-call turn budgets inspired by Shubham Saboo's `awesome-llm-apps`, and keep humans on every merge and rollback!

**Clara:** Grab our Blueprint Twenty-Two MCP Allowlist Config and `awesome-llm-apps` credit links in the guide! Next in Episode Seven, we build a Cross-Modal Supply Chain and Factory QA Assistant searching PDFs, dock photos, audio notes, and 1fps video frames natively!
