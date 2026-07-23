---
name: compliance-matrix
description: "Build a compliance matrix from an RFP, ITT, or tender document that maps every mandatory (\"must have\") and desirable (\"should/would like\") requirement. Use this skill whenever a user wants to check, track, or demonstrate compliance with an RFP or tender. Trigger on phrases like: \"compliance matrix\", \"mandatory requirements\", \"what do we have to do?\", \"what do they want us to have?\", \"compliance check\", \"are we compliant?\", \"what are the mandatory criteria?\", \"map the requirements\", \"what must we include?\", \"compliance tracker\", or any time an RFP/ITT/tender document is present and the user needs to understand what the commissioner requires versus prefers. Works with PDF, Word (.docx), Excel, and pasted text. Always produces an in-chat summary AND a downloadable .xlsx compliance matrix workbook. Use this proactively at the start of any bid. If a tender document is present and no compliance matrix exists, suggest running this skill before drafting. This matrix is solution-focussed. highlight non-standard asks."
---

# Compliance Matrix Builder

Extracts every mandatory ("must") and desirable ("should / would like") requirement
from an RFP/ITT and produces a structured compliance matrix the bid team can use
to track and demonstrate compliance.

> **Golden rule: extract only what the document actually says. Do not infer
> requirements that are not stated, do not upgrade a "should" to a "must" without
> flagging it, and do not fill blank fields with guesses. Every requirement in the
> matrix must be traceable to a specific location in the source document. A flagged
> ambiguity is always preferable to a misclassified requirement.**

Output:
1. **In-chat summary** — headline counts and a concise requirements table
2. **Downloadable .xlsx workbook** — full compliance matrix, ready for the bid team

---

## Step 1 — Identify and read the source document

Check the conversation for an uploaded or pasted RFP, ITT, or tender document.

**If no document is present:** Ask the user to upload it or paste the relevant sections.

Read the file based on format:

```bash
# PDF (check for fonts first; if scanned, use OCR path)
pdffonts /mnt/user-data/uploads/<file>.pdf
pdftotext /mnt/user-data/uploads/<file>.pdf -

# DOCX
extract-text /mnt/user-data/uploads/<file>.docx

# XLSX / spreadsheet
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

Read the **entire document** before extracting. Mandatory requirements are
frequently scattered across specifications, schedules, terms, and appendices —
not just the obvious "Requirements" section.

---

## Step 2 — Identify requirement signal words

Use the following signal vocabulary to classify each requirement. Apply these
consistently throughout the whole document.

### Mandatory ("Must Have") signals
Requirements the commissioner **requires absolutely**. Non-compliance may
disqualify the bid or result in a failed evaluation:

| Signal words | Examples |
|---|---|
| **must**, **must not** | "The supplier must hold ISO 9001 certification" |
| **shall**, **shall not** | "Responses shall be submitted via the portal by 12:00" |
| **is required**, **are required** | "Evidence of public liability insurance is required" |
| **mandatory**, **required**, **essential** | "Mandatory: DBS checks for all delivery staff" |
| **will be expected to** | "The successful supplier will be expected to provide monthly MI" |
| **pass/fail**, **threshold** | Any criterion explicitly described as pass/fail |
| **minimum**, **at least** | "A minimum of 3 years' experience is required" |

### Desirable ("Should / Would Like") signals
Requirements the commissioner **prefers** but will not disqualify you for omitting.
Addressing these typically improves your score:

| Signal words | Examples |
|---|---|
| **should**, **should ideally** | "Suppliers should demonstrate sector experience" |
| **would like**, **would welcome** | "We would like to see evidence of innovation" |
| **preferred**, **preferable** | "A dedicated account manager is preferred" |
| **desirable**, **advantageous** | "Experience of NHS contracts is desirable" |
| **it is expected that** (non-binding context) | "We expect tenderers to consider..." |
| **where possible**, **as far as practicable** | "Suppliers should, where possible, use local labour" |
| **encouraged to**, **invited to** | "Tenderers are invited to propose added value" |

### Ambiguous — flag for review
Some requirements use ambiguous language. Flag these rather than guess:

- "The supplier **will** provide..." (sometimes mandatory, sometimes expectation)
- "**We expect** the supplier to..." (context-dependent)
- Requirements embedded in specification prose without clear modal verbs

When unsure, default to **Mandatory** and add a note — it is safer to over-comply
than to miss a genuine requirement.

---

## Step 3 — Extract every requirement

For each requirement found, extract:

| Field | Description |
|---|---|
| **Ref** | Your assigned reference (CM-001, CM-002 ...) plus the **exact source location** in the document (e.g. "Section 4.2, paragraph 3", "Schedule B, row 7", "Clause 7.1") — this is mandatory for every row |
| **Category** | Thematic grouping (see categories below) |
| **Requirement** | The requirement stated faithfully — use the document's own wording wherever possible; do not paraphrase so far that meaning is lost; keep to 1–2 sentences |
| **Type** | **Mandatory** / **Desirable** / **Flag for review** |
| **Signal word(s)** | The exact word(s) from the document that determined the classification (e.g. "must", "should", "shall") — if no signal word exists, note "Inferred from specification" |
| **Evidence / Response needed** | What the bid response must include to demonstrate compliance (certificate, narrative, case study, data, template, etc.) |
| **Compliance status** | Leave blank for the team to fill: `Compliant` / `Partial` / `Non-Compliant` / `TBC` |
| **Owner** | Leave blank for the team to assign |
| **Notes** | Ambiguities, cross-references, or risks — use this field to flag any requirement that was classified by inference rather than explicit signal wording |

### Extraction integrity rules

- **Only extract what the document states.** Do not add requirements the buyer "probably" intended or that are standard practice in the sector — if it is not in the document, it is not in the matrix.
- **Preserve the source location for every row.** A requirement without a traceable location cannot be verified by the bid team.
- **Flag every inference explicitly.** If a requirement is classified as Mandatory because of context rather than explicit signal wording, mark it as `[Inferred — see Notes]` in the Type field and explain the inference in Notes.
- **Do not merge requirements.** Two separate requirements in the document are two separate rows, even if they are thematically related. Merged rows hide compliance gaps.
- **Do not drop requirements that seem obvious or that Corndel clearly meets.** The matrix is a compliance record, not a filter. Every stated requirement must appear.

### Requirement categories

Group requirements under these standard themes (adapt if the RFP uses different
headings, but map to these where possible):

| Category | Typical content |
|---|---|
| **Eligibility & Legal** | Registration, insurance, accreditations, legal standing, DBS |
| **Financial** | Turnover thresholds, financial stability, pricing format |
| **Technical Capability** | Skills, qualifications, delivery methodology, technology |
| **Experience & Track Record** | Case studies, references, sector experience, years trading |
| **Quality & Assurance** | ISO standards, quality management, audit rights, KPIs |
| **Safeguarding & Compliance** | DBS, GDPR, health & safety, EDI, modern slavery |
| **Social Value** | Local employment, environmental commitments, community benefit |
| **Mobilisation & Delivery** | Timeline, staffing plan, TUPE, transition arrangements |
| **Commercial & Contractual** | Payment terms, IP, liability, contract terms acceptance |
| **Reporting & MI** | Data formats, reporting frequency, review meetings |
| **Added Value** | Innovation, continuous improvement, extras offered |

---

## Step 4 — Output the in-chat summary

Present a concise summary in the conversation:

```
## Compliance Matrix: [Document / Buyer name]

**Mandatory requirements identified:** [X]
**Desirable requirements identified:** [X]
**Flagged for review:** [X]
**Total requirements mapped:** [X]

### ⛔ Mandatory Requirements (must comply — non-compliance risks disqualification)

| Ref | Category | Requirement (summary) | Signal word | Evidence needed |
|-----|----------|-----------------------|-------------|-----------------|
| CM-001 | Eligibility & Legal | ... | must | ... |
| ... | | | | |

### 🔶 Desirable Requirements (should address — improves score)

| Ref | Category | Requirement (summary) | Signal word | Evidence needed |
|-----|----------|-----------------------|-------------|-----------------|
| CM-0XX | Social Value | ... | should | ... |
| ... | | | | |

### ⚠ Flagged for Review (ambiguous — classified as Mandatory pending clarification)

| Ref | Category | Requirement | Reason flagged |
|-----|----------|-------------|----------------|
| ... | | | |

**Key risks identified:**
- [Any showstopper mandatory requirements we may not currently meet]
- [Any eligibility requirements that need urgent verification]

**Suggested next actions:**
1. Assign owners for each mandatory requirement and confirm compliance evidence exists
2. Prioritise high-risk mandatory items for immediate internal checking
3. Decide which desirable requirements to address and to what depth
4. Raise clarification questions with the buyer on any flagged items
```

Keep requirement summaries to one line in the chat table. Full text goes in the workbook.

---

## Step 5 — Produce the .xlsx workbook

**Mandatory first step:** Read `/mnt/skills/public/xlsx/SKILL.md` before writing any code.

Create a workbook with **three sheets**:

### Sheet 1: `Compliance Matrix`

Full compliance matrix with all fields from Step 3. Formatting:

- **Red fill** (`FFE6E6`) for Mandatory rows
- **Amber fill** (`FFF3CD`) for Desirable rows
- **Yellow fill** (`FFFDE7`) for "Flag for Review" rows
- Mandatory rows listed first (sorted by Category), then Desirable, then Flagged
- Column widths: Ref=10, Category=20, Requirement=55, Type=14, Signal word=14, Evidence/Response=40, Compliance status=18, Owner=18, Notes=30
- Freeze top row; bold headers; auto-filter on all columns
- "Compliance status" column: dropdown validation — `Compliant` / `Partial` / `Non-Compliant` / `TBC`

### Sheet 2: `Mandatory Checklist`

A focused view of mandatory requirements only — for use in bid reviews and sign-off:

Columns:
- **Ref** — from Sheet 1
- **Category** — from Sheet 1
- **Requirement** — full text
- **Evidence / Response needed** — from Sheet 1
- **Evidence reference** — blank (user fills: document name, section, page)
- **Compliance status** — dropdown: `Compliant` / `Partial` / `Non-Compliant` / `TBC`
- **Confirmed by** — blank (user fills: name of person who verified compliance)
- **Date confirmed** — blank

Header note at top of sheet: *"This checklist covers all mandatory requirements. Every row must reach 'Compliant' status before submission."*

### Sheet 3: `Requirements by Category`

A pivot-style summary showing how many mandatory and desirable requirements fall
under each category — gives the bid team a quick view of where the heaviest compliance
burden sits.

Columns: Category | Mandatory count | Desirable count | Flagged count | Total

Save to: `/mnt/user-data/outputs/compliance-matrix-[buyer-name].xlsx`

Present the file with `present_files`.

---

## Step 6 — Post-extraction summary (in chat)

After presenting the file, provide:

```
**Compliance matrix complete — [Buyer / Document name]**

Mandatory requirements: [X] across [N] categories
Desirable requirements: [X]
Flagged for review (ambiguous classification): [X]
Requirements classified by inference (no explicit signal word): [X]

Heaviest compliance burden: [Category with most mandatory requirements]
Highest-risk items: [Any mandatory items that may be hard to evidence or meet]

**Extraction integrity note:**
- All [X] mandatory requirements are traceable to a named section and signal word
- [X] requirements were classified by inference and are flagged in the Notes column
- [X] requirements are flagged for review due to ambiguous language — recommend clarification with the buyer before submission

Suggested next steps:
1. Work through the Mandatory Checklist tab — assign owners and confirm evidence for each item
2. Raise clarification questions with the buyer on flagged items before the deadline
3. Decide which desirable requirements to address and allocate word count accordingly
4. Use the Tender First-Draft skill to draft responses once compliance is confirmed
```

---

## Edge cases

| Situation | Handling |
|---|---|
| **No explicit modal verbs** — spec-style document written in the indicative | Treat all stated deliverables as Mandatory; note "Inferred from specification" in Signal word column |
| **Contradictory requirements** | Extract both; flag both; add a note recommending clarification with the buyer |
| **Requirements nested in tables or schedules** | Extract each row as a separate requirement; note the table reference |
| **Pricing / commercial requirements** | Include these (e.g. "must submit a fully priced schedule") — commercial compliance is as important as technical |
| **Large document (50+ pages)** | Read in full; do not skip appendices — mandatory criteria are often buried in terms and conditions |
| **Scanned / image PDF** | Use OCR path from `/mnt/skills/public/pdf-reading/SKILL.md`; note accuracy may vary |
| **Already have a requirements register** | Import refs and question text from it; add the Type, Signal word, Evidence, and Status columns |
| **Framework / DPS with multiple lots** | Treat each lot as a separate section; prefix refs with lot number (e.g. `L1-CM-001`) |
| **User wants a quick verbal check only** | Produce the in-chat table only; offer the workbook as a follow-up |

---

## Reference skills

- PDF reading (incl. OCR): `/mnt/skills/public/pdf-reading/SKILL.md`
- DOCX reading: `/mnt/skills/public/file-reading/SKILL.md`
- XLSX creation: `/mnt/skills/public/xlsx/SKILL.md`
- Tender requirements analysis (questions & weightings): `/mnt/skills/user/tender-requirements-analysis/SKILL.md`
- Win themes: `/mnt/skills/user/win-themes/SKILL.md`
- First-draft responses: `/mnt/skills/user/tender-first-draft/SKILL.md`
- Scoring a draft: `/mnt/skills/user/rfp-scorer/SKILL.md`