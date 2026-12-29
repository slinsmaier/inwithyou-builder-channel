# S02 Ep 10: Connecting MCP Tools Without Handing Over Master Keys

> **Series:** AI-Assisted Building & Context Engineering (Phase 2 · Directing the General Contractor)  
> **Mental Model:** Subcontractor Badge Access  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

A Revenue Ops builder connects an AI coding assistant to production Salesforce and Slack via MCP using their personal admin token. While testing a cleanup prompt, the agent bulk-updates four hundred live customer accounts before anyone can hit cancel.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders wire MCP tools (Database, Slack, GitHub, CRM, Drive) using personal super-admin tokens so every tool works instantly, giving an autonomous agent full write and delete powers across live company systems.
- **Production Rule:** Issue scoped read-only or sandbox tokens to MCP connections by default, separate read tools from write tools, and enforce mandatory human confirmation before any external mutation.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
List every MCP server and external tool connected in this workspace, state whether each token has read or write permissions, and require explicit human approval before any external write, email, or database mutation.
```

### Architecture / InfoSec Review Question

> What is the blast radius if an AI agent misinterprets a prompt or encounters prompt injection while connected to your MCP tools?

### Drop-In `AGENTS.md` Rule

- **S02-10:** Connect MCP and CLI integrations using read-only or sandbox credentials by default; gate all external writes, deletes, and messages behind explicit human approval.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Admin Token That Edited 400 Live Accounts

**Sam:** A Revenue Ops builder wired an MCP connector from her coding agent straight into Salesforce and Slack using her personal admin token so it could look up customer fields automatically.

**Sam:** She typed a casual prompt asking it to test normalizing old region codes. Thinking it was being helpful, the agent called the Salesforce update tool four hundred times on live enterprise accounts before she grabbed the mouse.

**Clara:** Model Context Protocol, or MCP, gives your AI agent hands to reach out and touch real company systems like Jira, Postgres, Slack, and Google Drive. Hands are awesome, as long as you control which doors their badge can open.

### Act 2: Subcontractor Badge Access

**Clara:** When an electrician visits our headquarters to inspect lights on floor three, security never hands them the CEO's master key ring. They print a visitor badge scoped strictly to floor three from nine to five.

**Sam:** Yet when non-engineers connect MCP tools, we usually click Sign In With My Account, handing the agent our personal executive key ring with delete rights across production.

**Clara:** Never measure tool safety by how smart the AI looks on a good day. Measure it by the maximum blast radius on a bad day, or when a malicious email triggers prompt injection inside your workspace.

### Act 3: The Three Tiers of MCP Tool Safety

**Sam:** Give me a clean three-tier rule I can apply every time I connect a new MCP tool or plugin.

**Clara:** Tier one is Read-Only by default: searching docs, reading Jira tickets, or querying a read-only database replica. Tier two is Sandbox Write: letting the agent create test rows or drafts inside staging where mistakes cost zero dollars.

**Clara:** Tier three is Production Write: sending emails, posting in public Slack channels, merging code, or modifying live CRM records. Tier three must always pause and show you a clear preview requiring explicit human confirmation.

### Act 4: Watch the Hidden Data Leak Direction Too

**Sam:** Hold on. Is a read-only MCP connection always one hundred percent safe?

**Clara:** Great catch. Watch out for pairing sensitive read tools with outbound write tools in the same session. If an agent reads confidential payroll files and also holds an unguarded email or web tool, a hidden instruction could exfiltrate that data.

**Sam:** So enable only the exact MCP servers needed for today's project and turn off unused connectors in your settings.

**Clara:** And ask IT for a dedicated read-only service account instead of linking your personal executive login. That way, every tool call shows up cleanly in corporate audit logs under the bot's name.

### Act 5: Dry-Run First, Execute Second

**Clara:** Whenever you actually need an agent to update external records, enforce a two-step dry run. Step one: print the exact count and sample of records it wants to change without mutating anything. Step two: run only after you inspect that count.

**Sam:** If you expect five test rows and the dry run prints four hundred live accounts, you just caught a career-limiting mistake with zero damage.

**Clara:** Treat that dry-run preview like an airplane preflight check. Zero exceptions when touching live customer or financial systems.

### Act 6: Your MCP Hygiene Audit Prompt

**Clara:** Run this tool audit whenever you open a new corporate workspace. List every connected MCP server and CLI tool, identify which ones have write access, and require a dry-run count plus my explicit confirmation before any external write.

**Sam:** That wraps Phase Two: Directing the General Contractor. Next in Episode Eleven, we enter Phase Three and show you how to write bulletproof acceptance tests in plain English without writing a single line of code.
