---
name: tender-requirements-analysis
description: "Extract and structure all tender questions, weightings, word/page limits, and evaluation criteria from an ITT, RFP, or procurement document into a clean reference table. Use this skill whenever a user wants to understand what they need to respond to in a tender — even if they don't use those exact words. Trigger on phrases like: \"what questions do I need to answer?\", \"pull out the questions from this ITT\", \"what are the word limits?\", \"what's the weighting?\", \"map out this tender\", \"break down this RFP\", \"what do I need to respond to?\", \"show me the evaluation criteria\", \"extract the requirements\", or any time an ITT/RFP/tender document is uploaded or pasted and the user needs a structured overview of what to address. Works with PDF, Word (.docx), Excel, and pasted text. Always produces a structured table in-chat AND a downloadable .xlsx workbook. Use this proactively at the start of any bid — if a tender document arrives and no requirements breakdown exists yet, suggest running this skill. Do not hallucinate"
---

# Tender Requirements Analysis

Extracts every question, section, weighting, word/page limit, and evaluation signal from
an ITT/RFP into a single structured reference. Output:

1. **In-chat table** — quick overview of all questions with key metadata
2. **Downloadable .xlsx workbook** — full structured register, ready for bid planning

> **Golden rule: extract only what the document states. Do not invent weightings,
> assume word limits, or add questions that "should" be there. Every field in the
> register must reflect what the ITT actually says. Gaps are flagged as `[Not stated]`
> — never filled with estimates. A register with honest gaps is a better planning
> tool than one with plausible-sounding guesses.**

---

## Step 1 — Identify and read the source document

Check the conversation for an uploaded or pasted ITT, RFP, or tender document.

**If no document is present:** Ask the user to upload it or paste the relevant sections before proceeding.

Read the file based on format:

```bash
# PDF (check for fonts first; if none, it may be scanned — use OCR)
pdffonts /mnt/user-data/uploads/<file>.pdf
pdftotext /mnt/user-data/uploads/<file>.pdf -

# DOCX
extract-text /mnt/user-data/uploads/<file>.docx

# XLSX / spreadsheet — read with python/openpyxl or pandas
python3 -c "
import openpyxl
wb = openpyxl.load_workbook('/mnt/user-data/uploads/<file>.xlsx')
for sheet in wb.sheetnames:
    ws = wb[sheet]
    for row in ws.iter_rows(values_only=True):
        print(row)
"
```

For PDF reading strategies (scanned docs, tables, multi-column): `/mnt/skills/public/pdf-reading/SKILL.md`
For DOCX reading: `/mnt/skills/public/file-reading/SKILL.md`

Read the **entire document** before extracting. ITTs frequently scatter evaluation criteria,
word limits, and question lists across multiple sections (Instructions, Schedules, Annexes).

---

## Step 2 — Locate all structural elements

Scan the full document for these sources of requirements. They are often spread across separate sections and must all be captured:

| Source location | What to look for |
|---|---|
| **Instructions / Conditions of Tender** | Submission rules, general word/page caps, format requirements |
| **Evaluation / Award Criteria section** | Weightings per lot, section, or question; scoring scales |
| **Questionnaire / Schedule / Annex** | Individual questions with their own limits or scores |
| **Specification / Scope of Works** | Implicit requirements that must be addressed even if not scored |
| **Pricing / Commercial schedule** | Price/quality split; any scored commercial criteria |
| **Pass/Fail / Mandatory criteria** | Threshold conditions separate from scored questions |

> **Tip:** ITTs vary widely. Some list questions in a numbered table with word counts in an adjacent column. Others have questions embedded in prose with limits mentioned parenthetically (e.g. "no more than 500 words"). Others set a single global page limit for a whole lot. Capture whatever is stated; flag what is absent.

---

## Step 3 — Extract every question and requirement

For each identifiable response requirement, extract:

| Field | Description |
|---|---|
| **Ref** | Question or section reference as it appears in the document (e.g. Q3.2, Section 4, Lot 1 – Q2) |
| **Section / Theme** | Grouping or category (e.g. Quality, Social Value, Mobilisation, Technical) |
| **Question / Requirement** | Full question text or a faithful summary (never paraphrase to the point of losing meaning) |
| **Weighting (%)** | % weighting applied to this question or section, if stated |
| **Max Score** | Maximum score or points available, if stated (e.g. 10, Pass/Fail, 100) |
| **Scoring Scale** | The scale used (e.g. 0–10, 0/25/50/75/100, Pass/Fail) |
| **Word Limit** | Maximum word count, if stated |
| **Page Limit** | Maximum page count, if stated |
| **Attachment / Format Note** | Any instruction about format, attachments, templates, or additional evidence |
| **Pass/Fail?** | Yes / No — is this a mandatory threshold criterion? |
| **Notes** | Anything unusual: conflicting limits, ambiguous wording, cross-references |

### Rules for extraction

- **Capture every question** — do not filter, summarise, or combine questions unless the ITT itself groups them under a single scored criterion
- **Use the ITT's own numbering** — preserve the exact reference (Q1, 3.2, Section B – i)
- **Distinguish section weightings from question weightings** — if Section 3 = 30% and contains 3 equally weighted sub-questions, note that each sub-question is effectively ~10%
- **Flag every inference explicitly** — if a weighting or limit is not stated, mark the cell `[Not stated]`; if you have inferred a value from context, mark it `[Inferred — see Notes]` and explain the inference in the Notes column. Never present an inferred value as if it were stated.
- **Global limits apply unless overridden** — if the ITT states a 20-page limit for the whole response and no per-question limits, apply that note to every row
- **Pass/Fail items go at the top** of the table, clearly flagged, regardless of where they appear in the document
- **Do not add requirements not in the document.** If the bid team expects a social value question but the ITT does not include one, that is a flag for clarification — not a row in the register.
- **Do not drop requirements** because they seem easy or because Corndel clearly meets them. Every stated requirement gets a row.

---

## Step 4 — Output the in-chat table

Present a clean markdown table in the conversation:

```
## Tender Requirements: [Document / Buyer name]

**Total questions identified:** X  
**Total scored questions:** X  
**Pass/Fail criteria:** X  
**Evaluation model:** [e.g. Quality 60% / Price 40%] — or "Not stated"  
**Global word/page limit:** [X words / X pages per lot] — or "None stated"

| Ref | Section / Theme | Question / Requirement (summary) | Weighting | Max Score | Word Limit | Page Limit | Pass/Fail? |
|-----|----------------|----------------------------------|-----------|-----------|------------|------------|------------|
| ... | ...            | ...                              | ...       | ...       | ...        | ...        | ...        |

**⚠ Flags:**
- [List any ambiguities, missing data, or items requiring clarification from the buyer]
```

Keep the "Question / Requirement" column to a one-line summary in the chat table.
The full question text goes in the .xlsx workbook (Step 5).

---

## Step 5 — Produce the .xlsx workbook

**Mandatory first step:** Read `/mnt/skills/public/xlsx/SKILL.md` before writing any code.

Create a workbook with **two sheets**:

### Sheet 1: `Requirements Register`

Full extraction table with all fields from Step 3, including:
- Full question text (not truncated)
- All metadata columns
- Rows for pass/fail criteria at the top, then scored questions in document order
- Colour-coding:
  - **Red fill** (`FFE6E6`) for Pass/Fail rows
  - **Amber fill** (`FFF3CD`) for high-weighting rows (≥15%)
  - **Yellow fill** (`FFFDE7`) for rows with `[Not stated]` in any key field
- Column widths: Ref=8, Section=18, Question=50, Weighting=12, Max Score=12, Word Limit=12, Page Limit=12, Pass/Fail=10, Notes=30
- Freeze top row; bold headers; auto-filter on all columns

### Sheet 2: `Bid Planner`

A planning sheet the bid team can populate, with these columns:
- **Ref** — auto-populated from Sheet 1
- **Section / Theme** — auto-populated
- **Question (summary)** — auto-populated
- **Word Limit** — auto-populated
- **Weighting** — auto-populated
- **Owner** — blank (for user to fill)
- **Status** — dropdown: `Not Started` / `In Progress` / `Draft Complete` / `Reviewed` / `Final`
- **Target Word Count** — blank (for user to fill)
- **Due Date** — blank (for user to fill)
- **Notes / Dependencies** — blank (for user to fill)

Save to: `/mnt/user-data/outputs/tender-requirements-[buyer-name].xlsx`

Present the file with `present_files`.

---

## Step 6 — Post-extraction summary (in chat)

After presenting the file, provide:

```
**Requirements extraction complete — [Buyer / Document name]**

Questions found: [X] scored questions + [X] pass/fail criteria
Sections: [list section names and their weightings]
Evaluation model: [e.g. Quality 60% / Price 40%]
Tightest constraint: [e.g. "Q4 – Social Value: 500 words, 20% weighting"]

**Extraction integrity note:**
- Fields marked [Not stated]: [X] — these are genuine gaps in the ITT; do not assume values
- Fields marked [Inferred]: [X] — these are reasonable inferences; review before relying on them
- Flags requiring clarification: [N] — listed in the Notes column of the workbook

Suggested next steps:
1. Assign owners and due dates in the Bid Planner tab
2. Raise clarification questions with the buyer for any [Not stated] or ambiguous fields before the deadline
3. Run Win Themes analysis to align messaging before drafting
4. Use the Tender First-Draft skill to generate question responses one by one
```

---

## Edge cases

| Situation | Handling |
|---|---|
| **No explicit questions** — ITT describes a scope/spec and expects a free-format response | Extract each requirement or deliverable as a row; note "Free format — no prescribed questions" |
| **Multiple lots** | Create one sheet per lot, or clearly prefix all Refs with `Lot X –` |
| **Questions nested inside questions** | Capture the parent and each sub-part as separate rows; note the parent reference |
| **Conflicting limits** (e.g. global 20-page cap plus per-question 500-word limits) | Note both; flag in ⚠ Flags; default to the more restrictive limit |
| **Scoring descriptors only** (no % weighting) | Extract the descriptor scale; mark Weighting as `[Not stated]`; flag it |
| **Scanned / image PDF** | Use OCR path from `/mnt/skills/public/pdf-reading/SKILL.md`; note OCR was used and accuracy may vary |
| **Large document (50+ pages)** | Still read fully; do not skip appendices or schedules — limits are often buried there |
| **Pass/Fail criteria embedded in prose** | Flag these prominently; a missed mandatory criterion is a disqualification risk |
| **Pricing schedule / day rates only** | Include as a row in the register (Type = Commercial / Pricing); note it is a commercial criterion |

---

## Reference skills

- PDF reading (incl. OCR): `/mnt/skills/public/pdf-reading/SKILL.md`
- DOCX reading: `/mnt/skills/public/file-reading/SKILL.md`
- XLSX creation: `/mnt/skills/public/xlsx/SKILL.md`
- Next step — drafting responses: `/mnt/skills/user/tender-first-draft/SKILL.md`
- Next step — scoring a draft: `/mnt/skills/user/rfp-scorer/SKILL.md`