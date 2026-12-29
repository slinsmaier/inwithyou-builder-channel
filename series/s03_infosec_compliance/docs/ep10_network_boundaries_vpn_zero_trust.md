# S03 Ep 10: VPNs, Firewalls & Zero Trust Explained Simply

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 2 · Identity, Access & Secrets)  
> **Mental Model:** Castle Moat vs. Every-Door Airport Check  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

An Operations team puts an internal inventory app behind the company VPN and skips proper SSO and role checks thinking 'only employees on the VPN can reach it.' When one contractor laptop catches malware inside the VPN, the unauthenticated app gets wiped in minutes.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders assume placing an internal tool behind a corporate VPN or private subnet makes app-level SSO, authorization, and private database fire-walling optional.
- **Production Rule:** Follow Zero Trust: keep databases completely off the public internet inside private networks, put identity-aware proxies in front of internal apps, and STILL verify user identity, device trust, and role permissions on every request.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our network and deployment config: confirm our Postgres database and Redis cache have zero public internet exposure, verify our app requires SSO auth even inside corporate networks, and lock down CORS to our exact corporate domain.
```

### Architecture / InfoSec Review Question

> Is your database unreachable from the public internet, and if an attacker lands inside the corporate VPN, what app-level controls still block unauthorized access?

### Drop-In `AGENTS.md` Rule

- **S03-10:** Never rely on VPN or IP allowlists as a substitute for app-level SSO and RBAC; isolate databases on private networks with zero public ports and enforce strict CORS origins.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The 'It's Behind the VPN' Trap

**Sam:** We hear one excuse constantly inside large companies. Teams say: skip strict login checks, this app sits behind our corporate VPN so outsiders cannot touch it.

**Sam:** At a mid-sized logistics firm, one contractor laptop on the company VPN caught malware. Because the internal inventory app trusted every request coming from the VPN with zero SSO checks, the attacker exported supplier lists and wiped active orders in four minutes.

**Clara:** That old security model is called Castle and Moat: build one giant outer wall around the office network and trust everyone inside. In a world of remote laptops, contractors, and SaaS clouds, once anyone crosses the moat, an unlocked castle falls instantly.

### Act 2: Castle Moat vs. Every-Door Airport Check

**Clara:** Picture an international airport again. Passing the front TSA checkpoint does not let you walk into the air traffic control tower or sit in the airplane cockpit. Every sensitive door re-verifies your specific badge and clearance.

**Sam:** So Zero Trust does not mean distrusting your coworkers. It means never trusting a request just because it arrived from an office IP address or a corporate VPN.

**Clara:** Every request proves three things cleanly. Who you are via corporate SSO, whether your laptop is a managed company device, and whether your role can touch that specific record.

### Act 3: Firewalls & Private Subnets: Hide Your Vault From the Street

**Sam:** Wait. If Zero Trust verifies identity at every door, do we still care about network firewalls and private subnets?

**Clara:** Absolutely. Defense in depth stacks layers together. Your web app sits behind an edge firewall and identity proxy, while your Postgres database and Redis cache sit inside a private network with zero public IP address. Nobody on the open internet should ever even be able to ping database port 5432.

### Act 4: Modern Identity-Aware Proxies Beat Clunky VPNs

**Sam:** Modern corporate IT teams often run Zero Trust identity proxies like Cloudflare Access, Zscaler, or Google IAP right in front of internal tools. Users sign in cleanly in Chrome with zero clunky VPN client, and unauthorized traffic never even reaches your app server.

**Clara:** Ask IT for a Zero Trust access gateway in front of your staging and internal URLs. Then STILL enforce app-level RBAC inside your own backend routes.

**Clara:** Put staging and preview URLs behind that same Zero Trust identity gate too. Leaving staging wide open on a public URL is one of the easiest ways unreleased company designs leak.

**Sam:** Lock preview URLs to corporate SSO from day one so nobody outside the company ever stumbles onto a test build.

### Act 5: One Quiet Network Config AI Tools Get Wrong: Wildcard CORS

**Clara:** Watch one sneaky line coding agents paste when a local browser test hits a cross-origin error: Access-Control-Allow-Origin star. That wildcard tells browsers that any sketchy website on earth is allowed to call your internal API.

**Sam:** Lock CORS strictly to your exact corporate frontend domain, like https://tools.yourcompany.com, never a star wildcard.

**Clara:** Pair exact CORS origins with standard security headers like Content-Security-Policy and X-Frame-Options so external sites cannot quietly embed your internal app inside a hidden frame.

### Act 6: Your Zero-Trust Boundary Audit Prompt

**Clara:** Run this check before any deployment. Verify Postgres and Redis expose zero public internet ports, and confirm every route enforces SSO and RBAC beyond any VPN. Replace any wildcard CORS header with our exact corporate domain.

**Sam:** That wraps Phase Two: Identity, Access, and Secrets. Next in Episode Eleven, we step into Phase Three on Compliance, Audits, and Privacy Laws, demystifying SOC2 Type One versus Type Two so you know exactly what auditors actually check.
