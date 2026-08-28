# automated-bid-process

The orchestrator skill. It runs every other Corndel bid skill in sequence, from first
sight of an opportunity through to a proofread, submission-ready response, carrying each
step's output into the next.

This README is the map. `SKILL.md` is the instruction set Claude actually reads — if the
two disagree, `SKILL.md` wins and this file needs updating.

## How to start it

> "We've got a new tender from [Buyer] — run the full bid process"

Attach the ITT and every accompanying document: specification, terms schedule, pricing
annexe. Most showstoppers hide outside the response form.

Uploading a tender with no instruction also triggers an offer to run the workflow.

## The shape

Nineteen steps across four phases, plus a triage step that runs before anything else and
two post-award steps. Two hard gates stop the workflow until a human decides.

```
STEP 0   Deadline triage                                        ALWAYS FIRST

PHASE 1 — INTELLIGENCE
  1      Buyer Intelligence         rfp-intelligence
  1b     Incumbent Research         incumbent-research                conditional
  1c     Procurement Route          procurement-framework-analysis    conditional
  2      Bid / No-Bid               bid-no-bid                        GATE 1
  2b     Kick-Off Slides            tender-kick-off-slides            optional
  3      Competitor Analysis        competitor-analysis               optional

PHASE 2 — STRATEGY
  4      Hot Buttons                hot-buttons
  5      Win Themes                 win-themes                        user confirms
  6      Requirements Analysis      tender-requirements-analysis
  7      Compliance Matrix          compliance-matrix
  7b     Eligibility verification                                     GATE 2

PHASE 3 — DRAFTING
  8      Clarification Questions    clarification-questions           moves earlier if urgent
  9      Response Plan              tender-response-plan
  10     First Drafts               tender-first-draft                repeats per question
  10b    Tone of Voice              tone-of-voice                     per draft
  11     Colour Team Review         colour-team-review

PHASE 4 — QUALITY CHECK
  12     RFP Scorer                 rfp-scorer
  13     Proofread                  tender-proofread                  last before submission

POST-AWARD
  14     Update Response Library    update-response-library           on a win
  14b    Panel Presentation         post-bid-presentation             if shortlisted
```

## Where it stops

Three points require a human decision. Everything else runs through.

| Point | What happens |
|---|---|
| **Gate 1 — Step 2** | The bid/no-bid scorecard is presented and the workflow halts. A NO BID ends it. A CONDITIONAL BID carries its conditions forward to Gate 2. |
| **Gate 2 — Step 7b** | Every pass/fail criterion must be verified with evidence and a named verifier before drafting starts. An unverified gate can waste the entire bid, so this is the riskiest step to skip. |
| **Step 5** | Win themes are proposed, then confirmed or adjusted by the user before they feed the drafts. |

Step 10 also confirms each question with the user in turn — content inventory, then
structure plan, then draft. One question at a time, never in parallel.

## Step 0 exists because deadlines are irreversible

The clarification question window is the only early deadline that cannot be recovered. A
bid decision can be revisited; a closed CQ window cannot. Step 0 extracts both deadlines
before any analysis and reorders the workflow if the CQ window is closing.

| Situation | What the workflow does |
|---|---|
| CQ deadline today or within 48 hours | Says so in the first line of the response, and moves Step 8 ahead of Gate 1 |
| CQ deadline passed | Clarification questions become an internal assumptions register |
| Submission under 4 weeks | Flags it, compresses Step 9, recommends which optional steps to drop |
| Submission under 2 weeks | Recommends a fast-track — Steps 0, 2, 6, 7, 7b, then drafting — and states the quality cost plainly |

## What each step hands to the next

The orchestrator carries these forward automatically. It should never ask for something
an earlier step already produced.

| Information | Produced by | Used by |
|---|---|---|
| Deadlines | 0 | All steps, Workflow State |
| Buyer strategic priorities | 1 | 4, 5 |
| Regulatory or policy change | 1 | 7b, 8 |
| Incumbent and transition risk | 1b | 4 |
| Framework-level gates | 1c | 7, 7b |
| Bid/No-Bid conditions and risk flags | 2 | 7b, 8 |
| Competitor vulnerabilities; visible Corndel weaknesses | 3 | 5, 10 |
| Tier 1 hot buttons | 4 | 5 |
| Confirmed win themes | 5 | 10 — mandatory |
| Question list, weightings, word limits | 6 | 9, 10 |
| Mandatory compliance items | 7 | 7b, 10, 12 |
| Verified eligibility position | 7b | 10 |
| Unanswered critical questions | 8 | 10, as assumptions |
| Milestone dates | 9 | Workflow State |
| Draft files | 10 | 10b, 11, 12, 13 |
| Review priority actions | 11 | 12 |
| Final response | 12, 13 | 14 |

## What it produces

| Step | Output |
|---|---|
| 1, 1b, 1c | Intelligence Brief, Incumbent Profile, procurement route assessment — in chat |
| 2 | Scored 8-criterion table out of 40 with a recommendation |
| 2b | Corndel-branded kick-off deck (.pptx) |
| 6 | Requirements register (.xlsx) plus in-chat table |
| 7 | Compliance matrix (.xlsx) plus mandatory checklist |
| 7b | Eligibility gate table with evidence and verifier per gate |
| 8 | Buyer-ready clarification set, plus a separate internal register |
| 9 | Response plan (.xlsx) — project plan, docs to submit, RACI |
| 10 | One .docx per question, each with a post-draft summary |
| 12 | Scored table on the RFP's own scale, gap list, Corndel Risk Radar |
| 13 | Proofread pass and submission checklist |

## Pausing and resuming

The workflow maintains a live Workflow State block, printed at the start of each step. To
stop mid-bid, ask for a Workflow Checkpoint — it records completed steps, the next step,
outstanding inputs, deadlines, verified gates, win themes, remaining questions,
outstanding placeholders and open blockers. On return, the checkpoint is shown and the
workflow resumes from the named step.

## Skipping steps, and what it costs

| Skipped | Consequence |
|---|---|
| 1–3 | Hot buttons and win themes are RFP-only, with no buyer intelligence behind them |
| 4 | Win themes are weaker; the user is asked to describe the buyer's priorities verbally instead |
| 6 | Drafting still needs a question list — supplied by the user or extracted in Step 10 |
| 7b | Drafting may be wasted entirely if a pass/fail gate turns out to fail. The riskiest skip |
| Straight to 10 | Win themes, word limits and SharePoint retrieval must all be confirmed first |

Naming a single skill runs that skill directly, without the workflow wrapper.

## UK GDPR checkpoints

Bid work routinely touches personal data. The skill raises these at the point they arise:
named referee contacts at Steps 7 and 7b; staff CVs, certificates and DBS evidence at
Step 7; learner case studies requiring anonymisation at Step 10, including special
category data in health, care and education settings; controller and processor roles
where apprentices or staff handle the buyer's data; and referee or learner detail that
must never enter reusable boilerplate at Step 14.

Corndel's policy: <https://corndel.sharepoint.com/sites/Intranet/SitePages/GDPR-&-Data-Security.aspx>

## Related

`corndel-bid-content-sources` for where grounding content lives on SharePoint.
`bid-manager-counsel` to stress-test this workflow itself.
`pdf`, `docx`, `xlsx`, `pptx` for file handling; `corndel-pptx` for branded decks.
