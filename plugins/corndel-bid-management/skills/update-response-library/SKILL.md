---
name: "update-response-library"
description: "Update Corndel's Tender Response Library with high-scoring content from a winning bid submission, and file the winning response in the Successful Tender Responses folder on SharePoint. Use this skill whenever a user says they've won a bid, tender, or contract — even casually (\"we got it!\", \"great news — we won\", \"just heard back, we were successful\"). Also trigger when the user pastes or uploads evaluator feedback, a debrief, or scoring sheet alongside a submitted response. Trigger on: \"update the library\", \"add this to the library\", \"save this response\", \"log the winning content\", \"we won — update our boilerplate\", \"store the high-scoring sections\", or any time a bid result is confirmed as a win and drafted content is present. Do not trigger for losses unless the user explicitly asks to log a post-loss lesson. Do not hallucinate scores or outcomes — only save what the user has confirmed."
---

# Update Tender Response Library

Closes the bid improvement loop: takes high-scoring content from a confirmed winning bid,
structures it as a reusable library entry, and adds it to Corndel's Tender Response Library on
SharePoint. Also files the full winning response in the Successful Tender Responses folder so it
becomes available as a style benchmark for future bids.

**Core principle: only add content the user has confirmed is high-scoring. Never infer a section
was good unless the user says so or evaluator feedback explicitly scores it well. Never invent
scores, evaluator comments or outcomes.**

---

## Canonical SharePoint locations

Access both with the **Microsoft 365 connector** (`sharepoint_search`,
`sharepoint_folder_search`, `read_resource`, `sharepoint_update_file`,
`sharepoint_upload_file`).

### 1. Tender Response Library — where reusable entries go

**Link:**
`https://corndel.sharepoint.com/:w:/r/Marketing%20and%20Sales/_layouts/15/Doc.aspx?sourcedoc=%7BA529D225-6194-4BFF-BCD0-D3531A86E836%7D&file=Tender%20Response%20Library.docx&nav=eyJjIjoxOTg4MDk4NzQ4fQ&action=default&mobileredirect=true`

**Resolved path:**
`Marketing and Sales > Shared Documents > 05. Tenders > 05. Tender Response Library > Tender Response Library.docx`

Find it with `sharepoint_search(query="Tender Response Library", fileType="docx")` and take the
result whose `webUrl` contains `05. Tenders/05. Tender Response Library/`.

**Critical: verify you have the master before writing.** This title also returns stale snapshots
inside individual bid folders (`NHS Tenders/...`, `Ministry of Defence/...`) and personal OneDrive
copies under `corndel-my.sharepoint.com/personal/...`. **Writing to one of those silently loses
the content.** Confirm the `05. Tender Response Library` path and the modified date before any
write, and state which file you are writing to before you do it.

The library is organised by topic, with a table of contents at the front. Known structure:
- Common bid questions
- Executive summary / company overview; Proposed solution; Awards
- Curriculum content by standard — Leadership and Management, Data, AI
- Added value and innovation; value-added services; use of technology

New entries go **under the matching existing heading** where one exists, and only at the end as a
new section where none fits. Match the document's existing heading levels and formatting.

### 2. Successful tender responses — where the full winning bid gets filed

**Link:**
`https://corndel.sharepoint.com/Marketing%20and%20Sales/Shared%20Documents/Forms/AllItems.aspx?id=%2FMarketing%20and%20Sales%2FShared%20Documents%2F05%2E%20Tenders%2F11%2E%20Successful%20tender%20responses&viewid=b311671f%2D62cf%2D490c%2Dbf2c%2De30a3e389590`

**Resolved path:**
`Marketing and Sales > Shared Documents > 05. Tenders > 11. Successful tender responses`

Find it with `sharepoint_folder_search(name="Successful tender responses")`. It contains a
**`Markdown versions`** subfolder holding `Successful tender responses in markdown.zip` — the
markdown copies are what `tender-first-draft` and `win-themes` retrieve from, so add one there
too where you can.

Everything in this folder is treated as a confirmed win by the other bid skills. Only file
genuine wins here.

---

## Inputs required

| Input | How it's provided |
|---|---|
| **Winning submission content** | Uploaded .docx / .pdf, or pasted text |
| **Evaluator feedback / score sheet** | Pasted text, uploaded file, or the user's description of which sections scored well |
| **Bid metadata** | Client name, contract title, sector, approximate contract value, submission date |
| **Confirmed win signal** | The user must have stated the bid was won — never assume |

---

## STEP 0 — Confirm the win and gather context

1. **Win confirmed?** If ambiguous, ask:
   > "Just to confirm — has this been formally awarded, or are you still waiting to hear?"

2. **Collect metadata** in a single message if not already provided:
   > "Congratulations. To log this properly, can you give me the client name, contract title,
   > sector, approximate contract value (optional), and submission date?"

3. **Ask about feedback:**
   > "Do you have any scoring or feedback from the evaluators, even a partial breakdown? If not,
   > just tell me which questions you felt were strongest and I'll use that."

---

## STEP 1 — Identify high-scoring sections

### If evaluator feedback is provided

Identify sections that received top-band scores, "excellent"/"outstanding" ratings, or specific
positive written comments. Build a **Scoring Summary** in chat:

```
SCORING SUMMARY
────────────────────────────────────────────────
Question / Section       Score       Evaluator comment (if any)
Q3.1 Social Value        5/5         "Excellent depth of community engagement evidence"
Q4.2 Methodology         4/5         "Clear and well-structured delivery plan"
Q5 Team & Experience     5/5         —
────────────────────────────────────────────────
Flagged for library: [list]
Not flagged (lower scores / no data): [list]
```

Ask: **"Anything you'd like to add or remove before I proceed?"** Wait for confirmation.

### If no evaluator feedback

Ask which sections the user felt were strongest. Use their selection as the confirmed list and
don't second-guess it — but label the entries as self-assessed.

---

## STEP 2 — Extract and structure the content

### 2a. Extract the response text

Locate the full text of each relevant section from the submission file. Read the .docx or .pdf
rather than working from memory.

### 2b. Prepare the library entry

```markdown
---

## [Topic / Question Theme]

**Bid:** [Client Name] — [Contract Title]
**Sector:** [Sector]
**Date:** [Submission Date]
**Score:** [Score if known, or "Self-assessed — no evaluator breakdown"]
**Evaluator note:** [Verbatim quote if available, or "N/A"]
**Contract value:** [Value or "Not disclosed"]
**Word limit applied:** [If known — useful context for reuse]

### Response

[Full text of the high-scoring section, lightly cleaned:
 - Replace client-specific names that shouldn't be reused verbatim with [CLIENT]
 - Replace stale dates with [DATE]
 - Replace figures that will age (achievement rates, headcount, award years) with
   [FIGURE: description — verify before reuse]
 - Anonymise any named learner or individual
 - Keep all structure, phrasing, evidence patterns and win theme language intact
 - Do NOT summarise or paraphrase — preserve the actual response text]

### Why it worked

[2–3 specific bullets. These are prompts for future drafters, not marketing copy.
 "Led with quantified social value impact before methodology" — not "Strong response".]

### Reuse guidance

[1–2 sentences: which question types, sectors or buyer profiles this suits, and anything that
 must be re-verified before reuse.]

---
```

### 2c. Assign a topic tag

One primary tag per entry (add a new one only if none fits):

`social-value` | `methodology` | `curriculum-content` | `curriculum-delivery` |
`learner-support` | `team-and-experience` | `quality-management` | `mobilisation` |
`pricing` | `case-study` | `risk-management` | `innovation` | `contract-management` |
`diversity-and-inclusion` | `environmental` | `safeguarding` | `stakeholder-engagement` |
`technology-and-systems` | `data-and-reporting` | `other`

---

## STEP 3 — Write to SharePoint

### 3a. Read the current library

Retrieve the master and read it before writing. Use it to:
- Match the existing structure and formatting exactly
- Identify the correct heading to file each entry under
- Check for existing entries on the same topic

**State the file path you are about to write to, and confirm it is the master, before writing.**

### 3b. Check for duplicates

- Same bid or client already present → *"There's already an entry from this client. Add alongside,
  or replace?"*
- Same topic with a lower score → *"There's an existing social-value entry scored 3/5. This one
  scored 5/5 — replace it, or keep both?"*

Wait for the user's decision before writing.

### 3c. Update the library

Append or insert the new entries. Preserve all existing content exactly — only add, never modify
or delete unless the user has confirmed a replacement. Write back with the connector.

### 3d. File the full winning response

Upload the complete submission to
`Marketing and Sales > Shared Documents > 05. Tenders > 11. Successful tender responses`, named
`[Client] - [Contract Title] - [Month Year] - WON.docx`. Where practical, also add a markdown
version to the `Markdown versions` subfolder so the retrieval skills can parse it quickly.

---

## STEP 4 — Confirm and summarise

```
✅ TENDER RESPONSE LIBRARY UPDATED

Bid: [Client] — [Contract Title]
Sections added: [N]

  1. [Topic tag] — [Question / Section title] (Score: [X/Y])
  2. [Topic tag] — [Question / Section title] (Score: [X/Y])

Duplicates resolved: [None / description]
Library file written: [full SharePoint path — confirm it is the master]
Full response filed to: 11. Successful tender responses
Figures marked for re-verification: [N]

These are now available to tender-first-draft and win-themes.
```

Then ask:
> "Want to do a quick post-bid review — what you'd do differently next time? I can log that as a
> lessons-learned note alongside the entries."

---

## Edge cases

| Situation | Handling |
|---|---|
| User says "we won" but has no submission content | Ask them to upload or paste the response. You need the actual text. |
| No evaluator feedback at all | Use the user's own assessment; label entries as self-assessed in the metadata. |
| Framework or multi-lot bid | Ask which lots were won; only extract from awarded lots. |
| User wants to add content from a loss | Proceed, but label clearly: `**Result:** Lost — section retained for quality of response`, and do **not** file it in `11. Successful tender responses`. |
| Search returns several copies of the library | Do not write until you have confirmed the `05. Tender Response Library` master. Writing to a per-bid snapshot or a personal OneDrive copy loses the content silently. |
| Microsoft 365 connector unavailable | Produce all entries as a formatted markdown block in chat and ask the user to paste them into the master manually. Give the exact heading each entry belongs under. |
| Write to SharePoint fails | Say so plainly, output the entries in chat so nothing is lost, and tell the user what to paste where. Never report success you have not verified. |
| Content contains personal data | Anonymise learner case studies before saving. Named client referees, staff CVs and individual contact details should not be stored in reusable boilerplate — flag this and check the Corndel GDPR and Data Security policy. |
| Content contains figures that will age | Replace with `[FIGURE: description — verify before reuse]`. Stale achievement rates recycled into a future bid become false contractual claims. |

