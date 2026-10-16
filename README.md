# Corndel Bid Skills

Version-controlled home for Corndel's AI bid management skills, packaged as a Claude Code / Cowork plugin marketplace.

This repo is **both**:
- **A tidy reference archive** — every skill lives here in one place, with history in git.
- **An installable plugin marketplace** — anyone with access can run one command and get the whole toolkit working in their own Claude Code / Cowork.

## Structure

```
corndel-bid-skills/
├── .claude-plugin/
│   └── marketplace.json          # catalog — lists the plugin(s) in this repo
├── plugins/
│   └── corndel-bid-management/
│       ├── .claude-plugin/
│       │   └── plugin.json       # plugin manifest (name, version, description)
│       └── skills/                # the 23 skills — one folder each
│           ├── automated-bid-process/
│           ├── bid-no-bid/
│           ├── rfp-scorer/
│           └── ... (see full index below)
├── personal/                      # not part of the plugin - version-controlled, not distributed
│   ├── about-harry/
│   └── bid-repo-pr/
├── CHANGELOG.md
└── README.md
```

Each skill folder contains a `SKILL.md` (the instructions Claude reads) plus, where needed, a `references/` folder of supporting detail, an `assets/` folder for templates/logos, or a `scripts/` folder for helper code. Nothing about that per-skill structure changes when you move a skill in here — the folders were copied as-is.

## Installing the marketplace

From any machine with Claude Code:

```bash
# one-time: register this repo as a marketplace
/plugin marketplace add <your-org-or-username>/corndel-bid-skills

# install the plugin
/plugin install corndel-bid-management@corndel-bid-skills
```

Once installed, skills are namespaced under the plugin, e.g. `/corndel-bid-management:rfp-scorer`. Claude will also trigger them automatically from natural language ("score my draft against this RFP") the same way it does today.

To pull in updates later:

```bash
/plugin marketplace update
```

## The 23 skills

See [`plugins/corndel-bid-management/skills/`](plugins/corndel-bid-management/skills/) for the full instructions. Quick index:

| Skill | What it does |
|---|---|
| `automated-bid-process` | Runs the full end-to-end bid workflow, orchestrating every other skill in sequence from first sight of an opportunity through to a scored, submission-ready response. |
| `rfp-intelligence` | Mines public buyer documents to build a pre-bid intelligence picture. |
| `bid-no-bid` | Structured Bid/No Bid analysis on an opportunity. |
| `incumbent-research` | Profiles the incumbent supplier before Corndel bids. |
| `competitor-analysis` | Identifies likely competitors and how to beat them. |
| `hot-buttons` | Surfaces what the customer really cares about, beneath the stated requirements. |
| `win-themes` | Turns hot buttons into 3–5 named win themes with proof points. |
| `tender-requirements-analysis` | Extracts every question, weighting, and word/page limit from an ITT/RFP into a reference table. |
| `compliance-matrix` | Maps every mandatory and desirable requirement into a compliance workbook. |
| `procurement-framework-analysis` | Pros/cons analysis of the procurement route (G-Cloud, DPS, framework, etc.). |
| `clarification-questions` | Generates the Q&A log of ambiguities to raise with the buyer. |
| `tender-response-plan` | Builds the project plan, RACI, and milestone workbook for the bid. |
| `tender-kick-off-slides` | Builds the kick-off meeting deck, pre-filled with bid intelligence. |
| `tender-first-draft` | Drafts a tender response section, grounded in the Tender Response Library. |
| `tone-of-voice` | Strips AI writing tells from a draft so it reads as human-written. |
| `colour-team-review` | Runs Blue/Pink/Red/Green/Gold/White team reviews on a draft. |
| `rfp-scorer` | Scores a draft against the RFP's own evaluation criteria, plus the Corndel Risk Radar. |
| `tender-proofread` | Final spelling/grammar/consistency pass before submission. |
| `bid-manager-counsel` | Six-expert peer review that stress-tests a *process* (not a proposal) before rollout. |
| `post-bid-presentation` | Builds the evaluation panel presentation deck after shortlisting. |
| `update-response-library` | Extracts high-scoring content from a win and appends it to the Tender Response Library. |
| `corndel-bid-content-sources` | Single source of truth for where Corndel's bid content lives on SharePoint - the Tender Response Library, Successful Tender Responses, and the wider tender archive. |
| `corndel-pptx` | General-purpose skill for building any deck in the Corndel 2026 brand template. |

The `personal/` folder sits outside the plugin. Anything in there is version-controlled but is **not** installed when someone adds the marketplace, so personal working-context skills stay out of colleagues' Claude sessions.

## Getting started

The fastest way in is the orchestrator. Attach the ITT and every accompanying document, then:

> "We've got a new tender from [Buyer] — run the full bid process"

Or go straight to one skill:

> "Run a bid/no-bid on this"
> "Pull the questions and weightings out of this ITT"
> "Draft a response to question 3"
> "Score this draft against the RFP"

## How the workflow fits together

Most of the skills above are steps in one sequence, run by `automated-bid-process`. It carries each step's output into the next, so nothing is asked for twice.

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

Two gates stop the workflow until a human decides: the **bid/no-bid decision** at Step 2, and **eligibility verification** at Step 7b, which must be closed before any drafting starts. Win themes at Step 5 also need confirming before they feed the drafts.

Full detail, including what each step hands to the next and the cost of skipping steps, is in [`automated-bid-process/README.md`](plugins/corndel-bid-management/skills/automated-bid-process/README.md).

Three skills sit outside the sequence: `bid-manager-counsel` reviews a *process* rather than a proposal, `corndel-bid-content-sources` says where grounding content lives, and `corndel-pptx` builds any deck in the Corndel brand template.

## Adding or changing a skill

1. Edit or add a folder under `plugins/corndel-bid-management/skills/`.
2. Bump the `version` in `plugins/corndel-bid-management/.claude-plugin/plugin.json` (semver: patch for wording tweaks, minor for new skills, major for breaking workflow changes).
3. Add a line to `CHANGELOG.md`.
4. Commit and push. Anyone with the marketplace installed picks up the change on `/plugin marketplace update`.

## Notes

- This repo currently contains no client data, credentials, or confidential bid content — only the reusable skill logic (prompts, criteria, templates). Keep it that way: bid-specific drafts, scores, and client detail belong in SharePoint (Tender Response Library / Bid Tracker), not here.
- Private for now. Plan is to move this into Corndel's central GitHub org once ready to share more widely — access control at that point should follow whatever your IT/data protection policy requires for internal tooling (see Corndel's GDPR & Data Security guidance on the intranet).
