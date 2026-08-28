---
name: "post-bid-presentation"
description: "Build a Corndel-branded PowerPoint deck for an evaluation panel presentation following shortlisting. Use this skill whenever Corndel has been shortlisted and needs to present to an evaluation panel as part of the procurement process. Trigger on: \"we've been shortlisted\", \"we need to present to the panel\", \"build the presentation slides\", \"create the evaluation panel deck\", \"post-bid presentation\", \"oral presentation slides\", \"presentation for the panel\", \"ITT says we need to present\", or any time an RFP/ITT specifies a presentation stage and the user wants slides built from the submitted tender response. Repurposes content directly from the submitted tender response, respects all RFP instructions on format, timing, and scoring criteria for the presentation stage. Produces a downloadable .pptx file. Do not hallucinate."
---

# Post-Bid Panel Presentation

Builds a Corndel-branded PowerPoint deck for an evaluation panel presentation, grounded in the
submitted tender response and fully aligned to any RFP instructions about the presentation stage.

**Core principle: every claim on a slide must be traceable to the submitted tender response or a
confirmed proof point from the Tender Response Library. Slides that introduce facts not in the
submission create inconsistency risk — and where the response document forms a contract schedule,
a presentation claim that contradicts it is a live commercial problem. Use
`[PLACEHOLDER: description]` for any gap rather than inventing content.**

---

## Before you build anything: read two skills

1. **`corndel-pptx`** — the authoritative source for Corndel's visual identity. It carries the
   official 2026 branded template, the real colour palette, typography and slide layouts. **Build
   from that template.** Do not hand-roll a palette; earlier versions of this skill specified a
   navy/teal/Calibri scheme that does not match the current brand.
2. **`pptx`** — the toolchain, QA steps and design rules for .pptx generation in this environment.

Read both before generating a file.

---

## Step 0 — Gather inputs

| Input | Status if missing |
|---|---|
| **RFP / ITT document** | Ask the user to upload or paste — needed to extract presentation requirements |
| **Submitted tender response** | Ask for the final submission; without it slides cannot be grounded |
| **Win themes** | If not provided, infer from the submission and confirm with the user |
| **Presentation date and time** | Use `[Presentation Date TBC]` |
| **Client / buyer name** | Use `[Client Name]` |
| **Named presenters** | Use `[Presenter Name]` |
| **Clarification answers issued by the buyer** | Ask — answers issued after submission can change what the panel expects |

Read the RFP and the submission fully before Step 1. PDFs read with `pdftotext` (check `pdffonts`
first); .docx extract to text.

---

## Step 1 — Extract presentation requirements from the RFP

Search for any section governing the presentation stage — labelled *Presentation*, *Oral
Presentation*, *Evaluation Panel*, *Demonstration*, *Interview Stage*, or similar. Check the
instructions to bidders as well as the evaluation section; presentation rules are often buried in
a "the Authority reserves the right to..." clause rather than given their own heading.

| Requirement | Default if not stated |
|---|---|
| Time allocation | `[Time TBC — confirm with buyer]` |
| Format (slides / demo / Q&A only) | `Slides + Q&A` |
| Slide or page limit | No limit assumed — aim for 10–14 slides |
| Topics or questions to cover | Infer from evaluation criteria |
| Evaluation criteria for the presentation | Reuse the written submission criteria |
| Scoring weighting of the presentation | `[Weighting TBC]` |
| Format restrictions (font, branding) | None assumed |
| Q&A duration | `[Q&A duration TBC]` |
| Attendees and evaluator roles | `[Evaluation panel — confirm attendees]` |
| Whether the panel holds the submission | `[Confirm — affects how much to restate]` |

> **If the RFP specifies topics or questions, those MUST structure the deck.** Do not reorder or
> omit them — evaluators score against their own structure. Confirm the mapping before building.

**If the RFP is silent on the presentation stage but a presentation is happening**, say so and
recommend a clarification question. Presenting against unstated criteria is guesswork.

Produce a **Presentation Requirements Summary** in chat:

```
PRESENTATION REQUIREMENTS SUMMARY
-----------------------------------------------
Time allocation:        [X mins total / X mins Q&A]
Slide / page limit:     [X slides / none stated]
Topics to cover:        [list from RFP, or "inferred from evaluation criteria"]
Evaluation criteria:    [list]
Scoring weighting:      [X%]
Format restrictions:    [list or "none stated"]
Panel holds submission: [Yes / No / TBC]
Presenters confirmed:   [names or TBC]
-----------------------------------------------
```

Ask: **"Does this match your understanding? Confirm or correct before I build the deck."** Wait.

---

## Step 2 — Extract content

The submitted tender response is the primary source. Every fact, figure, case study and commitment
on a slide must come from the submission or the Tender Response Library — never from general
knowledge. Apply the same retrieval discipline as `tender-first-draft`.

### 2a. Retrieve supporting content from SharePoint

Use the **Microsoft 365 connector** (`sharepoint_search`, `sharepoint_folder_search`,
`read_resource`). Do not rely on local snapshot files — their paths change between sessions and
they go stale.

**Tender Response Library** — approved proof points and credentials:
`Marketing and Sales > Shared Documents > 05. Tenders > 05. Tender Response Library > Tender Response Library.docx`
Find with `sharepoint_search(query="Tender Response Library", fileType="docx")` and take the
result whose `webUrl` contains `05. Tenders/05. Tender Response Library/`. **Ignore decoys** — the
same title returns stale per-bid snapshots and personal OneDrive copies. Check the modified date.

**Successful tender responses** — confirmed wins:
`Marketing and Sales > Shared Documents > 05. Tenders > 11. Successful tender responses`
Find with `sharepoint_folder_search(name="Successful tender responses")`. Prefer the
`Markdown versions` subfolder.

Full detail in the `corndel-bid-content-sources` skill.

**Also look for past panel outcomes and evaluator feedback.** Search for a bid outcomes register or
tender feedback compilation. Use it to identify recurring evaluator concerns from previous
presentations — team credibility, delivery risk, mobilisation timeline are common — and address
them proactively rather than waiting to be asked.

### 2b. Build the Slide Content Inventory

```
SLIDE CONTENT INVENTORY
-----------------------------------------------
Slide [N] — [Proposed slide title]
  Source: [Submission section / library document / proof point]
  Key content: [What the slide will say, in one sentence]
  Evidence: [Named metric, case study or credential — or [PLACEHOLDER]]

[Repeat per slide]
-----------------------------------------------
Gaps (no source content found): [list]
Figures needing re-verification (vintage unclear): [list]
```

Ask: **"Does this look right, or should I adjust content or structure before building?"** Wait.

---

## Step 3 — Slide structure

### RFP-mandated structure (use whenever the RFP specifies topics)

1. One slide per mandated topic, in the order the RFP lists them
2. Title slide at the start, Q&A slide at the end
3. Extra slides only if the time allocation clearly permits

Where the buyer has published panel questions in advance, use the exact question as the slide
title.

### Default structure (only when the RFP is silent)

| # | Slide | Purpose |
|---|---|---|
| 1 | Title | Client, opportunity, date, presenters |
| 2 | Agenda | Confirm structure with the panel; show timing if known |
| 3 | Corndel in brief | 4–6 headline proof points, all retrieved and current |
| 4–N | One per evaluation criterion or topic | Content repurposed from the submission |
| N+1 | Our commitment | What Corndel commits to, in concrete measurable terms |
| N+2 | Why Corndel | Win themes as 3–5 discriminating statements |
| N+3 | Q&A | Open floor |

**Slide count:** ≤20 minutes → 8–10 slides maximum. 30+ minutes → up to 14. Never exceed a stated
RFP limit.

---

## Step 4 — Build the deck

### Branding

Build from the official Corndel 2026 template as documented in the **`corndel-pptx`** skill —
palette, typography, layouts and logo placement all come from there. Do not define your own
colours or fonts in this skill.

Style all placeholder text so it is unmistakably distinct from real content: muted, italic, and
listed in the delivery summary.

### Content slides

For each criterion or mandated topic:

- **Title**: the RFP's exact criterion label, copied verbatim from Step 1
- **Layout**: pick per topic from the template's layouts — two-column (message left, evidence
  right), point grid, single dominant statistic with context, or a numbered process flow for
  methodology topics
- **Every content slide must carry at least one of**: a named case study with client and outcome,
  a specific metric from the submission, or a named commitment mapping to the criterion
- **Source each item** with an inline `{src: submission section / library}` tag during the build,
  stripped before the final file

**On the "Corndel in brief" slide:** use only figures you have retrieved and can date. Achievement
rates, Ofsted outcomes, coach experience and scale figures all change. Never carry an example
figure from a template or a previous deck into a live presentation. Note that Ofsted stopped
awarding single-word grades such as "Good" in November 2025 — report cards now use Exceptional /
Strong / Expected standard / Needs attention / Urgent improvement. State Corndel's current outcome
in the current terminology.

### Speaker notes — mandatory on every slide

```
[TALKING POINTS]
• [What to say — not what is already visible on the slide]
• [Second point]
• [Anticipated panel question on this topic + suggested response]

[SUBMISSION REFERENCE]
[Section of the submitted response this slide draws on]

[TIME TARGET]
Approx [X] minutes
```

Notes must reference the submission section so presenters can field follow-ups. On the Q&A slide,
include 5–7 anticipated panel questions with model answers drawn from the submission — and
include the hard ones, not just the comfortable ones.

---

## Step 5 — QA

**Content QA.** Extract the text from the built file and check every slide for:
- Placeholder text still present → flag for the user
- Any figure, name or claim not in the submission or library → remove
- RFP-mandated topics not covered → add the missing slide
- Slide count against any stated limit
- Contradictions between a slide and the submitted response → the submission wins

**Visual QA.** Convert to PDF, render to images, and inspect for overflow, overlapping elements,
low contrast, misaligned columns and leftover placeholders. Follow the QA protocol in the `pptx`
skill. Use a subagent for the visual inspection on decks over about ten slides.

---

## Step 6 — Deliver

Save as `[ClientName]-Panel-Presentation-[YYYY-MM-DD].pptx` and present with `present_files`.

```
**Panel deck complete — [Client Name] | [Opportunity Name]**
Slides: [N] + speaker notes
Time target: [X mins presented / X mins Q&A]
RFP topics covered: [list — covered / partial / missing]
Placeholders: [N] — must be resolved before the presentation
  → [list each with description]
Figures needing re-verification: [N] → [list]
Win themes embedded: [list]
Submission sections used: [list]
Invented facts: NONE (list any if present)
```

Then ask: *"Would you like to adjust the structure, add slides, or revise the speaker notes?"*

---

## Edge cases

| Situation | Handling |
|---|---|
| RFP mandates specific questions | One slide per question in the order given. Do not reorder. |
| Time limit ≤15 minutes | 6–8 slides maximum. Merge minor topics; prioritise the highest-weighted criteria. |
| No submitted response available | Ask for it. If genuinely unavailable, build from the library only and mark every content claim `[PLACEHOLDER: confirm from submission]`. |
| Submission and RFP contradict each other | Surface the conflict; use the submission version — that is what was actually committed. |
| Buyer issued clarification answers after submission | Check them. If an answer changes a requirement the submission addressed differently, flag it before building. |
| Live demo rather than slides | Adapt: intro and Q&A slides only, plus a Demo Script in the speaker notes. |
| User wants new content not in the submission | Flag clearly: "This was not in the submitted response — introducing new commitments at presentation carries compliance risk, and where the response forms a contract schedule it may create inconsistency." Proceed only on explicit confirmation. |
| Multiple presenters | Assign a named presenter per slide in the notes; confirm the split before building. |
| Panel holds the submission | Signal continuity — reference submission headings so evaluators can follow along. Restate less. |
| Panel does not hold the submission | Restate more. Assume no prior knowledge of the detail. |
| Microsoft 365 connector unavailable | Say so. Build from the submission alone and mark every library-sourced proof point as a placeholder. Do not invent credentials. |
| Slide would name a learner or individual | Anonymise. Learner details are personal data and in health or care settings may be special category data. |
| Deck will be left with the panel | Flag it: anything left behind is a document the buyer retains. Check nothing on it contradicts the submission or reveals commercially sensitive detail not marked as such in the submission. |

---

## Reference

For Corndel branding and the official template: the `corndel-pptx` skill
For PPTX generation and QA: the `pptx` skill
For content source locations: the `corndel-bid-content-sources` skill
For PDF reading: the `pdf` skill
For win themes: the `win-themes` skill
For scoring the submission before presenting: the `rfp-scorer` skill
For reviewing the deck: the `colour-team-review` skill

