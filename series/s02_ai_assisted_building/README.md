# AI-Assisted Building & Context Engineering

**Mental Model:** The Architect's Drafting Table & General Contractor

| Ep | Lesson Guide | Phase | Review Board Check |
| :---: | :--- | :--- | :--- |
| `01` | [Why Vibe-Coding Breaks Inside Real Companies](docs/ep01_why_vibe_coding_breaks_at_work.md) | Phase 1 · Blueprint Before Concrete | Which architectural defaults did the AI coding tool choose on its own, and where is the written spec proving a human reviewed them? |
| `02` | [The One-Page Spec Before Prompt One](docs/ep02_one_page_spec_before_first_prompt.md) | Phase 1 · Blueprint Before Concrete | Where is the single source of truth defining who can perform each action, what data is stored, and what is explicitly out of scope? |
| `03` | [Context Windows, Compaction & Agent Amnesia](docs/ep03_context_windows_and_amnesia.md) | Phase 1 · Blueprint Before Concrete | How do you prevent long AI coding sessions from silently regressing security checks or business rules established earlier in the build? |
| `04` | [Writing AGENTS.md Standing Orders That Stick](docs/ep04_agents_md_and_standing_orders.md) | Phase 1 · Blueprint Before Concrete | Which corporate security and data rules are permanently codified in the repository's agent instructions, and how are they enforced before merge? |
| `05` | [Thin Vertical Slices vs. Big-Bang Scaffolding](docs/ep05_scoping_thin_vertical_slices.md) | Phase 1 · Blueprint Before Concrete | Can you demonstrate one end-to-end vertical flow hitting real storage and real authorization checks without mock fallbacks? |
| `06` | [Plan Mode: Make the AI Interview You First](docs/ep06_plan_mode_and_interrogation.md) | Phase 2 · Directing the General Contractor | Did a human builder review the change scope, affected files, and security impacts before the AI agent modified production code? |
| `07` | [Data Model First, Pretty Screens Second](docs/ep07_data_first_not_ui_first.md) | Phase 2 · Directing the General Contractor | Are your core entities normalized with enforced foreign keys and immutable audit timestamps, or were database tables bolted on after the UI? |
| `08` | [How to Read an AI Code Diff Without Knowing Syntax](docs/ep08_reading_diffs_without_coding.md) | Phase 2 · Directing the General Contractor | How do you review AI-generated code diffs before merging so unintended deletions or hardcoded secrets never slip past? |
| `09` | [Stopping Silent Scope Creep & Hallucinated Libraries](docs/ep09_stopping_silent_scope_creep.md) | Phase 2 · Directing the General Contractor | Which third-party packages were added by the AI tool, what are their open-source licenses, and why were built-in standard tools insufficient? |
| `10` | [Connecting MCP Tools Without Handing Over Master Keys](docs/ep10_mcp_and_external_tool_boundaries.md) | Phase 2 · Directing the General Contractor | What is the blast radius if an AI agent misinterprets a prompt or encounters prompt injection while connected to your MCP tools? |
