---
name: clarification-questions
description: "Generate a structured set of clarification questions from an RFP, ITT, or tender — covering anything ambiguous, missing, inconsistent, or that must be confirmed before a compliant bid can be submitted. Trigger on: 'what questions do we need to ask?', 'what's unclear in this RFP?', 'help me write clarification questions', 'what should we ask the client?', 'write our Q&A questions', 'what's missing from this tender?', 'what do we need to know before we bid?', 'prepare questions for the bidder briefing', or any time an RFP/ITT/tender is present and the user needs to surface unknowns before submission. Works with PDF, Word (.docx), and pasted text. Always produces a numbered question log grouped by theme, with the risk or assumption each question resolves. Use proactively whenever a tender is present and no clarification log exists — unanswered ambiguity is a bid risk."
---

# Clarification Questions

Generate a complete, submission-ready set of clarification questions from the RFP. Each question must be specific, justified, and directly tied to a risk, gap, inconsistency, or assumption that — if left unresolved — would compromise the bid's compliance or competitiveness.

Do not produce generic or boilerplate questions. Every question must be earned by a specific signal in the document.

---

## Step 1 — Gather inputs

Check the conversation for:

- **RFP / ITT / tender document** — the primary source
- **Compliance matrix or requirements breakdown** — if already produced, use it to identify gaps
- **Draft responses or sections already written** — writer uncertainty is a signal
- **Bid/No Bid scorecard or hot button register** — confirms which ambiguities carry the most strategic risk
- **Prior Q&A log** — avoid repeating questions already answered in amendments or clarification rounds

Files may arrive as:
- **PDF** → read with `pdftotext` (check `pdffonts` first — see `/mnt/skills/public/pdf-reading/SKILL.md`)
- **DOCX** → `extract-text /mnt/user-data/uploads/<file>.docx`
- **Pasted text** → use directly from context

**If no RFP is present**, ask the user to paste the relevant sections (scope, evaluation criteria, instructions to bidders, and any questions or requirements they are unsure about). At minimum you need enough content to identify gaps.

---

## Step 2 — Scan for question triggers

Work through the document systematically. Flag every instance of the following:

### 2a — Ambiguity
Wording that could be interpreted in more than one way, or that leaves material scope for discretion.

Signals to look for:
- Vague scope language ("support", "assist", "contribute to", "as required")
- Undefined terms used in requirements or evaluation criteria
- Unclear success metrics ("high quality", "best practice", "appropriate")
- Quantities or volumes without ranges or definitions
- Timescales stated without reference dates or milestones

### 2b — Missing information
Facts the bidder needs to price, plan, or scope that the document does not provide.

Signals to look for:
- No information on current-state baseline (incumbent, volumes, systems, headcount)
- Key deliverables described without acceptance criteria
- TUPE / staff transfer mentioned without employee data
- Integration or system requirements without technical specifications
- Subcontracting or supply chain requirements without restrictions
- Evaluation criteria with no weightings, or weightings that do not sum to 100%

### 2c — Inconsistencies and contradictions
Statements in the document that cannot both be true, or that conflict with each other or with standard practice.

Signals to look for:
- Page-limit or word-count conflicts across sections
- Submission deadline vs. question deadline that leave insufficient turnaround time
- Two sections that describe the same requirement differently
- A mandatory requirement that appears inconsistent with a stated constraint (budget, timeline, headcount)
- Evaluation criteria that do not map cleanly to questions asked

### 2d — Unstated assumptions
Areas where the buyer appears to assume the bidder already knows something that has not been stated — and where getting it wrong would affect compliance or pricing.

Signals to look for:
- References to prior frameworks, contracts, or context without explanation
- Assumed knowledge of the buyer's internal processes or systems
- References to standards or certifications without specifying version, level, or authority
- Implied resource levels or approaches without explicit confirmation

### 2e — Commercial and legal risks
Terms, requirements, or conditions that may be unfair, uninsurable, or operationally undeliverable — and which need clarification before accepting or pricing risk.

Signals to look for:
- Unlimited liability or indemnity clauses
- KPIs or SLAs with no measurement methodology defined
- Payment terms or milestone triggers that are unclear
- Intellectual property ownership where default position is ambiguous
- Termination for convenience with no notice period or compensation stated
- Insurance requirements that seem disproportionate or undefined

---

## Step 3 — Draft questions

For each flagged issue, write one question. Follow this discipline:

- **Specific**: refer to the exact section, page, or paragraph
- **Single-issue**: one question, one answer — do not bundle
- **Non-leading**: ask for clarification, not confirmation of your preferred answer
- **Testable**: the answer should materially change how you write or price the bid

**Question format:**

```
[Ref: Section X.X / Page N]
Question: [The question in plain, professional language]
Context: [One sentence explaining why this matters — what assumption or risk it resolves]
```

If a question is high-stakes (changes the bid materially if answered either way), mark it `[CRITICAL]`.

---

## Step 4 — Group and prioritise

Organise questions into the following themes (use only themes that have at least one question):

| Theme | Scope |
|---|---|
| **Scope and deliverables** | What we are expected to provide, and to what standard |
| **Evaluation and scoring** | How responses will be assessed, scored, or compared |
| **Commercial and pricing** | Cost basis, payment, volumes, TUPE, financial risk |
| **Legal and contractual** | Liability, IP, termination, insurance, T&Cs |
| **Submission and process** | Format, page limits, deadlines, portal, submission route |
| **Technical and operational** | Systems, integrations, standards, tooling, access |
| **Governance and reporting** | KPIs, SLAs, escalation, contract management |

Within each theme, list `[CRITICAL]` questions first.

---

## Step 5 — Produce the output

Deliver the question log in chat, formatted for direct use in a tender portal submission or bidder-day brief.

```
## Clarification Question Log: [Opportunity / Client Name]

**Prepared:** [today's date]
**Based on:** [RFP title/version/date]
**Total questions:** [N] ([X] critical)
**Submission deadline for questions:** [from RFP, or "not stated — confirm with buyer"]

---

### [Theme name]

**Q[N]** [CRITICAL if applicable]
[Ref: Section X.X / Page N]
**Question:** [The question]
**Why this matters:** [One sentence on the risk or assumption being resolved]

[Repeat for all questions in this theme]

---

[Repeat for each theme]

---

### Open risks (questions we cannot yet formulate)

[List any areas where you know something is unclear but the document does not give enough
information to write a precise question. These need an account team conversation or a scoping
call before a question can be submitted. Each entry: topic + why it cannot yet be questioned.]
```

---

## Step 6 — Flag strategic implications

After the log, add a brief strategy note (3–6 bullet points) covering:

- Any `[CRITICAL]` questions where the answer could change the bid/no-bid decision
- Areas of ambiguity that are likely to be interpreted differently by different bidders (and where clarification gives a competitive advantage)
- Questions where a non-answer or evasive answer is itself informative
- Topics the buyer may not have anticipated — where raising the question demonstrates expertise and builds evaluator confidence
- Anything that suggests the RFP was written with a particular solution or supplier in mind

---

## Edge cases

| Situation | Handling |
|---|---|
| Q&A deadline has already passed | Note this at the top. Flag unresolved questions as bid risks to be managed through assumptions. Document each assumption and its impact if wrong. |
| Buyer says "no clarification questions permitted" | Reframe the output as an internal Assumptions Register rather than a question log. Structure is identical; tone shifts from "ask the buyer" to "internal decision required". |
| Very thin RFP (few pages, minimal detail) | The absence of information is itself the finding. Generate questions around everything that is missing — and flag whether a PIN, pre-market engagement, or OJEU notice might provide context. |
| Large, complex RFP (100+ pages) | Work section by section. Prioritise scope, evaluation, commercial, and TUPE sections first. Flag if a full pass requires more time and ask the user which sections to prioritise. |
| Questions already answered in amendments | Cross-reference any amendments in the conversation. Do not regenerate answered questions; instead note their resolution where relevant. |
| Public sector / regulated procurement | Flag any questions that touch procurement law boundaries — e.g. questions that seek information the buyer is not permitted to give. Reframe them as requests for public documentation. |
| Framework or call-off | Distinguish between framework-level terms (usually fixed) and call-off-level terms (where clarification applies). Do not ask questions that the framework agreement has already resolved. |
| Re-bid / incumbent defence | Flag where the incumbent's information advantage may be embedded in assumptions the buyer has not made explicit. These are the most important questions to ask. |
| User wants questions only for a specific section | Comply — but note which other sections contain unresolved issues so the user can decide whether to extend the scope. |

---

## Reference

For PDF reading: `/mnt/skills/public/pdf-reading/SKILL.md`
For DOCX reading: `/mnt/skills/public/file-reading/SKILL.md`
For compliance mapping (to identify which requirements need confirmation): `/mnt/skills/user/compliance-matrix/SKILL.md`
For requirements extraction (structured question/weighting breakdown): `/mnt/skills/user/tender-requirements-analysis/SKILL.md`
For identifying what the buyer really cares about: `/mnt/skills/user/hot-buttons/SKILL.md`
For drafting the bid response once questions are answered: `/mnt/skills/user/tender-first-draft/SKILL.md`
