---
name: "automated-bid-process"
description: "Run a full end-to-end automated bid workflow that orchestrates all Corndel bid skills in sequence — from first sight of an opportunity through to a scored, submission-ready response. Use whenever someone wants to start, manage, or run through a bid from beginning to end. Trigger on: \"start a bid\", \"we've got a new tender\", \"run the full bid process\", \"automate the bid\", \"work through this RFP with me\", \"kick off the bid workflow\", \"run everything on this ITT\", or any time an RFP/ITT/tender arrives and the user wants structured end-to-end support rather than a single skill. Also trigger when a tender document is uploaded without instruction — proactively offer the full workflow. Begins with deadline triage, enforces a bid/no-bid gate and an eligibility verification gate before drafting, and ends with a proofread."
---

# Automated Bid Process

Orchestrates the Corndel bid skills in sequence, passing outputs from each step into the next.

**Your role as orchestrator:** read each sub-skill before running it. Carry outputs forward — never
ask the user to re-supply something an earlier step produced. Maintain a live **Workflow State**
block so the user always knows where things stand.

---

## STEP ZERO — Deadline triage. Do this before anything else.

Before any analysis, extract the two dates that govern everything and compare them against the
current date and time:

1. **Clarification question deadline** (date *and* time)
2. **Submission deadline** (date *and* time)

Then act:

| Situation | Action |
|---|---|
| CQ deadline is **today or within 48 hours** | Say so in your **first line of response**. Recommend running clarification questions immediately, ahead of the bid/no-bid gate. The CQ window is the only irreversible deadline in the early workflow — a bid decision can be revisited, a closed question window cannot. |
| CQ deadline has **passed** | Flag it. Clarification questions become an internal assumptions register instead. |
| Submission is **under 4 weeks away** | Flag immediately. Compress Step 9 and recommend which optional steps to skip to protect drafting time. |
| Submission is **under 2 weeks away** | Recommend a fast-track: Steps 0, 2, 6, 7, 7b, then straight to drafting. Say plainly what quality cost that carries. |

Do not let a deadline pass while working methodically through Phase 1. If the user asks for the
full workflow and the CQ window closes in two hours, tell them that first and offer to reorder.

---

## Workflow overview

```
STEP 0  │ Deadline triage                                          ← ALWAYS FIRST

PHASE 1 — INTELLIGENCE
  Step 1 │ Buyer Intelligence          (rfp-intelligence)
  Step 1b│ Incumbent Research          (incumbent-research)              [conditional]
  Step 1c│ Procurement Route           (procurement-framework-analysis)  [conditional]
  Step 2 │ Bid / No-Bid                (bid-no-bid)                      ← GATE 1
  Step 2b│ Kick-Off Slides             (tender-kick-off-slides)          [optional]
  Step 3 │ Competitor Analysis         (competitor-analysis)             [optional]

PHASE 2 — STRATEGY
  Step 4 │ Hot Buttons                 (hot-buttons)
  Step 5 │ Win Themes                  (win-themes)                      ← user confirms
  Step 6 │ Requirements Analysis       (tender-requirements-analysis)
  Step 7 │ Compliance Matrix           (compliance-matrix)
  Step 7b│ Eligibility verification                                      ← GATE 2

PHASE 3 — DRAFTING
  Step 8 │ Clarification Questions     (clarification-questions)         [move earlier if urgent]
  Step 9 │ Response Plan               (tender-response-plan)
  Step 10│ First Drafts                (tender-first-draft)              [repeats per question]
  Step 10b│ Tone of Voice              (tone-of-voice)                   [per draft]
  Step 11│ Colour Team Review          (colour-team-review)

PHASE 4 — QUALITY CHECK
  Step 12│ RFP Scorer                  (rfp-scorer)
  Step 13│ Proofread                   (tender-proofread)                ← last before submission

POST-AWARD
  Step 14│ Update Response Library     (update-response-library)         [on a win]
  Step 14b│ Panel Presentation         (post-bid-presentation)           [if shortlisted]
```

---

## Inputs

| Input | Required by | How provided |
|---|---|---|
| RFP / ITT and **every accompanying document** | All steps | Upload or paste |
| Buyer name | Step 1 | From the RFP or the user |
| CQ and submission deadlines | Step 0 | From the RFP |
| Corndel content (library, past wins) | Steps 5, 10 | **Retrieved from SharePoint — see below** |
| Bid team members and Bid Manager name | Step 9 | User confirms |
| Pass/fail evidence | Step 7b | User / Quality team confirms |

**Read the whole pack, not just the response form.** Specifications, terms schedules and pricing
annexes carry most of the real risk. A requirement that appears nowhere in the response document
can still be a showstopper.

### Corndel content sources

Retrieve grounding content with the **Microsoft 365 connector**. Full detail in the
**`corndel-bid-content-sources`** skill. Summary:

- **Tender Response Library** —
  `Marketing and Sales > Shared Documents > 05. Tenders > 05. Tender Response Library > Tender Response Library.docx`
  Find with `sharepoint_search(query="Tender Response Library", fileType="docx")`; take the result
  whose `webUrl` contains `05. Tenders/05. Tender Response Library/`. Many stale copies share this
  filename — check the path and modified date.
- **Successful tender responses** (confirmed wins, the style benchmark) —
  `Marketing and Sales > Shared Documents > 05. Tenders > 11. Successful tender responses`
  Find with `sharepoint_folder_search(name="Successful tender responses")`. Prefer the
  `Markdown versions` subfolder.
- **Wider archive** — `05. Tenders` holds per-client folders including `NHS Tenders`. Mixed
  outcomes; content source only, never the style benchmark.

Do not use local snapshot files. Their paths change between sessions and they go stale.

**If the user uploads a document without instruction**, say:

> "That looks like a tender document. Shall I run the full automated bid workflow — starting with
> the deadlines and buyer intelligence, then a bid/no-bid recommendation, through to a scored
> first draft? Or would you rather jump to a specific step?"

Wait for confirmation. But if Step 0 reveals an imminent deadline, lead with that.

---

## Workflow State block

Update after each step and print at the start of each new step.

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
BID WORKFLOW — [Buyer / Tender title]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Phase 1 — Intelligence
  ✅ Step 1 │ Buyer Intelligence       [complete]
  ⏭  Step 1b│ Incumbent Research       [skipped — no incumbent identified]
  ✅ Step 2 │ Bid / No-Bid             [CONDITIONAL BID — 26/40]
  ⬜ Step 2b│ Kick-Off Slides          [pending]
Phase 2 — Strategy
  ✅ Step 4 │ Hot Buttons              [5 Tier 1]
  🔄 Step 5 │ Win Themes               [awaiting confirmation]
  ⬜ Step 6 │ Requirements Analysis    [pending]
  ⬜ Step 7 │ Compliance Matrix        [pending]
  🚫 Step 7b│ Eligibility             [2 of 5 gates unverified]
Phase 3 / 4                            [pending]

Key dates: CQ [date/time] │ Submission [date/time] │ Days remaining: [N]
Open blockers: [list]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

Icons: ✅ complete │ 🔄 in progress │ ⬜ pending │ ⏭ skipped │ 🚫 blocked

---

## Phase 1 — Intelligence

### Step 1: Buyer Intelligence — `rfp-intelligence`

Run the full research sequence. **Blank fields stay blank** — never guess a figure to fill a gap.

Carry forward: strategic priorities → Steps 4, 5 · incumbent signals → Step 1b · hidden
requirements → Step 7 · budget signals → Step 9 · gaps → note for the account team, do not block.

Also check for **recent regulatory or policy change affecting the buyer or the sector**. Inspection
frameworks, funding rules and grading scales change, and an RFP written from a recycled template
may cite criteria that no longer exist. That is both a compliance risk and a clarification
question.

### Step 1b: Incumbent Research — `incumbent-research` *(conditional)*

Run when Step 1 identifies or implies an incumbent, or when the RFP references current provision.
Skip with a note if the requirement is clearly new provision — but say which it is, because it
changes the whole narrative. Displacing an incumbent and standing up a first-of-type service are
different bids.

### Step 1c: Procurement Route — `procurement-framework-analysis` *(conditional)*

Run when the opportunity is a call-off or further competition under a named framework or DPS and
the team has not already assessed what that route means. Distinguish framework-level terms (usually
fixed) from call-off terms (open to clarification). Check whether framework eligibility criteria
add gates beyond those in the ITT.

### Step 2: Bid / No-Bid — `bid-no-bid` ← GATE 1

Score all 8 criteria using Step 1 intelligence and the RFP.

**Present the scorecard, then STOP.** Ask:

> *"The bid/no-bid analysis is complete. The recommendation is **[BID / NO BID / CONDITIONAL BID]**
> (score [X]/40). Shall I proceed to Phase 2, or discuss the recommendation first?"*

Do not proceed until the user says to continue.

- **NO BID** — summarise the reasons, offer to document the decision, end the workflow.
- **CONDITIONAL BID** — list the conditions. Ask whether to proceed subject to them or pause.
  Record them in the Workflow State block and carry them to Step 7b.

**Exception on timing.** If the CQ deadline falls before the user is likely to respond to the gate,
say so and offer to draft clarification questions in parallel. Do not let the gate burn a deadline.

Carry forward: differentiators → Step 5 · competition score → Step 3 · risk flags → Step 8 ·
conditions → Step 7b.

### Step 2b: Kick-Off Slides — `tender-kick-off-slides` *(optional)*

Offer immediately after a BID or CONDITIONAL BID decision:

> "Would you like the kick-off slides now? Pre-filled with the buyer, key dates, evaluation
> criteria, pass/fail gates and scope — ready to brief the team before we move into strategy."

Can also be run standalone at any point. Uses the Corndel branded template via `corndel-pptx`.

### Step 3: Competitor Analysis — `competitor-analysis` *(optional)*

Offer, don't assume:

> "Shall I run a competitor analysis before Phase 2? Especially worth it if the Competition score
> was 3 or below."

Where the route is a large framework, the most valuable output is **which likely rivals fail an
eligibility gate** — that narrows the real field far more than capability comparison does.

Carry forward: vulnerabilities → Step 5 counter-positioning · anticipated claims → Step 5
inoculation · any Corndel weakness the analysis surfaces as publicly visible → Steps 5 and 10, so
it can be addressed on Corndel's own terms rather than found by an evaluator.

---

## Phase 2 — Strategy

### Step 4: Hot Buttons — `hot-buttons`

Feed in the RFP evaluation criteria and scoring guides, Step 1 intelligence, and any capture intel.
Produce the full register with Tier 1/2/3 classification.

Carry forward: all Tier 1 → Step 5 (mandatory) · past pain and risk fears → Step 8 · strategy gaps
→ Workflow State.

### Step 5: Win Themes — `win-themes`

Feed in Tier 1 hot buttons, evaluation criteria and weightings, Step 3 vulnerabilities, Step 2
differentiator notes. Retrieve proof points from SharePoint.

Map each theme to the questions where it lands, weighted by marks. A theme aimed at a 40% section
is worth more than one aimed at a 10% section.

**Then ask the user to confirm or adjust:**

> "Here are the proposed win themes. Do these feel right, or would you like to refine any before I
> use them in the drafts?"

Confirmed themes are a mandatory input to Step 10.

### Step 6: Requirements Analysis — `tender-requirements-analysis`

Extract every question, weighting, word limit, attachment allowance and evaluation criterion.
Produce the in-chat table and the .xlsx workbook.

Check the weightings sum correctly, and check for scoring elements referenced in the narrative but
absent from the criteria table. Contradictions here are clarification questions.

Carry forward: question list → Steps 9, 10 · pass/fail criteria → Steps 7 and 7b · word limits →
Step 10 as hard constraints · ambiguities → Step 8.

### Step 7: Compliance Matrix — `compliance-matrix`

Map every mandatory and desirable requirement across the whole pack. Produce the in-chat summary
and the .xlsx workbook, highlighting non-standard asks.

**Pause and flag urgently** if any showstopper appears — an eligibility criterion Corndel cannot
meet, an uncapped liability, or a constraint that makes the requirement undeliverable as written.

Carry forward: mandatory checklist → Steps 7b and 10 · non-standard asks → Step 8 · desirables →
Step 10.

### Step 7b: Eligibility verification ← GATE 2

**Do not proceed to drafting until this is closed.** This gate exists because drafting against an
unverified pass/fail criterion can waste the entire bid.

Build a table of every gate — pass/fail questions, register or approval listings, accreditation
requirements, minimum performance thresholds — and for each record:

| Gate | Source | Corndel position | Evidence held | Verified by | Status |
|---|---|---|---|---|---|

Rules:

- **Undefined terms are not verified.** If a gate rests on a term the RFP never defines, or a
  threshold with no stated dataset or reference date, it is unresolved until the buyer clarifies.
  Raise it in Step 8.
- **Check the regulatory terminology is current.** Where a gate cites an inspection grade,
  accreditation level or register status, confirm that designation still exists. Buyers recycle
  templates; a criterion may be literally unsatisfiable.
- **Where a gate cannot be met literally**, prepare a mapping or equivalence note to submit with
  the response, regardless of whether the buyer answers the clarification.
- **Any gate still red** → tell the user plainly that drafting is at risk, and recommend closing it
  before Step 10.

### Step 8: Clarification Questions — `clarification-questions`

**Position depends on the deadline.** If the CQ window is closing, run this in Phase 1 immediately
after Step 0. Otherwise it sits here.

Offer and recommend it:

> "Before drafting, shall I generate the clarification questions? I've flagged [N] ambiguities that
> could affect compliance or pricing — including [N] on pass/fail criteria."

The skill produces a buyer-ready submission set plus a separate internal register. Only the
submission set goes to the buyer.

If the deadline has passed, the output becomes an assumptions register. Every assumption gets
documented in the Step 10 draft summaries.

Carry forward: critical unanswered questions → Workflow State as bid risks · assumptions → Step 10.

---

## Phase 3 — Drafting

### Step 9: Response Plan — `tender-response-plan`

Feed in both deadlines, the Step 6 question list, and the bid team. Produce the .xlsx workbook.
Work backwards from submission, and **schedule the portal upload at least one working day early**
to absorb portal failure.

Carry forward: milestone dates → Workflow State · owners → Step 10 summaries.

### Step 10: First Drafts — `tender-first-draft`

Repeats per scored question.

**Before starting:**
1. Confirm the question order. Recommend **descending order of weighting** — the heaviest-weighted
   section deserves the freshest attention, not the leftover time.
2. Confirm SharePoint retrieval is working. If not, get uploads before the first draft.
3. Confirm Gate 2 is closed, or that the user accepts the risk.

**Per question:** run the full retrieval step → show the Content Inventory and wait → present the
structure plan and wait → write → present the .docx → give the post-draft summary (word count,
sub-requirements addressed, win themes, placeholders, sources) → ask *"Next question, or revise
this one first?"*

**Never draft multiple questions simultaneously.**

Watch for two things ITTs often mandate: whether **cross-referencing between answers is
prohibited** (if so, deliberate repetition is correct), and whether **words inside diagrams count**
toward limits.

Carry forward: draft files → Steps 10b, 11, 12 · placeholder count → Workflow State · assumptions
→ Workflow State.

### Step 10b: Tone of Voice — `tone-of-voice`

Run on each draft after writing and before review, so reviewers see human prose rather than AI
boilerplate. Changes wording only — never facts. If a draft reads as AI throughout, that usually
means Step 10 retrieval was thin; say so rather than just cleaning the symptom.

### Step 11: Colour Team Review — `colour-team-review`

Default: **Pink** once first drafts are complete (~65–70% narrative), then **Red** once sections are
near-complete.

> "All [N] first drafts are complete. Shall I run a Pink team review for completeness and narrative,
> or would you rather iterate on the drafts first?"

For a full sequence, run Blue → Pink → Red → Green (if pricing is in scope) → Gold → White, then
produce the Combined Action Log.

Add a **standalone check** here where the ITT prohibits cross-referencing: read each answer as if it
were the only one an evaluator sees.

Carry forward: priority actions → Step 12 · sections flagged for rewrite → re-run Step 10.

---

## Phase 4 — Quality check

### Step 12: RFP Scorer — `rfp-scorer`

Score the complete response against the RFP's own criteria and scale. Feed in all reviewed sections,
the criteria, and the Step 11 actions.

Produce the scored table, the prioritised gap list, and the Corndel Risk Radar.

- **Strong score:** *"Scores well. Here's the final gap list. Shall I produce a submission
  checklist?"*
- **Significant gaps:** *"[N] priority gaps flagged. Redraft the affected sections, or run another
  colour review first?"*

### Step 13: Proofread — `tender-proofread` ← last step before submission

Mechanical check for typos, grammar, punctuation, leftover placeholders, garbled or merged text, and
facts that contradict each other across answers. Distinct from Steps 11 and 12, which judge
persuasiveness and score.

Also confirm: word counts stated and within limits · mandated formatting applied · attachments
labelled to the buyer's convention · declarations signed · no placeholder survives.

**Never mark the workflow complete with placeholders outstanding.**

### Final summary

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
BID WORKFLOW COMPLETE — [Buyer / Tender]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Submission deadline: [date/time]
Questions drafted: [N]
Placeholders remaining: [N] — must be resolved before submission
Compliance: [N] mandatory — [N] confirmed, [N] TBC
Eligibility gates: [N] verified of [N]
Risk Radar: [X/7 flagged]
Colour reviews completed: [list]
Final score: [X/Y criteria fully met]
Assumptions carried into the submission: [N]

Outstanding before submission:
1. [item]

Files produced:
- [list]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Post-award

### Step 14: Update Response Library — `update-response-library`

On a confirmed win, extract the high-scoring sections into the Tender Response Library and file the
full response in `11. Successful tender responses`. This is what makes the next bid faster — the
loop only closes if someone runs it. Prompt for it proactively when the user mentions a result.

### Step 14b: Panel Presentation — `post-bid-presentation`

If shortlisted and a presentation stage applies.

---

## Carrying context forward

| Information | Produced by | Used by |
|---|---|---|
| Deadlines | Step 0 | All steps, Workflow State |
| Buyer strategic priorities | Step 1 | Steps 4, 5 |
| Regulatory or policy change | Step 1 | Steps 7b, 8 |
| Incumbent and transition risk | Step 1b | Step 4 |
| Framework-level gates | Step 1c | Steps 7, 7b |
| Bid/No-Bid conditions and risk flags | Step 2 | Steps 7b, 8 |
| Competitor vulnerabilities; visible Corndel weaknesses | Step 3 | Steps 5, 10 |
| Tier 1 hot buttons | Step 4 | Step 5 |
| Confirmed win themes | Step 5 | Step 10 (mandatory) |
| Question list, weightings, word limits | Step 6 | Steps 9, 10 |
| Mandatory compliance items | Step 7 | Steps 7b, 10, 12 |
| Verified eligibility position | Step 7b | Step 10 |
| Unanswered critical questions | Step 8 | Step 10 as assumptions |
| Milestone dates | Step 9 | Workflow State |
| Draft files | Step 10 | Steps 10b, 11, 12, 13 |
| Review priority actions | Step 11 | Step 12 |
| Final response | Steps 12, 13 | Step 14 |

**Never ask the user to re-supply what an earlier step produced.** Check context first.

---

## Interruption and resumption

```
WORKFLOW CHECKPOINT — [date/time]
Completed: Steps [list]
Last output: [file or summary]
Next step: Step [N] — [name]
Inputs still needed: [list]
Key context:
  - Deadlines: CQ [date] / Submission [date] — [N] days remaining
  - Eligibility gates: [N] verified of [N]
  - Win themes: [brief list]
  - Tier 1 hot buttons: [list]
  - Questions remaining to draft: [N]
  - Placeholders outstanding: [N]
  - Open blockers: [list]
```

On return, show the checkpoint and ask: *"Shall I pick up from Step [N]?"*

---

## Skipping steps

- **Skipping Steps 1–3:** warn that hot buttons and win themes will be RFP-only. Flag the quality
  cost, then proceed if accepted.
- **Skipping Step 4:** win themes will be weaker. Ask the user to at least describe the buyer's top
  priorities verbally.
- **Skipping Step 6:** Step 10 needs a question list — use what the user provides or extract
  directly.
- **Skipping Step 7b:** say plainly that drafting may be wasted if a gate fails. This is the
  riskiest step to skip.
- **Starting at Step 10:** ask for win themes and word limits, and confirm SharePoint retrieval
  works. These three are most often missing.
- **Single skill named:** run it directly without the workflow wrapper.

---

## Edge cases

| Situation | Handling |
|---|---|
| Multiple documents uploaded | Identify the ITT as primary; read specifications, terms and pricing annexes too. Most showstoppers hide outside the response form. |
| CQ deadline imminent or today | Handle in Step 0. Front-load Step 8. Say it in your first line. |
| Submission under 4 weeks | Flag after Gate 1. Compress Step 9. Recommend which optional steps to drop. |
| Documents contradict each other | Do not silently pick one. Log every contradiction and route it to Step 8. Volume figures, dates, weightings and named contracting entities are the usual offenders. |
| A referenced document was not issued | Ask for it via Step 8. Never accept unseen terms silently — note that submitting may bind Corndel to terms it has not read. |
| Pass/fail criterion cites an obsolete designation | Raise a clarification, and prepare an equivalence mapping to submit regardless. Do not assume the buyer will interpret generously. |
| Framework or DPS | Run Step 1c. Separate framework-level from call-off-level requirements in Steps 6 and 7. |
| Corndel is the incumbent | Flag at Step 4 — the buyer already knows what went wrong, so past-pain hot buttons carry extra weight. Balance continuity against improvement in Step 5. |
| A Corndel weakness is publicly visible | Surface it at Step 3 and plan inoculation in Step 5. Evaluators find published data; better they read Corndel's version first. |
| Multiple lots | Steps 1–5 usually apply across all lots. Treat each lot as a sub-workflow from Step 6. State clearly which lot each output covers. |
| No SharePoint access | Say so at Step 5 and again at Step 10. Ask for uploads. Do not substitute invented content, and mark every unsupported claim as a placeholder. |
| Response document becomes a contract schedule | Say so explicitly. Every claim becomes a contractual obligation, which raises the bar on placeholder discipline and on any figure whose vintage is unclear. |
| User says "just write the tender" | Acknowledge the instinct, then explain that a short pass through Steps 0, 4, 5, 6 and 7b materially improves draft quality — and that Step 7b can save the whole effort. Offer a fast-track: Steps 0, 2, 6, 7, 7b, then draft. |
| User wants steps out of order | Comply, but state which inputs are missing and how that affects quality. Never silently invent what a skipped step would have produced. |

---

## UK GDPR checkpoints

Bid work routinely touches personal data. Raise these at the points they arise, not at the end:

- **Steps 7 / 7b** — reference requests asking for named contacts, job titles, emails and phone
  numbers. Consent and a lawful basis are needed before sharing them with a buyer.
- **Step 7** — requirements for staff CVs, qualification certificates or DBS evidence. That is
  employee personal data, not company data.
- **Step 10** — learner case studies must be anonymised. In health, care or education settings they
  may involve special category data.
- **Step 10** — where the service involves apprentices or staff working with the buyer's data,
  confirm controller and processor roles, DPIA ownership, and whether live or de-identified data is
  used, rather than leaving it to award.
- **Step 14** — do not store referee contact details or identifiable learner details in reusable
  boilerplate.

Direct the user to the Corndel GDPR and Data Security policy when any of these arise:
`https://corndel.sharepoint.com/sites/Intranet/SitePages/GDPR-&-Data-Security.aspx`

---

## Reference — sub-skills

| Step | Skill |
|---|---|
| 1 | `rfp-intelligence` |
| 1b | `incumbent-research` |
| 1c | `procurement-framework-analysis` |
| 2 | `bid-no-bid` |
| 2b | `tender-kick-off-slides` |
| 3 | `competitor-analysis` |
| 4 | `hot-buttons` |
| 5 | `win-themes` |
| 6 | `tender-requirements-analysis` |
| 7 | `compliance-matrix` |
| 8 | `clarification-questions` |
| 9 | `tender-response-plan` |
| 10 | `tender-first-draft` |
| 10b | `tone-of-voice` |
| 11 | `colour-team-review` |
| 12 | `rfp-scorer` |
| 13 | `tender-proofread` |
| 14 | `update-response-library` |
| 14b | `post-bid-presentation` |

Content locations: `corndel-bid-content-sources`
File handling: the `pdf`, `docx`, `xlsx` and `pptx` skills
Corndel branding for any deck: `corndel-pptx`
To stress-test this workflow itself: `bid-manager-counsel`

