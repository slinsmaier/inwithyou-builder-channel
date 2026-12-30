# S09 Ep 06: Surviving a FinOps Audit Before Launching an AI App

> **Series:** The ARB Room: Mock InfoSec & Architecture Reviews (Season 1 · Boardroom Stress-Tests)  
> **Mental Model:** The Fuel Burn Inspection Before Takeoff  
> **Target Runtime:** ~15.3 min

---

## 1. The Workplace Incident

Sam walks into FinOps Review expecting a rubber-stamp $200/month cloud estimate for an internal AI Document Intelligence Analyzer. Playing VP of FinOps and Cloud Architecture, Clara calmly runs the live token and infrastructure math and reveals six hidden cost bombs projecting an $18,400 monthly bill, then guides Sam to a clean Pass Two architecture cutting spend by 96% to $640/month.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders run every document page through the priciest frontier LLM, skip prompt caching, forget hard per-user and monthly token caps, retry massive PDF prompts on timeout, and provision oversized idle cloud databases and NAT gateways.
- **Production Rule:** Audit every AI app across six FinOps controls before launch: route simple extraction/classification to fast low-cost models (reserving frontier reasoning strictly for escalations), enable prompt caching for repeated policy prefixes, enforce per-user and org-wide hard spend caps + 50/80/100% alerts, cap retries and input page lengths, eliminate cross-AZ/NAT egress waste, and right-size compute/DB to scale to zero on Staging.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Act as a VP of FinOps auditing our AI Document Analyzer before launch. Calculate worst-case monthly spend across six traps: (1) model tier routing (frontier vs. fast/mini models), (2) prompt caching for repeated system instructions/handbooks, (3) missing per-user daily and org monthly hard token caps, (4) unbounded retries re-sending huge PDFs, (5) cloud egress/NAT gateway waste, and (6) oversized idle staging databases.
```

### Architecture / InfoSec Review Question

> What happens to our monthly cloud and LLM invoice if one power user uploads a 500-page PDF and clicks Refresh ten times while a retry bug loops overnight?

### Drop-In `AGENTS.md` Rule

- **S09-06:** Never launch an AI or cloud app without explicit model-tier routing, prompt caching on repeated prefixes, hard per-user and monthly spend circuit breakers with 50/80/100% alerts, bounded input/retry limits, and right-sized non-prod auto-sleep.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Pass One Begins: The '$200 A Month' AI Document Analyzer Pitch

**Clara:** Welcome back to The ARB Room, Episode Six! Earlier episodes stress-tested Security, Privacy, Multi-Tenancy, Scale, and Legal AI Risk. Today we walk into the room that surprises builders more than any other: the FinOps and Cloud Cost Review. Sam is a Strategy Ops builder pitching DocPulse, an AI analyzer for vendor RFPs and customer reports. I am sitting across the table as VP of FinOps.

**Sam:** Thanks for fitting us in, Clara! DocPulse lets our three hundred Sales and Strategy staff drop in customer RFPs, extract requirements, classify priority, and generate a crisp executive summary. In my two-week test, our LLM bill was fourteen dollars total! So I estimated two hundred dollars a month and figured we could launch Friday.

**Clara:** Fourteen dollars on three testers feels tiny, Sam! Last night I ran your exact production architecture against three hundred real employees uploading thirty documents a month. Ready for the number? Your current setup projects eighteen thousand four hundred dollars a month, over two hundred twenty thousand dollars a year!

**Sam:** Wait, eighteen THOUSAND dollars a month?! Where on earth did that come from? Show me every single line!

**Clara:** Good news first: we can cut ninety-six percent of that bill without hurting quality one bit! Let us inspect all six fuel leaks right now.

### Act 2: Cost Bomb 1: Using A Frontier Reasoning Model For Simple Classification

**Clara:** Fuel leak one: I opened your pipeline. Every uploaded RFP runs five sequential AI steps: detecting language, classifying document type, extracting metadata fields, checking twelve policy rules, and writing one final executive summary. Which AI model did you point all five steps at?

**Sam:** I told my coding agent to use the smartest flagship frontier reasoning model for everything so accuracy stayed high!

**Clara:** You hired a private supersonic jet to deliver a pizza across the street! Four out of five steps are routine classification. And JSON extraction that a fast lightweight Flash-tier model nails at ninety-nine percent accuracy for ONE TWENTIETH the price! Fix One: route steps one through four to a fast low-cost tier, and reserve the flagship reasoning model strictly for final nuanced executive analysis.

### Act 3: Cost Bomb 2: Re-Sending A 30,000-Token Policy Prefix Without Caching

**Clara:** Fuel leak two: look at your system prompt. You attach our forty-page corporate RFP Playbook, about thirty thousand input tokens, on EVERY single call. That part is fine. Now look at Line One at the very top of the prompt: 'Current time is 2026-12-29 19:35:12, user_id is 409.'

**Sam:** Wait: why does a ten-word timestamp on Line One cost us three thousand eight hundred dollars a month?!

**Clara:** Enterprise LLM gateways discount repeated identical prompt prefixes by seventy-five to ninety percent via Prompt Caching, IF the static bytes sit untouched at the very TOP! Putting a changing timestamp and user ID on Line One breaks prefix matching on every single request. So you pay full price on thirty thousand tokens nine thousand times a month! Fix Two: put static Playbook instructions first, put dynamic user data at the very bottom, and turn explicit prompt caching on.

### Act 4: Cost Bomb 3: Zero Hard Token Budgets Or Per-User Rate Caps

**Clara:** Fuel leak three: what happens on Saturday if one curious employee drops a six-hundred-page government bid book into DocPulse and runs twenty variations. OR a frontend bug accidentally sends an infinite loop of requests overnight?

**Sam:** Our gateway key has no daily ceiling, no per-user limit, and no page-count check! We essentially handed three hundred people an uncapped corporate credit card!

**Clara:** Fix Three puts steel caps at three tiers: first, enforce a fifty-page upload ceiling and max_output_tokens cap on every call. Second, enforce a Redis per-user quota like fifteen documents a day. Third, wire a hard org-wide monthly spend cap on the API key itself with automated Slack alerts at fifty, eighty, and one hundred percent!

### Act 5: Cost Bomb 4: Unbounded Timeout Retries Re-Sending Massive PDFs

**Clara:** Fuel leak four: I checked your AI worker retry config. Your HTTP timeout is fifteen seconds, and your retry count is ten! Analyzing a forty-page RFP often takes twenty-two seconds. Watch what happens every single time: at second fifteen your client hangs up and retries. Meanwhile, the LLM server STILL finishes generating and bills you for ALL ten aborted runs!

**Sam:** Paying ten times because our own timeout hung up early! Fix Four: move slow multi-page extraction onto an async queue with a generous ninety-second timeout, cap retries strictly at two with jittered backoff. And cache parsed document hashes in Postgres so re-uploading the exact same PDF costs zero cents!

### Act 6: Cost Bomb 5: Cloud Infrastructure Waste (Oversized Staging & NAT Egress)

**Clara:** Fuel leak five sits outside AI tokens completely: your Terraform and cloud setup! Your AI coding tool provisioned a giant sixteen-CPU production Postgres instance PLUS an identical sixteen-CPU Staging cluster running twenty-four-seven. And routed massive S3 PDF downloads through an expensive cloud NAT Gateway across availability zones!

**Sam:** Wait: downloading our own S3 PDFs inside AWS costs money if it crosses a NAT Gateway?!

**Clara:** Huge cloud billing classic! Routing S3 through a NAT Gateway bills per gigabyte processed plus hourly fees, whereas adding a free S3 Gateway VPC Endpoint drops S3 transfer cost to ZERO! And right-size Postgres to two CPUs on Prod plus a tiny scale-to-zero instance on Staging that sleeps outside work hours. Cloud infra drops from two thousand nine hundred dollars down to one hundred eighty dollars a month!

### Act 7: Cost Bomb 6: Zero Unit-Economics Telemetry (Cost Per Document)

**Clara:** Fuel leak six: visibility. Right now your app logs zero token counts and zero cost tags! If spend doubles next Tuesday, nobody knows until Finance opens the invoice thirty days later.

**Sam:** Fix Six: record input_tokens, cached_tokens, output_tokens, model_tier, department_tag. And exact computed cost_microdollars on every review run in Postgres. Plus tag all cloud resources with owner=strategy-ops and app=docpulse so FinOps sees exact cents per document daily!

### Act 8: Pass One Verdict: Conditional Hold: Fix Six Fuel Leaks First

**Clara:** Pass One verdict: Conditional Hold on budget sign-off. DocPulse saves Sales huge time, and Finance will happily fund a clean sub-thousand-dollar-a-month app! We simply cannot authorize an uncapped eighteen-thousand-dollar-a-month fuel leak.

**Sam:** Honestly, thank you for catching this BEFORE launch! Getting called into the CFO's office over an eighteen-thousand-dollar surprise invoice would have ended our internal AI program overnight. Give me three days to ship all six fixes and bring back real cost-per-document numbers!

### Act 9: Pass Two Return: From $18,400/Month Down To $640/Month (-96%)

**Clara:** Welcome back, Sam! Walk FinOps straight through your Pass Two architecture and real unit-cost numbers.

**Sam:** Look at the before-and-after! Fix one: steps one through four now run on our fast Flash-tier model, keeping the flagship model strictly for the final executive memo. Quality on our thirty-doc eval stayed identical at ninety-six percent! Fix two: moved dynamic user fields to the bottom so our thirty-thousand-token Playbook hits an eighty-nine percent prompt cache hit rate!

**Sam:** Fix three: fifty-page limit, fifteen docs per user per day. And a hard one-thousand-dollar monthly gateway cap with Slack alerts at fifty, eighty, and one hundred percent. Fix four: ninety-second async worker timeout, max two retries, and SHA-256 PDF hash caching. Fix five: free S3 VPC Endpoint and right-sized Postgres with auto-sleeping Staging. Fix six: full cost-per-doc telemetry! Average cost dropped from two dollars and four cents per document down to five cents, projecting six hundred forty dollars a month total!

**Clara:** Ninety-six percent lower spend, zero quality drop on your eval set, hard monthly circuit breakers, and exact five-cent unit economics! That is textbook enterprise FinOps.

### Act 10: Final Verdict: Budget Approved & The Six-Point FinOps Playbook

**Clara:** Budget Approved! Ship DocPulse to all three hundred Sales and Strategy staff this Friday with complete confidence.

**Sam:** Remember all six fuel checks before launching any AI app. Route routine tasks to fast models, keep static prompt prefixes at the top for caching. Wire hard per-user and monthly spend caps, stop timeout retry loops, kill idle Staging and NAT Gateway fees. And track exact cents per task!

**Clara:** Grab our FinOps AI Cost Audit prompt and 1-page unit-economics template inside the companion Markdown guide. Inspect fuel burn on the runway so Finance celebrates your launch instead of freezing your keys. See you in Episode Seven of The ARB Room!
