# S04 Ep 14: Turning Messy PDFs & Emails Into Clean SQL Rows

> **Series:** Data Modeling, SQL & Analytics Literacy for Builders (Phase 3 · Pipelines, Search & Modern AI Data)  
> **Mental Model:** Automated Intake Clerk With Strict Form Boxes & Confidence Flags  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

Procurement sits on 1,500 vendor contract PDFs where renewal dates and price-cap clauses hide on random pages. Instead of dumping PDFs into a chat box, an AI structured-extraction pipeline turns every PDF into typed SQL columns with page citations and a human review queue for low-confidence fields.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders dump hundreds of invoices or contracts into a RAG chatbot and ask 'sum all Q4 renewal obligations', getting hallucinated math because LLMs cannot reliably aggregate across 1,500 unstructured text chunks.
- **Production Rule:** Use LLM Structured Outputs (strict JSON Schema) at ingestion time to extract typed columns (`vendor_name`, `renewal_date`, `annual_value_cents`, `source_page`, `confidence_score`) into Postgres, route low-confidence rows to a human review queue, and let SQL do 100% of counting and summing.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design an offline structured extraction pipeline turning uploaded PDFs into strict typed Postgres columns: define a Pydantic/Zod schema including source_quote, page_number, and confidence_score, flag rows below 0.90 confidence for human review, and store the original PDF in private S3.
```

### Architecture / InfoSec Review Question

> When AI extracts dollar commitments or renewal dates from legal PDFs into your database, how do auditors verify the exact source page and catch low-confidence misreads?

### Drop-In `AGENTS.md` Rule

- **S04-14:** Never use RAG chat to count or sum across unstructured documents; extract strict schema-validated JSON fields with source page quotes and confidence scores into Postgres, route uncertain rows to human review, and run all math in SQL.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why Asking a RAG Chatbot to Sum 1,500 Contract PDFs Fails

**Sam:** Procurement has fifteen hundred vendor contract PDFs sitting in SharePoint. A builder loads all fifteen hundred into a RAG chatbot and asks: 'How much total software spend auto-renews in Q4?' The chatbot confidently answers two hundred thousand dollars, missing three million dollars of contracts!

**Sam:** Wait: why did a smart AI miss three million dollars sitting right inside its own index?

**Clara:** Because RAG only retrieves the top five or ten text chunks per question. It NEVER reads all fifteen hundred contracts at once! Whenever a business question asks How Many or Total Spend, stop chatting and turn messy PDFs into clean SQL rows first.

### Act 2: The Automated Intake Clerk Pattern: Structured JSON Extraction

**Clara:** Picture an automated intake clerk sitting at a desk with a strict printed form. For each uploaded PDF, a background worker calls an Enterprise ZDR LLM with Structured Outputs enabled. That forces valid JSON matching exact database columns: vendor_name, ISO renewal_date, integer annual_value_cents, and auto_renew boolean.

**Sam:** Once all fifteen hundred contracts live as typed rows inside Postgres, everything changes. Answering 'total software spend auto-renewing in Q4' becomes a three-line SQL SUM query running in two milliseconds with 100 percent exact math!

**Clara:** Play to each system's exact strengths: AI reads messy human prose brilliantly, while Postgres counts, filters, and sums millions of dollars flawlessly.

### Act 3: The Three Provenance Columns That Win Legal & Finance Audits

**Sam:** Okay, Finance asks a sharp question: 'How do I know the AI did not misread a messy scanned table and type $50,000 instead of $500,000?'

**Clara:** Save four tiny provenance columns right beside the extracted numbers. Store the S3 key to the original PDF, exact page number, short verbatim quote, and confidence score. One click in your UI opens page seven highlighted right beside the dollar figure!

**Sam:** Instead of blindly trusting an opaque AI summary, any auditor or Procurement director verifies a five-hundred-thousand-dollar renewal clause against the signed PDF in three seconds flat. That turns skeptical Legal reviewers into immediate champions.

### Act 4: Confidence Triage: Only Ask Humans to Review Uncertain 10%

**Clara:** Instead of forcing analysts to double-check all fifteen hundred PDFs, route extraction by confidence triage. Clear typed invoices above zero point nine zero confidence flow into active status automatically. Blurry fax scans, missing dates, or contracts above fifty thousand dollars land cleanly in a Needs Review inbox for a thirty-second human check.

**Sam:** Humans spend their time reviewing just the tricky ten percent instead of retyping fifteen hundred documents by hand! And high-dollar contracts always get human eyes.

### Act 5: Version Your Extraction Schema So Re-Runs Stay Clean

**Sam:** What if six months later Legal says, 'Hey, can we also extract the 60-day termination notice clause from all fifteen hundred contracts?'

**Clara:** You saved every raw PDF safely in S3 and stamped each row with extractor_version equals v1. Now simply bump to v2, test on twenty golden contracts, and re-run a background queue overnight. Zero lost history and zero manual re-uploading.

### Act 6: Your Structured Extraction Pipeline Prompt

**Clara:** Use this prompt whenever turning emails, invoices, or legal PDFs into queryable business data. Build a background extraction pipeline using strict JSON Schema structured outputs into Postgres. Store S3 source key, page number, verbatim quote, confidence score, and extractor version on every row. Route anything under zero point nine zero confidence to human review.

**Sam:** Phase Three complete: messy pipelines, CSVs, search, and PDFs all tamed cleanly. Up next in Phase Four, Episode Fifteen: Semantic Layers and Defining One Metric Source of Truth across your entire company.
