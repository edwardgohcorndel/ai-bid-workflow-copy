# Changelog

All notable changes to the Corndel bid skills are logged here. Format loosely follows [Keep a Changelog](https://keepachangelog.com/); versions correspond to `plugin.json`.

## [Unreleased]
### Added
- `personal/bid-repo-pr` — commits changes to this repo on a branch and opens a pull
  request. Treats sandbox git as read-only, runs a credentials and client-content safety
  scan before anything is committed, and hands the git commands over as one PowerShell block.

### Changed
- `personal/about-harry` — added working rules for running bids as a solo function:
  a `_STATE.md` per live bid (read first, update last), decisions logged when made,
  deadline reminders as scheduled tasks, one next action rather than a plan, parking
  side-issues, timeboxed bid/no-bid triage, and matching work to stated capacity.
  Strengthened the critic stance and added a "show your work" section (quote before
  analysing, cite every claim, permission to say "I don't know"). Folded the old
  never-invent-facts rule into that section.

## [1.1.0] - 2026-08-12
### Added
- `corndel-bid-content-sources` — single source of truth for where Corndel's bid
  content lives on SharePoint (Tender Response Library, Successful Tender Responses,
  wider tender archive). Several skills now defer to it rather than restating locations.
- `personal/about-harry` — working context and writing preferences. Kept outside the
  plugin so it is version-controlled without shipping to anyone installing the plugin.
- `automated-bid-process/README.md` — a readable map of the workflow: the full step
  list, the two gates, what each step hands to the next, and the cost of skipping steps.
- Root `README.md` — added a getting-started section and a workflow overview showing how
  the individual skills fit into one sequence.

### Changed
- `automated-bid-process` — added deadline triage as step zero, a second hard gate for
  eligibility verification, conditional incumbent-research and procurement-route steps,
  post-award steps for update-response-library and post-bid-presentation, UK GDPR
  checkpoints, and sub-skill names against each step.
- `clarification-questions` — reworked into a two-artefact model: a buyer-facing
  submission set and an internal register recording deliberate omissions and strategy
  notes. Added a disclosure test applied to every question before it is sent, and
  submission mechanics established before the content scan.
- `tender-first-draft` — retrieval now points at the canonical SharePoint locations,
  with the style fingerprint drawn from confirmed wins only.
- `win-themes`, `update-response-library` — proof-point retrieval and library writes
  now use the canonical SharePoint locations.
- `update-response-library` — added a step to file the full winning response alongside
  the extracted library entries.
- `post-bid-presentation` — RFP-mandated slide structure now takes precedence over the
  default; content retrieval moved to SharePoint.
- `tone-of-voice` — tightened wording; no change to what it does.

### Fixed
- `tender-first-draft` — replaced a named buyer in a template example with a
  `[Buyer]` placeholder.

## [1.0.0] - 2026-07-23
### Added
- Initial import of all 21 bid skills into version control and plugin marketplace format:
  automated-bid-process, bid-manager-counsel, bid-no-bid, clarification-questions,
  colour-team-review, competitor-analysis, compliance-matrix, corndel-pptx,
  hot-buttons, incumbent-research, post-bid-presentation, procurement-framework-analysis,
  rfp-intelligence, rfp-scorer, tender-first-draft, tender-kick-off-slides,
  tender-proofread, tender-requirements-analysis, tender-response-plan, tone-of-voice,
  update-response-library, win-themes.
