---
name: automated-bid-process
description: >
  Run a full end-to-end automated bid workflow that orchestrates all Corndel bid skills
  in sequence — from first sight of an opportunity through to a scored, submission-ready
  response. Use this skill whenever someone wants to start, manage, or run through a bid
  from beginning to end. Trigger on: "start a bid", "we've got a new tender", "run the
  full bid process", "automate the bid", "work through this RFP with me", "kick off the
  bid workflow", "run everything on this ITT", or any time an RFP/ITT/tender document
  arrives and the user wants structured end-to-end support rather than a single skill.
  Also trigger when the user uploads a tender document without a specific instruction —
  proactively offer to run the full workflow. Orchestrates: rfp-intelligence,
  bid-no-bid, competitor-analysis, hot-buttons, win-themes, tender-requirements-analysis,
  compliance-matrix, clarification-questions, tender-response-plan, tender-first-draft,
  tone-of-voice, colour-team-review, rfp-scorer, and tender-kick-off-slides.
---

# Automated Bid Process

Orchestrates all Corndel bid skills in sequence, passing outputs from each step as
inputs to the next. The workflow runs in four phases with **two hard gates**: the
bid/no-bid decision (Step 2) and the pre-submission gate (Step 13).

**Grounded in real outcomes.** Steps 10, 12 and 13 are calibrated against Corndel's
**bid outcomes register** — the record of why past bids were won and lost. The dominant
lesson from that register: Corndel does not lose on price (it scores at or near the top
on cost almost every time); it loses on quality *depth and specificity*, repeatedly
scoring the fatal middle band ("Acceptable / Satisfactory / more detail needed"). The
recurring weaknesses below must be designed *out* at drafting, not merely caught at
scoring.

**Your role as orchestrator:** Read each sub-skill's SKILL.md before running it.
Carry outputs forward — do not ask the user to re-supply information that a previous
step already produced. Maintain a live **Workflow State** block (see below) that you
update after each step so the user always knows where things stand.

---

## Workflow overview

```
PHASE 1 — INTELLIGENCE
  Step 1 │ Buyer Intelligence          (rfp-intelligence)
  Step 2 │ Bid / No-Bid               (bid-no-bid)          ← GATE
  Step 2b│ Kick-Off Slides             (tender-kick-off-slides) [optional]
  Step 3 │ Competitor Analysis         (competitor-analysis) [optional]

PHASE 2 — STRATEGY
  Step 4 │ Hot Buttons                 (hot-buttons)
  Step 5 │ Win Themes                  (win-themes)
  Step 6 │ Requirements Analysis       (tender-requirements-analysis)
  Step 7 │ Compliance Matrix           (compliance-matrix)

PHASE 3 — DRAFTING
  Step 8 │ Clarification Questions     (clarification-questions) [optional]
  Step 9 │ Response Plan               (tender-response-plan)
  Step 10│ First Drafts                (tender-first-draft)       [repeats per question]
         │   ↳ Recurring-Weakness Checklist applied BEFORE each draft (mandatory)
  Step 10b│ Tone of Voice              (tone-of-voice)            [de-AI pass per draft]
  Step 11│ Colour Team Review          (colour-team-review)

PHASE 4 — QUALITY CHECK
  Step 12│ RFP Scorer                  (rfp-scorer)              [register-calibrated]
  Step 13│ Pre-Submission Gate         (compliance reconcile + human sign-off)  ← GATE
```

---

## Starting the workflow

### Inputs

Collect the following before beginning. Steps 1–3 need only the first two items;
later steps use what earlier steps have produced.

| Input | Required by | How provided |
|---|---|---|
| RFP / ITT document | All steps | Upload or paste |
| Buyer name | Step 1 | From RFP or user |
| Submission deadline | Step 9 | From RFP or user |
| Tender Response Library access | Step 10 | Google Drive / SharePoint connector, or user uploads |
| Bid team members / Bid Manager name | Step 9 | User confirms |
| Win themes (if pre-existing) | Step 10 | User provides or Step 5 produces them |

If the user uploads a document without further instruction, say:

> "I can see you've uploaded what looks like a tender document. Shall I run the full
> automated bid workflow — starting with buyer intelligence, then a bid/no-bid
> recommendation, and through to a scored first draft? Or would you prefer to jump
> straight to a specific step?"

Wait for confirmation before starting.

---

## Workflow State block

Maintain this block throughout the conversation. Update it after each step completes.
Print it at the start of each new step so the user always knows the current position.

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
BID WORKFLOW — [Buyer name / Tender title]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Phase 1 — Intelligence
  ✅ Step 1 │ Buyer Intelligence       [complete]
  ✅ Step 2 │ Bid / No-Bid             [BID — score 31/40]
  ⬜ Step 2b│ Kick-Off Slides          [pending]
  ⏭  Step 3 │ Competitor Analysis      [skipped by user]
Phase 2 — Strategy
  ✅ Step 4 │ Hot Buttons              [complete — 4 Tier 1 hot buttons]
  🔄 Step 5 │ Win Themes               [in progress]
  ⬜ Step 6 │ Requirements Analysis    [pending]
  ⬜ Step 7 │ Compliance Matrix        [pending]
Phase 3 — Drafting
  ⬜ Step 8 │ Clarification Questions  [pending]
  ⬜ Step 9 │ Response Plan            [pending]
  ⬜ Step 10│ First Drafts             [pending — N questions]
  ⬜ Step 10b│ Tone of Voice          [pending — de-AI pass]
  ⬜ Step 11│ Colour Team Review       [pending]
Phase 4 — Quality Check
  ⬜ Step 12│ RFP Scorer               [pending — register-calibrated]
  ⬜ Step 13│ Pre-Submission Gate      [pending — GATE]

Key dates: Submission [date] │ CQ deadline [date or TBC]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

Status icons: ✅ complete │ 🔄 in progress │ ⬜ pending │ ⏭ skipped │ 🚫 blocked

---

## Phase 1 — Intelligence

### Step 1: Buyer Intelligence
**Skill:** `/mnt/skills/user/rfp-intelligence/SKILL.md`

Read the skill before running. Run the full research sequence from that skill.

**Carry forward into later steps:**
- Buyer's stated strategic priorities → feed into Step 4 (Hot Buttons)
- Identified incumbent → flag as hot button (transition risk)
- Hidden/implied requirements → feed into Step 7 (Compliance Matrix)
- Budget ceiling → flag for Step 9 (Response Plan) commercial context
- Intelligence gaps → note for account team; do not block progress

---

### Step 2: Bid / No-Bid ← HARD GATE
**Skill:** `/mnt/skills/user/bid-no-bid/SKILL.md`

Read the skill before running. Score all 8 criteria using the buyer intelligence
from Step 1 and the RFP.

**After producing the scorecard, STOP and present it to the user.**

Ask: *"The bid/no-bid analysis is complete. The recommendation is **[BID / NO BID /
CONDITIONAL BID]** (score: [X]/40). Shall I proceed to Phase 2, or would you like to
discuss the recommendation first?"*

**Do not proceed to Phase 2 until the user explicitly says to continue.**

**If NO BID:** Summarise the key reasons, offer to document the decision, and end the
workflow. Do not continue.

**If CONDITIONAL BID:** List the conditions that must be resolved. Ask whether the
user wants to proceed subject to those conditions or pause until they are resolved.
Document the conditions in the Workflow State block.

**Carry forward:**
- Differentiators score and notes → feed into Step 5 (Win Themes)
- Competition score → feed into Step 3 (Competitor Analysis) if running
- Key risk flags → feed into Step 8 (Clarification Questions)

---

### Step 2b: Kick-Off Slides *(optional)*
**Skill:** `/mnt/skills/user/tender-kick-off-slides/SKILL.md`

**Offer this step immediately after a BID decision.** Ask:

> "Great — we're bidding. Would you like me to generate the kick-off meeting slides now?
> They'll be pre-filled with the buyer name, key dates, evaluation criteria, and scope
> from the RFP — ready to share with the team before we move into strategy."

If the user confirms, read the skill before running. Feed in:
- The RFP / ITT document (already in context)
- Bid Lead name (ask if not yet provided)
- Any team member names already known

Produce the Corndel-branded 7-slide .pptx deck.

If the user declines, mark Step 2b as ⏭ skipped and move to Step 3.

**Note:** This step can also be run standalone at any point — if the user asks for
kick-off slides mid-workflow, run the skill immediately using whatever context is
already available.

---

### Step 3: Competitor Analysis *(optional)*
**Skill:** `/mnt/skills/user/competitor-analysis/SKILL.md`

**Offer this step, but do not run it automatically.** After the gate decision, ask:

> "Would you like me to run a competitor analysis before we move into strategy?
> It's especially useful if the Competition score was 3 or below."

If the user declines, mark Step 3 as ⏭ skipped and move to Phase 2.

If running: read the skill before running. Use the RFP signals and buyer intel from
Steps 1–2. Note any QA / Multiverse / Cambridge Spark — the skill has battlecard
intelligence for those three.

**Carry forward:**
- Competitor vulnerabilities → feed into Step 5 (Win Themes) for counter-positioning
- Anticipated competitor claims → feed into Step 5 for inoculation messaging
- Strategic implications → note in Workflow State for bid writers

---

## Phase 2 — Strategy

### Step 4: Hot Buttons
**Skill:** `/mnt/skills/user/hot-buttons/SKILL.md`

Read the skill before running. Feed in:
- RFP (evaluation criteria, Section M / PWS / scoring guides)
- Buyer intelligence from Step 1 (strategic priorities, acquisition history)
- Any sales or capture intel the user provides

Produce the full Hot Button Register with Tier 1/2/3 classification.

**Carry forward:**
- All Tier 1 hot buttons → mandatory inputs for Step 5 (Win Themes)
- Strategy gaps → note in Workflow State; flag for account team
- Past pain / risk fear hot buttons → feed into Step 8 (Clarification Questions)

---

### Step 5: Win Themes
**Skill:** `/mnt/skills/user/win-themes/SKILL.md`

Read the skill before running. Feed in:
- Tier 1 hot buttons from Step 4
- RFP evaluation criteria
- Competitor vulnerabilities from Step 3 (if run)
- Differentiator notes from Step 2 (bid/no-bid scorecard)

Produce 3–5 named win themes with proof points and expression guidance.

**After producing themes, ask the user to confirm or adjust before continuing.**

> "Here are the proposed win themes. Do these feel right, or would you like to
> refine any before I use them in the drafts?"

**Carry forward:**
- Confirmed win themes → mandatory input for Step 10 (First Drafts)
- Expression guidance → share with bid writers before Step 10

---

### Step 6: Requirements Analysis
**Skill:** `/mnt/skills/user/tender-requirements-analysis/SKILL.md`

Read the skill before running. Extract every question, weighting, word limit, and
evaluation criterion from the RFP into the structured register.

Produce:
- In-chat table of all questions with metadata
- Downloadable .xlsx workbook (Requirements Register + Bid Planner tabs)

**Carry forward:**
- Full question list → input for Step 9 (Response Plan) and Step 10 (First Drafts)
- Pass/fail criteria → flag immediately; feed into Step 7 (Compliance Matrix)
- Word limits per question → carry into Step 10 as hard constraints
- Flags and ambiguities → feed into Step 8 (Clarification Questions)

---

### Step 7: Compliance Matrix
**Skill:** `/mnt/skills/user/compliance-matrix/SKILL.md`

Read the skill before running. Map every mandatory ("must") and desirable ("should")
requirement from the RFP.

Produce:
- In-chat summary with mandatory / desirable counts and risk flags
- Downloadable .xlsx workbook (Compliance Matrix + Mandatory Checklist tabs)

**If any showstopper mandatory requirements are identified** (e.g. an eligibility
criterion Corndel cannot meet), pause and flag urgently to the user before continuing.

**Carry forward:**
- Mandatory requirements checklist → bid team must track compliance against this
- Desirable requirements → note which to address in Step 10 drafts
- Non-standard asks → flag for account team and highlight in Step 8

---

## Phase 3 — Drafting

### Step 8: Clarification Questions *(optional)*
**Skill:** `/mnt/skills/user/clarification-questions/SKILL.md`

**Offer this step and recommend it, but do not run automatically.** Ask:

> "Before we start drafting, would you like me to generate a clarification question log?
> I've flagged [N] ambiguities across the RFP that could affect compliance or pricing.
> This is especially important if the CQ deadline is still open."

If the CQ deadline has passed, flag this but still offer — questions become internal
assumptions rather than buyer-facing.

**Carry forward:**
- CRITICAL questions → feed into Workflow State as bid risks if unanswered
- Internal assumptions (if deadline passed) → document in Step 10 draft summaries

---

### Step 9: Response Plan
**Skill:** `/mnt/skills/user/tender-response-plan/SKILL.md`

Read the skill before running. Feed in:
- Submission deadline (from RFP or confirmed by user)
- CQ deadline (from RFP)
- Full question list from Step 6
- Bid team members / Bid Manager name (ask user if not yet provided)

Produce the populated .xlsx workbook (Project Plan + Docs to Submit + RACI tabs).

After presenting the file, note the key milestones in the Workflow State block.

**Carry forward:**
- Milestone dates → use in Workflow State for remaining steps
- Owner assignments → reference in Step 10 draft summaries

---

### Step 10: First Drafts
**Skill:** `/mnt/skills/user/tender-first-draft/SKILL.md` (updated version with
mandatory retrieval step)

Read the skill before running. This step repeats for each scored question.

**Before starting any question:**
1. Confirm the question list with the user: *"I'm ready to draft. The requirements
   analysis identified [N] questions. Shall I work through them in order, or start
   with a specific question?"*
2. Check for local TRL and feedback snapshots — these are the fastest source and
   should be tried first before any connector:
   - TRL snapshot: `C:\Users\HarryHopla\AppData\Roaming\Claude\local-agent-mode-sessions\0333aa08-c819-4bf7-8a5d-32afd181c4e5\71d05db8-61cf-4403-99b0-e3aa11abd102\local_8c8808d0-1a35-4b97-a8aa-6d9baf2e52f3\outputs\tender-response-library-latest.md`
   - Feedback snapshot: `C:\Users\HarryHopla\AppData\Roaming\Claude\local-agent-mode-sessions\0333aa08-c819-4bf7-8a5d-32afd181c4e5\71d05db8-61cf-4403-99b0-e3aa11abd102\local_8c8808d0-1a35-4b97-a8aa-6d9baf2e52f3\outputs\tender-feedback-latest.md`
   If the local files exist (refreshed every Friday), the drafting step can proceed
   without a SharePoint connector. Fall back to the connector only if files are absent.

**Recurring-Weakness Checklist — MANDATORY before every draft (do not skip, even on the
fast-track).** These are the gaps that have repeatedly scored Corndel 1–2 out of 4 and lost
bids in the bid outcomes register. Whenever a question touches one of these, the draft must
address it explicitly — a named owner, a number, or a named example, not a general claim.
Drafting without resolving the relevant items is what produces "Satisfactory" scores.

| # | Recurring weakness | What the draft must contain | Register evidence |
|---|---|---|---|
| 1 | **Delivery-team teaching qualifications** | Named staff holding *or working towards* L5+ teaching qualifications — not occupational competency alone | MFT Q2.8 scored 1; DWP L6 "high tutor ratio" |
| 2 | **Retention & leaver rates** | Actual retention figure, leaver volume, and trend over time | MOD DA4 scored 30 ("leavers ~1/3, not improved") |
| 3 | **Functional skills depth** | How maths/English are prioritised, readiness determined, and tutor assigned promptly (not a 90-day wait) | MFT Q2.7 scored 1 |
| 4 | **Named SLA / KPI owners** | Formal SLAs/KPIs with a *named individual* accountable, plus response times / helpdesk handling | Cabinet Office Q5.1 ("absent SLAs/KPIs and owners") |
| 5 | **Escalation thresholds & CI loop** | What counts as "serious", escalation route, and how feedback *drives* continuous improvement; peak/backlog contingency | Cabinet Office Q6.1/Q7.1; DWP L3/L5 (escalation) |
| 6 | **Buyer-specific evidence** | Metrics and case studies tied to *this* buyer/sector — not portfolio-level claims needing later baselining | BT ("portfolio level"); MFT ("link to MFT spec") |
| 7 | **Standards / scope coverage** | Explicit, complete coverage of every required standard/lot (incl. devolved/SCQF where relevant) | BT (all 3 RFIs lost on scope); DWP L6 |

Carry the relevant rows into each draft as hard content requirements. If the source library
cannot evidence an item, flag it as a gap for Harry — never fabricate a figure or a name.

**For each question:**
- Run the full retrieval step (Step 0 of the tender-first-draft skill) before writing
- Show the Content Inventory and wait for confirmation
- Present the structure plan and wait for confirmation
- Write the draft
- Present the .docx file
- Show the post-draft summary (word count, win themes covered, placeholders, sources)
- Ask: *"Next question, or would you like to revise this draft first?"*

**Do not draft multiple questions simultaneously.** Complete, confirm, and present
each one before moving to the next.

**Carry forward:**
- All completed draft files → input for Step 11 (Colour Team Review)
- Placeholder count across all drafts → flag in Workflow State
- Assumptions made → document in Workflow State

---

### Step 10b: Tone of Voice
**Skill:** `/mnt/skills/user/tone-of-voice/SKILL.md`

Read the skill before running. Run a **de-AI tone pass on every draft produced in Step 10**
before it goes to colour team review. First drafts retrieved and assembled from the library
and reworked by the model frequently carry AI tells (inflated vocabulary, rule-of-three
triplets, negative parallelisms, compulsive summaries, em-dash and bold overkill). These
read as generic or low-effort to evaluators and should be stripped before any human review.

Feed in:
- Each completed `tender-draft-*.docx` from Step 10
- The house-voice grounding (local TRL snapshot or `corndel-tender-response-library_in_markdown.md`) if available

Produce, per draft:
- A tells log (patterns found, original vs. rewritten, **Facts changed: 0**)
- A rewritten `tender-draft-[id]-tone.docx` sitting alongside the original

**This pass changes wording only — never facts, figures, names, or proof points.** Any
puffery that was standing in for a missing metric is flagged `[NEEDS FACT]` for Harry, not
invented. If a tell cannot be removed without touching a fact, the fact stays and is flagged.

**Carry forward:**
- Rewritten (tone-passed) drafts → these become the input to Step 11, not the originals
- `[NEEDS FACT]` flags → add to Workflow State as outstanding actions


**Skill:** `/mnt/skills/user/colour-team-review/SKILL.md`

Read the skill before running.

**Default approach:** Run a **Pink** review once first drafts are complete (narrative
completeness at ~65–70%), then a **Red** review once all sections are near-complete.
Review the **tone-passed** drafts from Step 10b, not the raw Step 10 originals.

Ask the user: *"All [N] first drafts are complete. Shall I run a Pink team review now
to check completeness and narrative, or would you prefer to iterate on the drafts first?"*

If the user wants a full colour sequence, run Blue → Pink → Red → (Green if pricing
is in scope) → Gold → White in order. After all reviews, produce the Combined Action
Log.

**Carry forward:**
- Priority actions from the review → feed into Step 12 (RFP Scorer) context
- Any sections flagged for rewrite → offer to re-run Step 10 for those sections

---

## Phase 4 — Quality Check

### Step 12: RFP Scorer
**Skill:** `/mnt/skills/user/rfp-scorer/SKILL.md`

Read the skill before running. Score the complete draft response against the RFP's
own evaluation criteria.

Feed in:
- All completed and reviewed draft sections (consolidated)
- RFP with evaluation criteria and scoring scale
- Priority actions from Step 11 (Colour Team Review) as context
- **The bid outcomes register** (feedback snapshot / SharePoint) — for calibration

**Calibrate against real outcomes — do not score on optimism.** The register shows
Corndel has repeatedly rated its own responses as strong, only for evaluators to moderate
them to "Acceptable / Satisfactory" (e.g. Cabinet Office: straight 66s; MFT: 1–2 out of 4
on the decisive questions). Before assigning a score to a section, find the closest
historical analogue in the register and ask: *did a response like this actually score well,
or did it land in the middle band?* Where a draft resembles a past "Satisfactory" answer,
score it as such and flag the gap — a flattering score here is the failure mode.

Produce:
- Scored table (one row per criterion, using the RFP's own scale)
- For each criterion, the **closest register analogue and its real moderated score**, so the
  prediction is anchored to history rather than to the model's own confidence
- Prioritised gap list
- Corndel Risk Radar — confirm each of the 7 recurring weaknesses (see Step 10 checklist)
  is evidenced in the final draft, not just present in intent

**After scoring:**

If the score is strong (most criteria at or near maximum):
> "The response scores well. Here is the final gap list. Shall I produce a submission
> checklist to close out the remaining items?"

If the score reveals significant gaps:
> "The scoring has flagged [N] priority gaps. Would you like me to redraft the
> affected sections, or run a further colour team review first?"

---

### Step 13: Pre-Submission Gate ← HARD GATE
**No sub-skill — orchestrator-run reconciliation plus human sign-off.**

The second hard gate. The response is not "submission-ready" until this passes. Bid/no-bid
gates entry; this gates exit. Run it after scoring, before any final summary.

**1. Mandatory compliance reconciliation.** Take the mandatory checklist from Step 7 and tick
each item against the *actual final draft text* — not intent, not the plan. Any mandatory not
evidenced is a disqualification risk under PCR 2015 / Procurement Act 2023. Produce a table:
Requirement │ Where evidenced (section) │ Status (✅ / ❌). Stop and flag any ❌ before continuing.

**2. Recurring-weakness confirmation.** Confirm every applicable Step 10 checklist item is
evidenced with a name, number, or named example. List any that slipped back to a general claim.

**3. Claim verification.** Every load-bearing figure (ratios, ROI, achievement/retention rates,
Ofsted rating, QAR) must be current and buyer-applicable. Flag any drawn from a snapshot older
than 7 days, or presented at portfolio level without buyer baselining.

**4. Human sign-off — required.** Present the reconciliation to Harry and record explicit
approval before the response is treated as final:
> "Pre-submission gate: [N] mandatories evidenced / [N] outstanding. [N] recurring weaknesses
> confirmed. [N] claims flagged for verification. Do you approve this as submission-ready, or
> shall I return to drafting?"

**Do not produce the submission-ready summary until Harry approves.** Record the approval
(who / when) in the Workflow State block as the audit trail.

---

**Final workflow summary** — after Step 13, produce:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
BID WORKFLOW COMPLETE — [Buyer / Tender name]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Submission deadline: [date]
Questions drafted: [N]
Total placeholders remaining: [N] — must be resolved before submission
Compliance matrix: [N] mandatory requirements — [N] confirmed, [N] TBC
Risk Radar: [X/7 risks flagged]
Colour reviews completed: [list]
Final score: [X/Y criteria fully met]
Pre-submission gate: [PASSED / OUTSTANDING] — approved by [name] [date]
Mandatory compliance: [N/N evidenced]

Outstanding actions before submission:
1. [item]
2. [item]
...

Files produced:
- compliance-matrix-[buyer].xlsx
- tender-requirements-[buyer].xlsx
- tender-response-plan-[buyer].xlsx
- tender-draft-[question-id].docx (× N)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Carrying context forward — orchestration rules

These rules govern how information flows between steps. Apply them throughout.

| Information | Produced by | Used by |
|---|---|---|
| Buyer strategic priorities | Step 1 | Steps 4, 5 |
| Incumbent / transition risk | Step 1 | Step 4 (as hot button) |
| Bid/No-Bid risk flags | Step 2 | Step 8 |
| Competitor vulnerabilities | Step 3 | Step 5 |
| Tier 1 hot buttons | Step 4 | Step 5 |
| Confirmed win themes | Step 5 | Step 10 (mandatory) |
| Full question list + word limits | Step 6 | Steps 9, 10 |
| Mandatory compliance items | Step 7 | Step 10 (must address), Step 12, Step 13 (reconcile) |
| Unanswered CRITICAL questions | Step 8 | Step 10 (as assumptions) |
| Milestone dates | Step 9 | Workflow State |
| Draft files | Step 10 | Steps 10b, 11, 12, 13 |
| Tone-passed (de-AI'd) drafts | Step 10b | Steps 11, 12 (review these, not the originals) |
| Review priority actions | Step 11 | Step 12 |
| Recurring-weakness checklist (register) | Step 10 | Step 13 (confirm evidenced) |
| Register analogue scores | Step 12 | Step 13 (claim / score sanity) |
| Pre-submission sign-off | Step 13 | Workflow State (audit trail) |

**Never ask the user to re-supply information that a previous step already produced.**
If something is missing from context, check whether an earlier step produced it before
asking the user.

---

## Interruption and resumption

If the user needs to pause and resume later, produce a **Workflow Checkpoint** summary:

```
WORKFLOW CHECKPOINT — [date/time]
Completed: Steps [list]
Last output: [file or summary]
Next step: Step [N] — [name]
Inputs needed for next step: [list anything still required]
Key context to carry forward:
  - Win themes: [brief list]
  - Hot buttons: [Tier 1 list]
  - Questions remaining to draft: [N]
  - Placeholders outstanding: [N]
```

When the user returns, show the checkpoint and ask: *"Shall I pick up from Step [N]?"*

---

## Skipping steps

The user may want to skip steps or start mid-workflow. Handle as follows:

- **Skipping Steps 1–3 (intelligence):** Warn that win themes and hot buttons will be
  RFP-only (no buyer intelligence) and flag the quality implication. Proceed if the
  user accepts.
- **Skipping Step 4 (hot buttons):** Win themes in Step 5 will be weaker. Flag this
  and ask the user to at least describe the buyer's top priorities verbally.
- **Skipping Step 6 (requirements analysis):** Step 10 (drafting) needs a question
  list — either use what the user provides or extract from the RFP directly in Step 10.
- **Starting at Step 10 (drafting only):** Ask for win themes, word limits, and
  local TRL snapshot (`tender-response-library-latest.md`) and tender feedback snapshot
  (`tender-feedback-latest.md`) before beginning — these replace the need for a live
  SharePoint connector if the files were refreshed this week. These are the three things most
  likely to be missing.
- **Running only a single step:** If the user names a single skill (e.g. "just run
  the compliance matrix"), run that skill directly without the workflow wrapper.

---

## Edge cases

| Situation | Handling |
|---|---|
| User uploads multiple documents at once | Identify which is the RFP/ITT and which are supporting documents (pricing schedules, specs, T&Cs). Use the ITT as the primary source; reference others where relevant. |
| Very short timeline (< 4 weeks to submission) | Flag immediately after Step 2 gate. Compress the milestone schedule in Step 9. Consider recommending which optional steps (3, 8) to skip to protect drafting time. |
| Framework / DPS procurement | Note that some steps (especially compliance matrix and requirements analysis) need to distinguish between framework-level and call-off-level requirements. Flag lot-specific differences. |
| Re-bid / Corndel is the incumbent | Flag this at Step 4 (hot buttons). The buyer already knows what went wrong. Past pain hot buttons carry extra weight. Adjust Step 5 win themes to address continuity vs. improvement tension. |
| User wants to run phases out of order | Comply, but state clearly which inputs from skipped steps are missing and how that affects quality. Do not silently compensate by inventing information that a skipped step would have produced. |
| Multiple lots | Treat each lot as a separate sub-workflow from Step 6 onwards. Steps 1–5 (intelligence and strategy) typically apply across all lots. |
| User says "just write the tender" | Acknowledge the instinct, then explain that 15 minutes on Steps 1–5 materially improves draft quality. Offer a fast-track: run Steps 1, 4, 5, and 6 without pausing at optional steps, then go straight to drafting. **The Step 10 Recurring-Weakness Checklist and the Step 13 Pre-Submission Gate are never skipped** — they are the cheapest, highest-leverage defences against the "Satisfactory" losses in the register, and the fast-track is exactly when they matter most. |

---

## Reference — all sub-skills

| Step | Skill | Path |
|---|---|---|
| 1 | rfp-intelligence | `/mnt/skills/user/rfp-intelligence/SKILL.md` |
| 2 | bid-no-bid | `/mnt/skills/user/bid-no-bid/SKILL.md` |
| 2b | tender-kick-off-slides | `/mnt/skills/user/tender-kick-off-slides/SKILL.md` |
| 3 | competitor-analysis | `/mnt/skills/user/competitor-analysis/SKILL.md` |
| 4 | hot-buttons | `/mnt/skills/user/hot-buttons/SKILL.md` |
| 5 | win-themes | `/mnt/skills/user/win-themes/SKILL.md` |
| 6 | tender-requirements-analysis | `/mnt/skills/user/tender-requirements-analysis/SKILL.md` |
| 7 | compliance-matrix | `/mnt/skills/user/compliance-matrix/SKILL.md` |
| 8 | clarification-questions | `/mnt/skills/user/clarification-questions/SKILL.md` |
| 9 | tender-response-plan | `/mnt/skills/user/tender-response-plan/SKILL.md` |
| 10 | tender-first-draft | `/mnt/skills/user/tender-first-draft/SKILL.md` |
| 10b | tone-of-voice | `/mnt/skills/user/tone-of-voice/SKILL.md` |
| 11 | colour-team-review | `/mnt/skills/user/colour-team-review/SKILL.md` |
| 12 | rfp-scorer | `/mnt/skills/user/rfp-scorer/SKILL.md` |
| 13 | Pre-Submission Gate | orchestrator-run — no sub-skill (compliance reconcile + human sign-off) |