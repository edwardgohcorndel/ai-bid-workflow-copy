---
name: post-bid-presentation
description: >
  Build a Corndel-branded PowerPoint deck for an evaluation panel presentation following
  shortlisting. Use this skill whenever Corndel has been shortlisted and needs to present
  to an evaluation panel as part of the procurement process. Trigger on: "we've been
  shortlisted", "we need to present to the panel", "build the presentation slides",
  "create the evaluation panel deck", "post-bid presentation", "oral presentation slides",
  "presentation for the panel", "ITT says we need to present", or any time an RFP/ITT
  specifies a presentation stage and the user wants slides built from the submitted
  tender response. Repurposes content directly from the submitted tender response,
  respects all RFP instructions on format, timing, and scoring criteria for the
  presentation stage. Produces a downloadable .pptx file. Do not hallucinate.
---

# Post-Bid Panel Presentation Skill

Builds a Corndel-branded PowerPoint deck for an evaluation panel presentation, grounded
in the submitted tender response and fully aligned to any RFP instructions about the
presentation stage.

**Core principle: every claim on a slide must be traceable to the submitted tender
response or a confirmed proof point from the Tender Response Library. Slides that
introduce new facts not in the submission create inconsistency risk — use
`[PLACEHOLDER: description]` for any gap rather than inventing content.**

---

## Before you write anything: read the PPTX skill

**Mandatory first step:** Read `/mnt/skills/public/pptx/SKILL.md` before generating any
file. It contains the exact toolchain, QA steps, and design rules required for .pptx
creation in this environment.

---

## Step 0 — Gather inputs

Check the conversation for:

| Input | Status if missing |
|---|---|
| **RFP / ITT document** | Ask the user to upload or paste — needed to extract presentation requirements |
| **Submitted tender response** | Ask for the final submission; without it slides cannot be grounded in real content |
| **Win themes** | If not provided, infer from the tender response and confirm with the user |
| **Presentation date / time** | Use `[Presentation Date TBC]` if unknown |
| **Client / buyer name** | Use `[Client Name]` if unknown |
| **Named presenters** | Use `[Presenter Name]` if not provided |

Files may arrive as:
- **PDF** → read with `pdftotext` (check `pdffonts` first — see `/mnt/skills/public/pdf-reading/SKILL.md`)
- **DOCX** → `extract-text /mnt/user-data/uploads/<file>.docx`
- **Pasted text** → use directly from context

Read both documents fully before proceeding to Step 1.

---

## Step 1 — Extract presentation requirements from the RFP

Carefully search the RFP / ITT for any section that governs the presentation stage. This
may be labelled: *Presentation*, *Oral Presentation*, *Evaluation Panel*, *Demonstration*,
*Interview Stage*, or similar.

Extract and record the following. If an item is not stated in the RFP, use the default
shown.

| Requirement | Extracted value | Default if not stated |
|---|---|---|
| **Time allocation** | | `[Time TBC — confirm with buyer]` |
| **Format** | Slides / demo / Q&A only | `Slides + Q&A` |
| **Slide / page limit** | | No limit assumed — aim for 10–14 slides |
| **Topics / questions to cover** | | Infer from evaluation criteria |
| **Evaluation criteria for presentation** | | Reuse written submission criteria |
| **Scoring weighting of presentation** | | `[Weighting TBC]` |
| **Any format restrictions** | Font size, branding rules, etc. | None assumed |
| **Q&A duration** | | `[Q&A duration TBC]` |
| **Attendees / evaluator roles** | | `[Evaluation panel — confirm attendees]` |

> **If the RFP specifies topics or questions for the presentation, those topics MUST
> structure the deck. Do not reorder or omit them — evaluators score against their own
> structure. Confirm this mapping to the user before building the deck.**

Produce a brief **Presentation Requirements Summary** in chat before building any slides:

```
PRESENTATION REQUIREMENTS SUMMARY
-----------------------------------------------
Time allocation:        [X mins total / X mins Q&A]
Slide / page limit:     [X slides / none stated]
Topics to cover:        [list from RFP, or "inferred from evaluation criteria"]
Evaluation criteria:    [list]
Scoring weighting:      [X%]
Format restrictions:    [list or "none stated"]
Presenters confirmed:   [names or "TBC"]
-----------------------------------------------
```

Ask: **"Does this match your understanding of the presentation requirements? Confirm or
correct before I build the deck."**

Wait for confirmation before proceeding.

---

## Step 2 — Extract content from the tender response

Using the submitted tender response as the primary source, extract verbatim content
chunks to populate each slide. Follow the same retrieval discipline as tender-first-draft:
every fact, figure, case study, and commitment used on a slide must come from the
submission or the Tender Response Library — not from general knowledge.

### 2a. Read the local TRL and feedback snapshots

**Tender Response Library snapshot:**
`C:\Users\HarryHopla\AppData\Roaming\Claude\local-agent-mode-sessions\0333aa08-c819-4bf7-8a5d-32afd181c4e5\71d05db8-61cf-4403-99b0-e3aa11abd102\local_8c8808d0-1a35-4b97-a8aa-6d9baf2e52f3\outputs\tender-response-library-latest.md`

**Tender feedback snapshot (past panel outcomes, evaluator comments):**
`C:\Users\HarryHopla\AppData\Roaming\Claude\local-agent-mode-sessions\0333aa08-c819-4bf7-8a5d-32afd181c4e5\71d05db8-61cf-4403-99b0-e3aa11abd102\local_8c8808d0-1a35-4b97-a8aa-6d9baf2e52f3\outputs\tender-feedback-latest.md`

These are refreshed every Friday. If local files are absent, fall back to the SharePoint
connector to retrieve `corndel-tender-response-library in markdown.md` and
`bid_outcomes_register`.

Use the feedback file to check whether past panel presentations surfaced any recurring
evaluator concerns (e.g. team credibility, delivery risk, implementation timeline). Flag
those risks so they can be addressed proactively in the deck.

### 2b. Build the Slide Content Inventory

Before building slides, produce a brief in-chat Content Inventory:

```
SLIDE CONTENT INVENTORY
-----------------------------------------------
Slide [N] — [Proposed slide title]
  Source: [Submission section / TRL document / proof point]
  Key content: [What the slide will say, in one sentence]
  Evidence: [Named metric, case study, or credential — or [PLACEHOLDER]]

[Repeat for each proposed slide]
-----------------------------------------------
Gaps (no source content found): [list topics where placeholders will be needed]
```

Ask: **"Here's the content I've found for each slide. Does this look right, or should
I adjust the content or structure before building?"**

Wait for confirmation before proceeding.

---

## Step 3 — Determine the slide structure

### Default structure (use when RFP does not mandate topics)

If the RFP does not specify presentation topics, use the following default structure,
adapting the number of content slides to the allocated time and slide limit:

| # | Slide | Purpose |
|---|---|---|
| 1 | **Title** | Client, opportunity name, date, presenter name(s) |
| 2 | **Agenda** | Confirm the structure with the panel; show timing if known |
| 3 | **Who We Are** | Corndel positioning: Ofsted, QAR, scale, credentials — in 3–4 bullet proof points |
| 4–N | **[Evaluation Criterion / Topic]** | One slide per scored criterion or RFP-specified topic — content repurposed from the submission |
| N+1 | **Our Commitment** | Summary: what Corndel is committing to, in concrete measurable terms |
| N+2 | **Why Corndel** | Win themes distilled to 3–5 discriminating statements |
| N+3 | **Q&A** | Panel open floor |

> **Rule:** if time is ≤ 20 minutes, target 8–10 slides maximum. If 30+ minutes, up to
> 14 slides is reasonable. Never exceed the RFP slide limit if one is stated.

### RFP-mandated structure (use when RFP specifies topics or questions)

If the RFP specifies topics or questions for the presentation:
1. Create one slide per mandated topic — in the order the RFP lists them
2. Add a Title slide at the start and a Q&A slide at the end
3. Only add extra slides if the time allocation clearly permits them

---

## Step 4 — Build the deck

### Corndel brand palette

| Role | Hex | Use |
|---|---|---|
| Primary (navy) | `1A2E5E` | Title/section slide backgrounds, key headers |
| Accent (teal) | `00A6A0` | Stat callouts, key metrics, dividers, highlighted text |
| Light background | `F4F6F9` | Content slide backgrounds |
| White | `FFFFFF` | Text on dark backgrounds |
| Dark text | `1A1A1A` | Body text on light backgrounds |
| Muted | `6B7280` | Placeholder text, captions |

Style all placeholder text in muted grey (`6B7280`) and italic so placeholders are
visually distinct from real content.

Font: **Calibri** (titles 36–40pt bold, section headers 22–24pt bold, body 14–16pt).

All placeholders must be styled bold italic in muted grey. Mark unconfirmed evidence as
`[PLACEHOLDER: description]` with the same styling.

### Per-slide build instructions

---

#### Slide 1 — Title
- **Background**: navy (`1A2E5E`) full bleed
- **Content**:
  - Large white title: `[Client Name] – [Programme / Opportunity Name]`
  - Subtitle in teal: `Evaluation Panel Presentation`
  - Presenter name(s) and role(s) in white, 16pt
  - Date in white, 14pt
  - Bottom right: Corndel wordmark in white, 14pt

---

#### Slide 2 — Agenda
- **Background**: light (`F4F6F9`)
- **Title**: `Today's Agenda` (navy, 36pt)
- **Content**: numbered list of slide topics with indicative timings where known
  - Include total time and Q&A duration if stated in RFP
- Left accent column in teal (10px width)

---

#### Slide 3 — Who We Are / Corndel in Brief
- **Background**: white
- **Title**: `Corndel in Brief` (navy)
- **Content**: 4–6 headline proof points from the TRL, each as an icon + bold stat + brief label
  - Examples: Ofsted "Good" / QAR 78.3% 2024–25 / 18+ years average coach experience / Named Ofsted re-rating Feb 2026
  - Use large teal numerals (48pt) for metrics; small caption labels below each stat
  - **Do not invent statistics** — only use confirmed TRL or submission figures

---

#### Content slides (one per evaluation criterion or RFP topic)

For each scored criterion or mandated topic:

- **Background**: alternate white and light (`F4F6F9`) for visual rhythm
- **Title**: use the RFP's exact criterion label (copy verbatim from Step 1 extraction)
- **Layout options** (pick the most appropriate per topic):
  - **Two-column** — key message/approach left, evidence/case study right
  - **Icon grid** — 3–4 key points each with a teal icon circle, bold header, 2-line description
  - **Large stat callout** — one dominant metric (60–72pt teal) with supporting context below
  - **Process flow** — numbered steps for methodology/delivery topics
- **Every content slide must include at least one of:**
  - A named case study (client, outcome, metric)
  - A specific metric or data point from the submission
  - A named commitment that maps to the evaluation criterion
- **Source each item** with a soft inline tag `{src: submission section / TRL}` — strip from final .pptx but retain during build for QA

---

#### Penultimate slide — Why Corndel / Our Commitment
- **Background**: navy (`1A2E5E`)
- **Title**: `Why Corndel` in white (or `Our Commitment` — whichever fits better)
- **Content**: 3–5 win themes as bold teal bullet statements, each followed by a one-line
  supporting proof point in white, 14pt
  - Win themes must be drawn from the submitted tender response — not newly invented
  - If win themes were agreed during bid strategy, use those; if not, infer from the
    submission's strongest sections and confirm with the user

---

#### Final slide — Q&A
- **Background**: navy (`1A2E5E`)
- **Title**: `Questions` in white, large, centred
- **Subtitle**: `We welcome any questions from the panel` in teal, centred
- **Bottom left**: presenter name(s) and contact in white, 12pt

---

### Speaker notes (mandatory for every slide)

Every slide must have speaker notes. Format:

```
[TALKING POINTS]
• [Key point 1 — what to say, not what's on the slide]
• [Key point 2]
• [Anticipated panel question on this topic + suggested response]

[TIME TARGET]
Approx [X] minutes
```

- Talking points should expand on the slide — not just repeat what's visible
- Notes must reference the submission section so presenters can field follow-up questions
- For Q&A slide: include a list of 5–7 anticipated panel questions with model answers
  drawn from the submission

---

## Step 5 — QA

### Content QA

```bash
extract-text output.pptx
```

Check every slide for:
- Placeholder text still present → flag for user to complete
- Any figure, name, or claim that does not appear in the submission or TRL → remove
- RFP-mandated topics not covered → add missing slide
- Slide count vs RFP limit → adjust if needed

### Visual QA

Convert to images and inspect per the PPTX skill QA protocol:

```bash
python scripts/office/soffice.py --headless --convert-to pdf output.pptx
rm -f slide-*.jpg
pdftoppm -jpeg -r 150 output.pdf slide
ls -1 "$PWD"/slide-*.jpg
```

Use a subagent to inspect for: overflow, overlapping elements, low contrast, misaligned
columns, and leftover placeholder content.

---

## Step 6 — Deliver

Save as `[ClientName]-Panel-Presentation-[YYYY-MM-DD].pptx` and present with `present_files`.

After sharing the file, provide a brief in-chat summary:

```
**Panel deck complete — [Client Name] | [Opportunity Name]**
Slides: [N] slides + speaker notes
Time target: [X minutes presented / X minutes Q&A]
RFP topics covered: [list — ✅ covered / ⚠️ partially / ❌ missing]
Placeholders: [N] — must be resolved before presentation
  → [list each placeholder with description]
Win themes embedded: [list]
Submission sections used: [list]
Invented facts: NONE (list any if present)
```

Then ask: *"Would you like to adjust the structure, add slides, or revise the speaker notes?"*

---

## Edge cases

| Situation | Handling |
|---|---|
| RFP mandates specific questions for the panel presentation | Build one slide per question in the order given; do not reorder |
| Time limit is very short (≤ 15 mins) | Max 6–8 slides; merge smaller topics; prioritise highest-weighted criteria |
| No submitted tender response available | Ask for it — without it the deck cannot be grounded. If user confirms none available, build from TRL only and mark every content claim `[PLACEHOLDER: confirm from submission]` |
| Submission and RFP contradict each other | Surface the conflict to the user; use the submission version (what was actually committed) |
| Presentation is a live demo, not slides | Adapt structure: produce a slide intro and Q&A deck; add a Demo Script section in speaker notes |
| User wants to add new content not in the submission | Flag clearly: "This content was not in the submitted response — introducing new commitments in the presentation carries compliance risk. Do you want to include it?" Proceed only on explicit confirmation |
| Multiple presenters | Assign named presenter to each slide in the speaker notes; confirm split with user before building |
| Evaluators will have the submission in front of them | Signal continuity: reference specific sections of the submission by heading so evaluators can follow along |
| Panel questions are published in advance by the buyer | Treat each question as a mandated slide topic; use the exact question as the slide title |

---

## Reference

For PDF reading: `/mnt/skills/public/pdf-reading/SKILL.md`
For DOCX reading: `/mnt/skills/public/file-reading/SKILL.md`
For PPTX generation: `/mnt/skills/public/pptx/SKILL.md`
For win themes: `/mnt/skills/user/win-themes/SKILL.md`
For scoring the submission before presenting: `/mnt/skills/user/rfp-scorer/SKILL.md`
For colour team review of the deck: `/mnt/skills/user/colour-team-review/SKILL.md`
