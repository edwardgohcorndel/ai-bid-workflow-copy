---
name: tender-kick-off-slides
description: >
  Produce a Corndel-branded PowerPoint kick-off meeting deck pre-filled with bid intelligence extracted from a tender, RfI, or ITT document. Use this skill whenever a user wants to prepare for a tender kick-off meeting, create a kick-off deck or presentation, or set up slides for a bid kick-off session. Trigger on: "kick-off slides", "kick-off deck", "kick off meeting slides", "create kick-off presentation", "tender kick-off", "bid kick-off deck", "make the kick-off pptx", "prepare kick-off meeting", or any time a tender/RfI/ITT document is present and the user wants a meeting deck to brief the team. Also trigger proactively if a bid is being kicked off and no meeting deck exists yet — the kick-off slides are one of the first outputs any bid team needs.
---

# Tender Kick-Off Slides

Generate a Corndel-branded PowerPoint deck for the bid kick-off meeting.

**Two modes:**
- **With a tender document** — extract real values from the document and fill the slides; use placeholders for anything not found.
- **Without a tender document** — produce a blank template with clearly labelled placeholders on every slide, ready for the team to fill in.

Do not ask the user to provide a document before proceeding. If none is supplied, go straight to generating the template.

## Step 1 — Gather what you have

| Input | How to handle |
|---|---|
| Tender/RfI/ITT document provided | Extract all fields below; use `[placeholder text]` for anything not found |
| No document provided | Use placeholder text for every field |
| Bid Lead name provided | Use it | 
| No Bid Lead named | Use `[Bid Lead Name]` |

Fields to extract (if a document is present):

| Field | Placeholder if missing |
|---|---|
| Client / buyer name | `[Client Name]` |
| Programme / opportunity name | `[Programme Name]` |
| Contract value | `[Contract Value]` |
| Clarification question deadline | `[CQ Deadline]` |
| Tender submission deadline | `[Submission Deadline]` |
| Award / notification date | `[Award Date]` |
| Contract start date | `[Contract Start Date]` |
| Evaluation criteria (% split) | `[e.g. 60% Quality / 40% Price]` |
| Background / context | `[Background to opportunity — why is the buyer tendering?]` |
| Key scope items | `[List key scope items from the tender]` |
| MUST HAVE / mandatory requirements | `[List mandatory/MoSCoW requirements]` |
| Documents to submit | `[List documents required for submission]` |

Never invent values. If a field is not in the document, use the placeholder text exactly as shown above.

## Step 2 — Build the deck using pptxgenjs

Read the pptx skill's pptxgenjs guide at:
`C:\Users\HarryHopla\AppData\Roaming\Claude\local-agent-mode-sessions\skills-plugin\71d05db8-61cf-4403-99b0-e3aa11abd102\0333aa08-c819-4bf7-8a5d-32afd181c4e5\skills\pptx\pptxgenjs.md`

Then generate a 7-slide deck using the structure below.

### Corndel brand palette

| Role | Hex | Use |
|---|---|---|
| Primary (navy) | `1A2E5E` | Title/section slide backgrounds, key headers |
| Accent (teal) | `00A6A0` | Bullet markers, highlighted text, dividers |
| Light background | `F4F6F9` | Content slide backgrounds |
| White | `FFFFFF` | Text on dark backgrounds |
| Dark text | `1A1A1A` | Body text on light backgrounds |
| Muted | `6B7280` | Placeholder text, captions |

Style all placeholder text in muted grey (`6B7280`) and italic so it's visually distinct from real content — this makes it easy for the team to spot what still needs filling in.

Font: **Calibri** (header 36–40pt bold, section titles 22–24pt bold, body 14–16pt).

### Slide structure

---

#### Slide 1 — Title
- **Background**: navy (`1A2E5E`) full bleed
- **Content**:
  - Large white title: `[Client Name] – [Programme Name]`
  - Subtitle in teal: `Tender Kick-Off Meeting`
  - Date: today's date
  - Bottom-right: `Corndel` in white, 14pt

---

#### Slide 2 — Agenda
- **Background**: light (`F4F6F9`)
- **Title**: `Agenda` (navy, 36pt)
- **Content**: Numbered list:
  1. Overview of the RfP — background, key info, deadlines, evaluation criteria
  2. Scope and non-standard requirements
  3. Tender roles and responsibilities
  4. Q & A
  5. Next steps
- Left accent bar in teal

---

#### Slide 3 — Overview of the RfP, Deadlines & Evaluation Criteria
- **Background**: white
- **Title**: `Overview of the RfP` (navy)
- **Two columns**:
  - Left: **Background to opportunity** — contract value and context
  - Right: **Key dates** table (CQ deadline / Submission deadline / Award date / Contract start) and **Evaluation criteria** callout

---

#### Slide 4 — Scope and Non-Standard Requirements
- **Background**: light (`F4F6F9`)
- **Title**: `Scope and Non-Standard Requirements` (navy)
- **Content**:
  - Key scope items (bullet list)
  - `MUST HAVE` section clearly separated (teal rule or two-column layout)

---

#### Slide 5 — Tender Roles and Responsibilities
- **Background**: white
- **Title**: `Tender Roles and Responsibilities` (navy)
- **Content**: Table — `Section / Document` | `Owner` | `Notes`
  - One row per document to submit (from the tender, or placeholder rows if none known)
  - Include a row: *Raising clarification questions* | `[Bid Lead Name]` | *Deadline: [CQ Deadline]*
  - Default owner: Bid Lead name (if provided), else `[Owner]`

---

#### Slide 6 — Q & A
- **Background**: navy (`1A2E5E`)
- **Title**: `Q & A` (white, large, centred)
- **Subtitle**: `Open floor — please raise any questions or concerns` (teal, centred)

---

#### Slide 7 — Next Steps
- **Background**: light (`F4F6F9`)
- **Title**: `Next Steps` (navy)
- **Content**: Numbered action list — always include these rows (fill with real values where known):
  1. `[Bid Lead Name]` to add all key dates and review meetings to team calendars
  2. Raise clarification questions by `[CQ Deadline]` — `[Bid Lead Name]` to coordinate
  3. Section owners to review their assigned tender sections
  4. Next review meeting: `[Date TBC]`

---

## Step 3 — QA

Run `extract-text` on the output and check no generation-script placeholder text leaked through. Convert to images and spot-check for overflow or contrast issues.

## Step 4 — Deliver

Save as `[ClientName]-Tender-Kickoff-[YYYY-MM-DD].pptx` (use `Corndel-Tender-Kickoff-[date].pptx` if client name is unknown) and present to the user.

---

## Notes on the base template

A previous Corndel kick-off deck is available in SharePoint at:
`file:///b!M4zP1zpyckGbMVPWiRhICDUk-Fo0ZpxClhwlo9819ac-RML9Bp35SZ1V4M9TmBZ_/01JEY7MKY3VLSC566FBZCZPFHA5UGXPSHE`

If the user wants to edit that file instead of generating from scratch, read the pptx skill's `editing.md` guide and follow the editing workflow.
