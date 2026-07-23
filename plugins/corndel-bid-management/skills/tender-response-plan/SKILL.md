---
name: tender-response-plan
description: >
  Generate a fully populated Tender Response Plan workbook from an RFP, ITT, or tender document.
  Use this skill whenever a user wants to plan, schedule, or coordinate a bid response — even if
  they don't say "tender response plan" explicitly. Trigger on: "create a response plan", "build
  a bid plan", "set up a project plan for this tender", "who owns what in this bid?", "when do
  drafts need to be done?", "schedule the bid milestones", "populate the response plan template",
  "fill in the project plan", "set dates for this tender", or any time a submission deadline is
  known and the team needs to work backwards to assign owners and milestone dates. Works with PDF,
  Word (.docx), Excel, and pasted text. Always produces a downloadable .xlsx workbook based on
  the Corndel Tender Response Plan Template — with the Project Plan, Docs to Submit, and RACI
  tabs pre-populated. Use proactively whenever a bid kick-off is happening and no response plan
  yet exists.
---

# Tender Response Plan

Generates a populated Tender Response Plan workbook. The output replicates the Corndel template
structure exactly, pre-filling milestone dates (working backwards from the submission deadline),
assigning owners, and listing documents to submit — all in one downloadable `.xlsx` file.

---

## Step 1 — Gather the inputs

Check the conversation for:

| Input | Where to find it | Required? |
|---|---|---|
| **Submission deadline** | RFP/ITT document, or stated by user | **Mandatory** |
| **Clarification question deadline** | RFP/ITT document | Strongly preferred |
| **Documents to submit** | RFP/ITT document — typically in Instructions or Schedules section | Strongly preferred |
| **Bid team members and roles** | User message, or infer standard roles from RACI | Preferred |
| **Bid Manager name** | User message | Preferred |
| **Buyer / tender name** | RFP/ITT document or user message | Preferred |

**If a source document is attached**, read it now to extract deadlines and document list:

```bash
# PDF
pdftotext /mnt/user-data/uploads/<file>.pdf -

# DOCX
extract-text /mnt/user-data/uploads/<file>.docx

# XLSX
python3 -c "
import openpyxl
wb = openpyxl.load_workbook('/mnt/user-data/uploads/<file>.xlsx')
for sheet in wb.sheetnames:
    ws = wb[sheet]
    for row in ws.iter_rows(values_only=True):
        if any(v is not None for v in row):
            print(row)
"
```

**If key inputs are missing**, ask the user:
- "What is the submission deadline?"
- "Do you have a list of documents to submit, or shall I infer from the ITT?"
- "Who is the Bid Manager, and who are the key owners (Commercial Lead, Legal, etc.)?"

Do not proceed to Step 2 until you have at least the submission deadline.

---

## Step 2 — Calculate milestone dates

Work backwards from the **submission deadline** using the following standard schedule.
All intervals are **working days** (Mon–Fri, skipping weekends).

| Milestone | Days before submission | Notes |
|---|---|---|
| Kick-off meeting | –28 | 4 weeks before submission |
| 1st quality draft complete | –21 | 3 weeks before |
| 1st commercial draft complete | –21 | Same day as quality draft |
| 1st quality draft review | –18 | 3 days after 1st draft |
| 1st commercial draft review | –18 | Same day as quality review |
| 2nd quality draft complete | –14 | 2 weeks before |
| 2nd commercial draft complete | –14 | Same day |
| 2nd quality draft review | –11 | 3 days after 2nd draft |
| 2nd commercial draft review | –11 | Same day |
| Other schedules complete | –10 | Financial standing, accreditations, etc. |
| T&C review complete | –10 | Legal review |
| Final quality draft complete | –5 | 1 week before |
| Final commercial draft complete | –5 | Same day |
| Submit/upload | –1 | Day before deadline |

If the RFP states a **clarification question deadline**, record it separately in the Project Plan
header row (column S). It typically falls 2–3 weeks before submission.

> **Tip:** If the submission deadline is fewer than 28 working days away, compress the schedule
> proportionally and flag this to the user as a tight timeline.

**Working day calculation (Python helper):**

```python
from datetime import date, timedelta

def add_working_days(start_date, working_days):
    """Add working_days (can be negative) to start_date, skipping weekends."""
    d = start_date
    delta = 1 if working_days >= 0 else -1
    remaining = abs(working_days)
    while remaining > 0:
        d += timedelta(days=delta)
        if d.weekday() < 5:  # Mon–Fri
            remaining -= 1
    return d

# Example: submission on 2024-09-30
submission = date(2024, 9, 30)
kickoff = add_working_days(submission, -28)
```

---

## Step 3 — Build the workbook

**Mandatory first step:** Read `/mnt/skills/public/xlsx/SKILL.md` before writing any code.

Load and populate the Tender Response Plan template. The template has **7 sheets**:

1. `Docs to submit` — list of documents to submit, with owner and status
2. `Project Plan` — milestone schedule with dates, owners, and key deadline markers
3. `CQs` — clarification questions tracker (leave blank / preserve template)
4. `Non-standard requirements` — (leave blank / preserve template)
5. `Competitor analysis` — (leave blank / preserve template)
6. `Win themes` — (leave blank / preserve template)
7. `RACI matrix` — responsibility assignment matrix

Populate sheets 1, 2, and 7. Leave sheets 3–6 as template placeholders.

---

### Sheet 1: `Docs to submit`

Headers (row 1):
`Section | Requested information | Owner(s) | Completion (Done, In Progress, Not Started)`

- Populate one row per document to submit, extracted from the ITT/RFP
- Assign **Owner(s)** based on document type (see owner mapping below)
- Set **Completion** to `Not Started` for all rows
- Keep the `A/L` and `Outstanding items` rows at the bottom of the sheet (rows 16+ as in template)

**Typical document types and default owners:**

| Document type | Default owner |
|---|---|
| Written quality/methodology responses | Bid Manager |
| Commercial / pricing schedule | Commercial Lead |
| Financial standing / accounts | Commercial Head of |
| Legal / T&C schedules | Legal |
| TUPE / HR schedules | Commercial Lead |
| Technical specifications | Technical |
| Accreditations / certificates | Bid Manager |
| Social value | Bid Manager |

---

### Sheet 2: `Project Plan`

**Row 1 (header strip):**
- Column S: `Clarification question deadline` (yellow fill `FFFFFF00`) — populate with the CQ deadline date if known
- Column X: `Submit/upload` (yellow fill `FFFFFF00`) — populate with submission deadline –1 working day
- Column Z: `Deadline / [Bid Manager name] A/L` (red fill `FFFF0000`) — populate with the submission deadline

**Row 2 (column headers):**
`Requested information | Specific asks | Owner(s)` — preserve as-is

**Rows 3–15 (milestones)** — one row per milestone in this order:

| Row | Milestone label | Column C: Owner |
|---|---|---|
| 3 | Kick-off meeting | Bid Manager |
| 4 | 1st quality draft complete | Bid Manager |
| 5 | 1st commercial draft complete | Commercial Lead |
| 6 | 1st quality draft review | Bid Manager |
| 7 | 1st commercial draft review | Commercial Head of |
| 8 | 2nd quality draft complete | Bid Manager |
| 9 | 2nd commercial draft complete | Commercial Lead |
| 10 | 2nd quality draft review | Bid Manager |
| 11 | 2nd commercial draft review | Commercial Head of |
| 12 | Other schedules complete (including financial standing) | Commercial Lead |
| 13 | Terms and Conditions review complete | Legal |
| 14 | Final quality draft complete | Bid Manager |
| 15 | Final commercial draft complete | Commercial Lead |

For each milestone row, place the **calculated date** in the column that corresponds to that
date on the timeline header. The Project Plan uses a column-per-date layout (columns D onwards),
so you must either:

**Option A (recommended — simpler, fully clear):** Add a `Target Date` column (column D)
with the milestone date in `DD/MM/YYYY` format, and a `Status` dropdown column (column E)
with values: `Not Started`, `In Progress`, `Complete`. Preserve existing columns S, X, Z for
the key deadline markers.

**Option B (advanced):** Replicate the original Gantt-style column-per-date layout by
populating date headers across columns D–Z, with milestone markers in the correct cells.
Use this only if the user has specifically requested a Gantt-style view.

Default to **Option A** unless instructed otherwise.

---

### Sheet 7: `RACI matrix`

Headers (row 1, columns B–J as in template):
`Bid Manager | Commercial Lead | Commercial Head of | CRO | Legal | Product | Operations | Workshop | Technical`

Populate the task list in column A with the key bid tasks:

| Task | Bid Manager | Commercial Lead | Commercial Head of | CRO | Legal | Product | Operations | Technical |
|---|---|---|---|---|---|---|---|---|
| RFP review & clarification questions | R/A | C | I | I | C | I | I | C |
| Bid/no-bid decision | C | C | A | R | C | I | I | I |
| Kick-off meeting | R/A | R | I | I | C | C | C | C |
| Quality response drafting | R/A | I | I | I | I | C | C | C |
| Commercial / pricing | C | R/A | C | I | C | I | I | I |
| T&C review | I | C | I | I | R/A | I | I | I |
| Financial standing schedules | C | R | A | I | I | I | I | I |
| Technical schedules | I | I | I | I | I | C | I | R/A |
| Internal review (quality) | R/A | I | C | I | I | C | C | C |
| Internal review (commercial) | C | R | A | I | C | I | I | I |
| Final submission | R/A | C | I | I | C | I | I | I |

RACI key: R = Responsible, A = Accountable, C = Consulted, I = Informed

Adjust roles if the user provides specific team members or a different org structure.

---

## Step 4 — Formatting requirements

Apply the following formatting to match the Corndel template style:

- **Font:** Arial 10pt throughout
- **Header rows:** Bold, white text on dark background (`FF203864` — dark navy)
- **Alternating row fill:** Light grey (`FFF3F3F3`) on every other data row
- **Key deadline cells (Project Plan row 1):**
  - CQ deadline (col S): Yellow fill `FFFFFF00`
  - Submit/upload (col X): Yellow fill `FFFFFF00`
  - Submission deadline (col Z): Red fill `FFFF0000`, white bold text
- **Column widths:**
  - `Docs to submit`: A=12, B=45, C=20, D=30
  - `Project Plan`: A=42, B=30, C=20, D=15, E=15
  - `RACI matrix`: A=35, B–J=16
- **Freeze pane:** Row 2 on `Docs to submit` and `Project Plan` sheets
- **Auto-filter:** On header row of `Docs to submit`
- **Date format:** `DD MMM YYYY` (e.g. `15 Sep 2024`)

---

## Step 5 — Save and present

Save to: `/mnt/user-data/outputs/tender-response-plan-[buyer-name].xlsx`

Then recalculate formulas:
```bash
python3 /mnt/skills/public/xlsx/scripts/recalc.py /mnt/user-data/outputs/tender-response-plan-[buyer-name].xlsx
```

Present the file with `present_files`.

---

## Step 6 — Post-output summary (in chat)

After presenting the file, provide a brief summary:

```
**Tender Response Plan — [Buyer / Tender name]**

Submission deadline: [date]
Clarification question deadline: [date or "Not stated"]
Working days available: [N]

Key milestones:
- Kick-off meeting: [date]
- 1st drafts due: [date]
- Final drafts due: [date]
- Submit/upload by: [date]

Documents to submit: [N] items identified
Owners assigned: [list unique owners]

⚠ Flags: [any compressed timeline, missing inputs, or assumptions made]

Suggested next steps:
1. Review and adjust owner assignments in the Docs to Submit tab
2. Share with bid team at kick-off meeting
3. Run Clarification Questions skill to populate the CQs tab
4. Run Win Themes skill to align messaging before drafting starts
```

---

## Edge cases

| Situation | Handling |
|---|---|
| **Deadline < 4 weeks away** | Compress milestone schedule proportionally; flag as tight timeline; note which milestones may need to be combined |
| **No CQ deadline stated** | Leave column S blank; note "CQ deadline not stated — confirm with buyer" |
| **No document list in ITT** | Populate Docs to Submit with standard Corndel bid document types; note these are assumed |
| **Non-standard team structure** | Use user-provided names/roles; adjust RACI accordingly |
| **Multiple lots** | Add a note in the workbook title and flag that separate response plans may be needed per lot |
| **Weekend or bank holiday deadline** | Note this to the user and treat the preceding Friday as the effective deadline |

---

## Reference skills

- XLSX creation: `/mnt/skills/public/xlsx/SKILL.md`
- PDF reading: `/mnt/skills/public/pdf-reading/SKILL.md`
- DOCX reading: `/mnt/skills/public/file-reading/SKILL.md`
- Clarification questions: `/mnt/skills/user/clarification-questions/SKILL.md`
- Win themes: `/mnt/skills/user/win-themes/SKILL.md`
- Compliance matrix: `/mnt/skills/user/compliance-matrix/SKILL.md`
