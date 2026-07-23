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
│       └── skills/                # the 21 skills — one folder each
│           ├── automated-bid-process/
│           ├── bid-no-bid/
│           ├── rfp-scorer/
│           └── ... (see full index below)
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

## The 21 skills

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
| `corndel-pptx` | General-purpose skill for building any deck in the Corndel 2026 brand template. |

## Adding or changing a skill

1. Edit or add a folder under `plugins/corndel-bid-management/skills/`.
2. Bump the `version` in `plugins/corndel-bid-management/.claude-plugin/plugin.json` (semver: patch for wording tweaks, minor for new skills, major for breaking workflow changes).
3. Add a line to `CHANGELOG.md`.
4. Commit and push. Anyone with the marketplace installed picks up the change on `/plugin marketplace update`.

## Notes

- This repo currently contains no client data, credentials, or confidential bid content — only the reusable skill logic (prompts, criteria, templates). Keep it that way: bid-specific drafts, scores, and client detail belong in SharePoint (Tender Response Library / Bid Tracker), not here.
- Private for now. Plan is to move this into Corndel's central GitHub org once ready to share more widely — access control at that point should follow whatever your IT/data protection policy requires for internal tooling (see Corndel's GDPR & Data Security guidance on the intranet).
