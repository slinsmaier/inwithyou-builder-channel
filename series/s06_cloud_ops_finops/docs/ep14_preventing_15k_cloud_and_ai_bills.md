# S06 Ep 14: Preventing Surprise $15K Cloud & AI API Bills (Hard Caps & Alerts)

> **Series:** Cloud Ops, Git, CI/CD, Deployments & FinOps (Phase 3 · FinOps, Ownership & Go-Live Runbooks)  
> **Mental Model:** The Prepaid Fuel Card With An Automatic Shutoff Valve  
> **Target Runtime:** ~5.2 min

---

## 1. The Workplace Incident

A recursive webhook loop fires an AI summarization worker 140,000 times over a holiday weekend, running up a $15,200 cloud and LLM bill before anyone checks Slack on Tuesday morning.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders connect production apps to uncapped cloud accounts and unlimited AI gateway keys relying solely on passive billing emails that arrive days after a runaway loop drains thousands of dollars.
- **Production Rule:** Protect every cloud and AI app with three active budget locks: progressive anomaly alerts at 50%, 80%, and 100% of monthly budget; hard per-user daily quotas + max_tokens ceilings in Redis; and a hard monthly vendor API spend cap + max-instances autoscale ceiling.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Wire three FinOps bill-shock guardrails into our app and cloud config: (1) set max_instances on Cloud Run/autoscaling so a traffic storm cannot spawn 500 containers, (2) enforce per-user daily AI quotas plus max_output_tokens limits in Redis, and (3) document AWS/GCP Budget alerts at 50/80/100% plus a hard monthly spend ceiling on our Enterprise AI Gateway key.
```

### Architecture / InfoSec Review Question

> If a buggy retry loop runs nonstop for 48 hours over a holiday weekend, what is the mathematically maximum dollar bill your app can possibly generate?

### Drop-In `AGENTS.md` Rule

- **S06-14:** Never launch cloud compute or AI APIs without hard upper bounds: configure autoscaling max_instances ceilings, per-user daily Redis quotas, hard monthly AI gateway caps, and automated 50/80/100% budget anomaly alerts.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Holiday Weekend Loop That Burned $15,200 While Everyone Slept

**Sam:** Picture Monday morning after a three-day holiday weekend! Friday at five PM, a tiny webhook bug caused an AI summary worker to trigger itself in a silent loop. Nobody checked dashboards on Saturday or Sunday. Because both cloud autoscaling AND the LLM API key carried zero hard ceilings, one bug burned fifteen thousand two hundred dollars in seventy-two hours!

**Clara:** Notice why regular email billing alerts NEVER save you from a fast weekend loop: cloud billing pipelines often lag six to twenty-four hours behind real usage! Picture giving an experimental drone a Prepaid Fuel Card with an Automatic Shutoff Valve. Even if the pilot flies in circles all night, the tank shuts off mechanically at five hundred dollars!

### Act 2: Lock 1 & Lock 2: Max-Instances Ceilings & Hard AI Gateway Caps

**Clara:** Lock one stops runaway cloud compute: ALWAYS set an explicit max_instances ceiling on Cloud Run, AWS Lambda concurrency, or ECS autoscaling! For a five-hundred-person internal app, setting max_instances to ten guarantees even a wild attack or retry loop can NEVER spin up five hundred boxes!

**Sam:** Lock two stops runaway LLM token bills. Issue a dedicated project-scoped AI API key carrying a HARD monthly dollar ceiling like five hundred dollars. NEVER sharing one uncapped company-wide master key across ten apps! And enforce max_output_tokens on every API call so one stuck prompt cannot stream twenty thousand garbage tokens!

### Act 3: Lock 3: In-App Redis Velocity Breakers & 50/80/100% Budget Alerts

**Sam:** Wait: what if a loop burns five hundred dollars in twenty minutes on Saturday afternoon? That is where Lock three shines: an in-app Redis velocity breaker!

**Clara:** Increment two simple Redis counters on every AI call: user daily requests capped at, say, twenty-five, and app-wide hourly spend capped at twenty-five dollars! Hit either ceiling and your code trips into safe pause mode within sixty seconds, shows users a calm banner reading 'Daily AI capacity reached'. And pings your team Slack immediately! Pair that with cloud Budget Alerts at fifty, eighty, and one hundred percent of monthly forecast.

**Sam:** Test your Redis breaker intentionally on Staging! Lower the test cap to three requests per minute, click Submit four times, and confirm the calm pause banner and Slack alert fire on click four. Never wait for a real holiday loop to find out whether your shutoff valve actually works!

### Act 4: AI Default Trap vs. Bounded Blast-Radius Billing

**Sam:** And stop recursive loops at the root! Give every background worker job a max_attempts ceiling of three to five tries. And add a correlation hop counter so a webhook can NEVER trigger itself endlessly across two systems.

**Clara:** When you tell your CFO 'Mathematically, even under the worst imaginable weekend bug. This app CANNOT spend more than five hundred dollars in a month', budget approvals happen in five minutes instead of five weeks!

**Sam:** Also flip on AWS Cost Anomaly Detection or GCP Billing Anomaly Alerts in two clicks! Even if an unmonitored database backup or log stream suddenly jumps three hundred percent overnight, your team gets a Slack ping the very next morning.

### Act 5: Never Ship An Uncapped Credit Card

**Sam:** Cap max instances, cap every project AI key, wire an hourly Redis breaker. And turn on fifty-eighty-hundred budget alerts so you sleep through every holiday weekend! Test every shutoff valve on Staging before launch day!

**Clara:** Worst-case spend is locked tight. Now how do you size day-to-day stacks cleanly so a 200-user tool costs eighty dollars a month instead of four thousand? Next in Episode Fifteen!
