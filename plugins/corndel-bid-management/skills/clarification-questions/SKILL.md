---
name: "clarification-questions"
description: "Generate clarification questions from an RFP, ITT or tender that are ready to paste straight into the buyer's portal — clean, neutral, buyer-facing wording, with the internal rationale kept in a separate register. Trigger on: 'what questions do we need to ask?', 'what's unclear in this RFP?', 'help me write clarification questions', 'what should we ask the client?', 'write our Q&A questions', 'draft the CQs', 'what's missing from this tender?', 'prepare questions for the bidder briefing', or any time an RFP/ITT/tender is present and the user needs to surface unknowns before submission. Always produces (1) a submission-ready question set the user can send to the commissioner without editing, and (2) a separate internal register holding the rationale. Use proactively whenever a tender is present and no clarification log exists."
---

# Clarification Questions

Produce clarification questions that can be **sent to the commissioner without editing**.

This is the core purpose of this skill. Most clarification-question output fails because it
mixes buyer-facing questions with internal bid commentary — "why this matters", "this could
change our bid/no-bid", "we may not be able to meet this". None of that can go to a buyer.
The bid manager then has to rewrite everything under deadline pressure, which is exactly when
mistakes happen.

So this skill produces **two separate artefacts**:

| Artefact | Audience | Content |
|---|---|---|
| **A. Submission set** | The commissioner | Numbered questions only. Neutral, professional, self-contained. Nothing else. |
| **B. Internal register** | The bid team | The same numbers, plus rationale, risk, assumption if unanswered, and strategy notes. |

Artefact A must be copy-paste clean. If the user has to edit a single word before sending it,
this skill has failed.

---

## Step 1 — Gather inputs

Check the conversation for:

- **RFP / ITT / tender document** — the primary source. Read every document in the pack, not
  just the response form. Specifications and terms schedules contain most of the real ambiguity.
- **Compliance matrix or requirements breakdown** — if already produced, use it to find gaps
- **Draft responses already written** — writer uncertainty is a signal
- **Bid/No Bid scorecard or hot button register** — shows which ambiguities carry strategic risk
- **Prior Q&A log or amendments** — never re-ask an answered question
- **The bidding entity's legal name** — needed for the submission header

Files may arrive as PDF, DOCX, XLSX or pasted text. Extract text before analysing; do not
work from the response form alone.

**If no tender document is present**, ask for the scope, evaluation criteria, instructions to
bidders, and any specification or terms documents.

---

## Step 2 — Establish the submission mechanics first

Before writing any questions, find and record:

| Field | Why it matters |
|---|---|
| Question deadline (date **and** time) | Determines whether this is a live submission or an assumptions register |
| Submission route | Portal messaging, named email, bidder-day form |
| Aggregation rule | Many buyers require questions batched into one submission; some require one per message |
| Character or field limits | Portal free-text fields are often capped — affects formatting |
| Anonymity rule | Most buyers circulate answers to all bidders anonymously. Confirm this, because it changes what is safe to ask |
| Whether the buyer permits questions at all | Some do not |

Compare the question deadline against the current date and time. If the deadline is **today or
imminent**, say so in the first line of your response and prioritise getting Artefact A finished
over completeness of analysis.

---

## Step 3 — Scan for question triggers

Work through every document systematically. Flag each instance of:

### 3a — Inconsistencies and contradictions
The highest-value category. Two statements that cannot both be true.
- The same figure stated differently in two documents (volumes, values, dates, durations)
- Word count or attachment allowances that conflict between the instructions and the response form
- Evaluation criteria that do not sum to 100%, or a scoring element referenced in the narrative
  but absent from the criteria table
- A start date incompatible with the stated award or standstill date
- Different legal entities named as the contracting authority
- A mandatory requirement that conflicts with a stated constraint

### 3b — Missing information the bidder needs to price, plan or scope
- Referenced documents not issued (scoring matrices, terms and conditions, KPI schedules,
  templates, insurance levels, pricing schedules)
- No current-state baseline: incumbent, volumes, headcount, systems, role populations
- Volume or value split across lots, standards, products or workstreams
- Deliverables with no acceptance criteria
- TUPE mentioned without employee data
- Technical or integration requirements without specifications
- Evaluation criteria with no weightings

### 3c — Undefined terms inside pass/fail or scored criteria
Treat this as a distinct, high-priority category. A disqualifying criterion resting on an
undefined term is the single most dangerous item in any tender, because two bidders can
reasonably reach opposite conclusions about whether they pass.
- Any pass/fail test using a term the document never defines
- Any performance threshold with no stated dataset, publication or reference date
- Certifications or ratings referenced without specifying version, level, scheme or authority

### 3d — Ambiguity
- Vague scope verbs: "support", "assist", "contribute to", "as required", "facilitate"
- Modal ambiguity: "requests", "should", "would like" — is this contractual or preference?
- Unclear success metrics: "high quality", "best practice", "appropriate", "timely"
- Timescales without reference dates
- Quantities without ranges

### 3e — Commercial and legal risk
- Uncapped or unquantified liability, including open-ended resit, rework or remediation duties
- Terms the bidder is required to accept but which have not been issued
- KPIs or SLAs with no measurement methodology
- Payment triggers, milestone definitions or funding mechanisms left unclear
- IP ownership defaults
- Insurance requirements that are undefined or disproportionate
- Costs pushed to the supplier with no cap and no control ("at the expense of the provider")

### 3f — Unstated assumptions and operational constraints
- References to prior frameworks or contracts without explanation
- Assumed knowledge of the buyer's internal processes, systems or governance
- Geographic, venue, software, device or access constraints buried in a specification
- Data protection implications the buyer has not addressed

---

## Step 4 — Write the buyer-facing question (Artefact A)

This is the step that matters most. Apply every rule below.

### Mechanics

- **One question, one issue.** If the answer would need two parts, split it — unless the parts
  are genuinely inseparable, in which case label them (a), (b), (c).
- **Cite the exact reference.** Document, section, paragraph, page. Buyers deprioritise
  unreferenced questions and evaluators notice imprecision.
- **Quote the problem wording verbatim** in quotation marks when the issue is an inconsistency
  or an undefined term. This makes the question impossible to misread and impossible to dismiss.
- **Self-contained.** The reader has not read your other questions. No cross-references.
- **Ask for a decision or a fact**, not a discussion.
- **Plain English.** No internal jargon, no bid-team shorthand, no abbreviations the buyer
  has not used themselves.

### Tone

Neutral, professional, and matter-of-fact. You are helping the buyer run a sound process.

- Never accusatory. Not "the ITT contradicts itself" — instead "Document 1 states X while
  Document 2 states Y. Please confirm which applies."
- Never suggest the buyer is incompetent, even where the pack is visibly recycled.
- Never leading. Do not write "Please confirm that X is acceptable" when you want X — that
  invites a bare "no" and wastes the question. Ask "Please confirm the Authority's requirement
  in respect of X."
- No hedging, no apologising, no "we would be grateful if". Direct and courteous.
- Do not thank them mid-list or add pleasantries between questions.

### The disclosure test — apply to every question before it goes in Artefact A

Answers are normally circulated to all bidders. Assume every competitor will read your
question. Before including it, check:

1. **Does it reveal a capability gap?** "Please confirm whether the Authority will accept a
   provider without accreditation X" tells everyone you lack X. Reframe to ask about the
   requirement, not your position: "Please confirm the Authority's requirements in respect of
   accreditation X, including any acceptable alternatives."
2. **Does it telegraph a win theme or solution?** If the question describes your intended
   approach in order to ask whether it is permitted, you have handed competitors your strategy.
   Ask about the constraint instead of describing your solution.
3. **Does it invite the buyer to close down an advantage?** If a permissive ambiguity favours
   you, asking may cause a restrictive clarification issued to everyone. Move it to the internal
   register as a deliberate silent assumption instead, and say so.
4. **Does it seek information the buyer is not permitted to give?** Competitor identities,
   evaluator names, other bidders' pricing. Reframe as a request for published documentation,
   or move it to the internal register.
5. **Is it a question, or is it lobbying?** Requests to change requirements, extend deadlines
   or relax criteria are not clarification questions. Separate them clearly if the user wants
   to make them, and label them as requests, not questions.

If a question fails the disclosure test and cannot be reframed, **do not put it in Artefact A**.
Record it in Artefact B under "Deliberate omissions" with the reason.

### Framing pattern for undefined pass/fail terms

These must be asked, but asked so they read as procedural rigour rather than a confession.

Weak, and self-harming:
> "We are unsure whether our provision meets your definition of a Data and AI apprenticeship.
> Please confirm whether we would pass."

Strong, and safe:
> "The pass/fail criteria at §1.4 require confirmation that the bidder has 'provided Data and AI
> Apprenticeships for more than 12 months'. This term is not defined in the ITT and none of the
> standards in scope is an AI-specific standard. Please define what constitutes a 'Data and AI
> Apprenticeship' for the purposes of this criterion."

The second version puts the definitional gap on the document, where it belongs, and asks the
Authority to do what it must do anyway.

### Question format for Artefact A

```
**Q[N]** [Document / section / paragraph reference]
[The question, as it will be read by the commissioner.]
```

No rationale. No risk note. No priority marker. No internal commentary. Nothing else.

---

## Step 5 — Group and order Artefact A

Group by theme, using only themes that have at least one question. Order the themes so the
process and compliance questions come first — these are the ones the buyer must answer.

| Order | Theme | Scope |
|---|---|---|
| 1 | **Submission and process** | Format, limits, deadlines, portal, missing documents, evaluation mechanics |
| 2 | **Eligibility and qualifying criteria** | Pass/fail tests, certifications, references, undefined thresholds |
| 3 | **Scope, volumes and deliverables** | What is required, how much, when, to what standard |
| 4 | **Technical and operational** | Systems, tooling, access, venues, data, integrations |
| 5 | **Commercial and pricing** | Cost basis, payment, funding mechanism, financial risk |
| 6 | **Legal and contractual** | Liability, IP, termination, insurance, terms not issued |
| 7 | **Governance and reporting** | KPIs, SLAs, escalation, contract management, templates |

Number questions sequentially across the whole set, continuing across themes. Do not restart
numbering per theme — buyers reply by number.

Within each theme, put questions that block a compliant submission first.

**Volume discipline.** Aim for the smallest set that covers the real risk. Buyers deprioritise
long lists and may decline to answer them. As a guide, 15–35 questions is normal for a
substantial ITT. If the analysis produces more, cut the ones where the answer would not change
what you write, price or submit — and record what was cut in Artefact B.

---

## Step 6 — Produce the two artefacts

### Artefact A — submission set

Deliver in chat **and** as a `.docx` file, so the user can either paste from the portal-ready
block or attach the document.

```
# Clarification Questions — [Authority reference] [Contract title]

**Bidder:** [Legal entity name]
**Authority reference:** [ref]
**Framework / route:** [if applicable]
**Submitted:** [date], via [route]
**Total questions:** [N]

[One sentence noting aggregation, e.g. "Questions are aggregated into a single submission in
accordance with [reference]. Each question cites the relevant paragraph."]

---

## A. Submission and process

**Q1** [Ref]
[Question]

**Q2** [Ref]
[Question]

---

## B. Eligibility and qualifying criteria

[continue...]

---

*End of clarification questions.*
```

Rules for the file:
- Plain, professional formatting. No colour, no branding unless the user asks.
- Use the buyer's own terminology and capitalisation for defined terms ("the Authority",
  "the Supplier", "the Trust").
- Use straight apostrophes and avoid special characters that break portal text fields.
- Name the file `[Authority ref] Clarification Questions - [Bidder] - [date].docx`.
- If the portal has a character limit per field, also provide the questions as individually
  numbered blocks the user can paste one at a time.

### Artefact B — internal register

Deliver in chat, clearly separated from Artefact A with a visible divider and a heading that
says it is internal and must not be sent.

```
---
# INTERNAL — do not send to the Authority
---

## Question register

| Q | Theme | Trigger type | Risk if unanswered | Assumption we will make | Priority |
|---|---|---|---|---|---|
| 1 | Process | Missing document | Writing to the wrong scoring methodology | Score against the §5.22 table as published | Critical |
| ... | | | | | |

## Deliberate omissions

| Topic | Why we are not asking | How we will manage it |
|---|---|---|
| ... | ... | ... |

## Open risks — cannot yet be formulated as questions

| Topic | Why no question is possible yet | What is needed |
|---|---|---|

## Strategy notes
- [3–6 bullets — see Step 7]
```

Every question in Artefact A must appear in the register. The register is where "why this
matters" lives, and it is the only place it lives.

---

## Step 7 — Strategy notes

Three to six bullets in Artefact B only:

- Which questions could change the bid/no-bid decision, and what answer would flip it
- Ambiguities other bidders will likely interpret differently, where a clarification gives
  competitive advantage
- Questions where a non-answer or an evasive answer is itself informative
- Topics the buyer may not have anticipated, where asking demonstrates sector expertise and
  builds evaluator confidence
- Anything suggesting the tender was written around a particular solution or supplier — and,
  separately, anything suggesting it was assembled from templates in a hurry, which predicts
  further defects
- Which unanswered questions will need to become documented assumptions in the response

---

## Step 8 — Close the loop

End your response with:

1. The deadline and time remaining, if the window is still open
2. A one-line prompt offering to convert any unanswered questions into a documented
   assumptions register once the buyer replies
3. If the pack requires third-party personal data (referee contact details, named staff CVs,
   TUPE data), a brief data protection flag — consent and lawful basis need confirming before
   those details are shared, and the user should check their organisation's data protection
   policy

---

## Edge cases

| Situation | Handling |
|---|---|
| **Question deadline is today or within hours** | Lead with the time remaining. Produce Artefact A first and completely; deliver Artefact B afterwards. Do not delay the submission set for analytical completeness. |
| **Question deadline has passed** | Say so at the top. Reframe Artefact A as an **Assumptions Register**: same numbering and references, but each entry states the assumption adopted, its basis, and the impact if wrong. Tone shifts from asking the buyer to recording an internal decision. Note whether the buyer accepts late questions or permits questions during evaluation clarification. |
| **Buyer permits no clarification questions** | Produce the Assumptions Register only. Do not produce Artefact A. |
| **One question per portal field** | Provide each question as a separate labelled block, self-contained with its own reference, sized to any stated character limit. |
| **Very thin tender** | The absence of information is the finding. Ask about everything material that is missing, and check whether a prior notice, PIN or pre-market engagement document supplies context. |
| **Large tender (100+ pages)** | Prioritise instructions to bidders, evaluation criteria, specification, and terms. Say if a full pass needs more time and ask which sections to prioritise. Never silently skip the terms schedule. |
| **Framework or call-off** | Distinguish framework-level terms (usually fixed and not open to clarification) from call-off terms. Do not ask what the framework agreement already settles. Where framework documents are not in the pack, ask for them. |
| **Re-bid or incumbent defence** | Where a competitor is incumbent, their information advantage is embedded in assumptions the buyer has not made explicit. Those are the most valuable questions. Where you are incumbent, be careful: questions revealing what you know can expose past performance issues. |
| **Multiple lots** | State clearly which lot each question relates to, and ask whether answers apply across all lots. |
| **Answers already issued in an amendment** | Cross-reference and do not re-ask. Note resolved items in Artefact B so the team can see they were considered. |
| **Public sector or regulated procurement** | Flag questions that approach the limits of what the buyer may disclose, and reframe as requests for published documentation. Never ask anything that could be read as canvassing — most ITTs prohibit it and the penalty is disqualification. |
| **User wants questions for one section only** | Comply, but list which other sections hold unresolved issues so they can decide whether to widen scope. |

---

## Quality bar — check before delivering

Artefact A fails if any of the following is true:

- A question contains internal commentary, rationale, risk language or priority markers
- A question reveals a capability gap, a win theme, or an intended solution
- A question lacks a document and paragraph reference
- Two issues are bundled into one question
- A question is leading, argumentative, or reads as lobbying
- A question restates something the tender already answers plainly
- Numbering restarts within the set, or duplicates
- The user would need to edit anything before sending it

Read Artefact A once as if you were the commissioner receiving it. If any question would
irritate you, confuse you, or tell you something about the bidder they did not intend to
share, rewrite it.

