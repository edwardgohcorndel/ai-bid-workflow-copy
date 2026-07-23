---
name: update-response-library
description: >
  Update the Tender Response Library with high-scoring content from a winning bid submission.
  Use this skill whenever a user says they've won a bid, tender, or contract — even casually
  ("we got it!", "great news — we won", "just heard back, we were successful"). Also trigger
  when the user pastes or uploads evaluator feedback, a debrief, or scoring sheet alongside
  a submitted response. The skill extracts sections the evaluators scored highly, formats them
  as reusable library entries, and appends them to the master Tender Response Library markdown
  file in the Bid Management Hub project. Trigger on: "update the library", "add this to the
  library", "save this response", "log the winning content", "we won — update our boilerplate",
  "store the high-scoring sections", or any time a bid result is confirmed as a win and drafted
  content is present. Do not trigger for losses unless the user explicitly asks to log a
  post-loss lesson. Do not hallucinate scores or outcomes — only save what the user has confirmed.
---

# Update Tender Response Library

Closes the bid improvement loop: takes high-scoring content from a confirmed winning bid,
structures it as a reusable library entry, and appends it to the master Tender Response
Library markdown file in the Bid Management Hub Project.

**Core principle: only add content the user has confirmed is high-scoring. Never infer
a section was good unless the user says so or evaluator feedback explicitly scores it well.**

---

## Inputs required

Collect all of the following before proceeding. If anything is missing, ask.

| Input | How it's provided |
|---|---|
| **Winning submission content** | Uploaded .docx / .pdf, or pasted text from the bid |
| **Evaluator feedback / score sheet** | Pasted text, uploaded file, or user description of which sections scored well |
| **Bid metadata** | Client name, contract title, sector, approximate contract value, submission date — ask if not provided |
| **Confirmed win signal** | User must have stated the bid was won (don't assume) |

---

## STEP 0 — Confirm the win and gather context

Before extracting anything, confirm:

1. **Win confirmed?** The user must have explicitly said they won. If it's ambiguous, ask:
   > "Just to confirm — has this bid been formally awarded to you, or are you still waiting
   > to hear?"

2. **Collect bid metadata.** Ask in a single message if not already provided:
   > "Brilliant news — congratulations! To log this properly, can you give me:
   > - Client / buyer name
   > - Contract title
   > - Sector (e.g. education, health, government)
   > - Approximate contract value (optional but useful)
   > - Submission date"

3. **Confirm evaluator feedback is available.** Ask:
   > "Do you have any scoring or feedback from the evaluators — even a partial breakdown?
   > This helps us know which sections are worth adding to the library. If not, just tell me
   > which questions you feel were the strongest and I'll use that."

---

## STEP 1 — Identify high-scoring sections

### If evaluator feedback / scoring is provided:

Parse the feedback to identify sections or questions that received:
- A score of 4/5, 5/5, or equivalent "excellent" / "outstanding" ratings
- Specific positive written comments (e.g. "strong evidence", "clear methodology",
  "well-structured response")
- Full marks or above-average scores relative to the marking scheme

Build a **Scoring Summary** (shown in-chat):

```
SCORING SUMMARY
────────────────────────────────────────────────
Question / Section       Score       Evaluator comment (if any)
Q3.1 Social Value        5/5         "Excellent depth of community engagement evidence"
Q4.2 Methodology         4/5         "Clear and well-structured delivery plan"
Q5 Team & Experience     5/5         —
────────────────────────────────────────────────
Sections flagged for library: [list]
Sections NOT flagged (lower scores / no data): [list]
```

Show this to the user and ask:
> "Here's what scored well based on the feedback. I'll add these sections to the library.
> Anything you'd like to add or remove from this list before I proceed?"

Wait for confirmation.

### If no evaluator feedback — user identifies sections:

Ask:
> "Which questions or sections do you feel were particularly strong in this submission?
> You can name them by question number, heading, or just describe them and I'll find the
> right content."

Use the user's selection as the confirmed list. Don't second-guess it.

---

## STEP 2 — Extract and structure the content

For each confirmed high-scoring section:

### 2a. Extract the response text

From the uploaded submission file or pasted content, locate the full text of the relevant
section. If working from a .docx or .pdf, read the file and extract the relevant passage.

### 2b. Prepare the library entry

Format each section as a structured markdown entry:

```markdown
---

## [Topic / Question Theme]

**Bid:** [Client Name] — [Contract Title]
**Sector:** [Sector]
**Date:** [Submission Date]
**Score:** [Score if known, e.g. 5/5] | **Evaluator note:** [Quote if available, or "N/A"]
**Contract value:** [Value or "Not disclosed"]

### Response

[Full text of the high-scoring response section, lightly cleaned:
 - Remove any client-specific names that shouldn't be reused verbatim → replace with [CLIENT]
 - Remove any dates that are now stale → replace with [DATE]
 - Keep all structure, phrasing, evidence patterns, and win theme language intact
 - Do NOT summarise or paraphrase — preserve the actual response text]

### Why it worked

[2–3 bullet points explaining what made this section effective, inferred from evaluator
 comments or the strength of the response. These are prompts for future drafters, not
 marketing copy. Be specific: "Led with quantified social value impact before methodology"
 not "Strong response".]

### Reuse guidance

[1–2 sentences on when to reuse this: which question types, sectors, or buyer profiles
 this content suits best.]

---
```

### 2c. Assign a topic tag

Each entry gets one primary topic tag from this list (add a new one if none fits):

`social-value` | `methodology` | `team-and-experience` | `quality-management` |
`mobilisation` | `pricing` | `case-study` | `risk-management` | `innovation` |
`contract-management` | `diversity-and-inclusion` | `environmental` | `safeguarding` |
`stakeholder-engagement` | `technology-and-systems` | `other`

---

## STEP 3 — Access and update the library

The Tender Response Library is a single master markdown file on SharePoint:

**File:** `corndel-tender-response-library in markdown.md`
**Location:** `Marketing and Sales > Shared Documents > 05. Tenders > 05. Tender Response Library > Tender Response Library in markdown`
**Direct URL:** `https://corndel.sharepoint.com/:t:/r/Marketing%20and%20Sales/Shared%20Documents/05.%20Tenders/05.%20Tender%20Response%20Library/Tender%20Response%20Library%20in%20markdown/corndel-tender-response-library%20in%20markdown.md`

Access this file using the **Microsoft 365 MCP connector**.

### 3a. Read the current library

**Read the local snapshot first** to understand the existing structure before writing to SharePoint:
`C:\Users\HarryHopla\AppData\Roaming\Claude\local-agent-mode-sessions\0333aa08-c819-4bf7-8a5d-32afd181c4e5\71d05db8-61cf-4403-99b0-e3aa11abd102\local_8c8808d0-1a35-4b97-a8aa-6d9baf2e52f3\outputs\tender-response-library-latest.md`

This local copy is refreshed weekly and is faster to read than the live file. Use it to:
- Understand the existing structure and match the formatting style exactly
- Check for any existing entries on the same topic (flag duplicates to the user)
- Find the correct insertion point — always append new entries at the **end** of the file

**Important:** The local snapshot is read-only for reference. You must still write the new entry
to the live SharePoint file (see Step 3b below) — never write to the local snapshot file.

If the local file is not found, use the Microsoft 365 MCP to fetch the live SharePoint file directly.

### 3b. Check for duplicates

Before writing, scan existing entries for:
- Same bid / same client name → warn the user: "I can see there's already an entry from
  this client. Do you want to add this as a new entry alongside it, or replace the old one?"
- Same topic with a lower score → suggest replacing:
  "There's an existing [social-value] entry scored 3/5. This new one scored 5/5 — shall I
  replace it, or keep both?"

Wait for the user's decision on any duplicates before writing.

### 3c. Append the new entries

Construct the updated file content by appending each new library entry to the end of the
existing markdown file. Preserve all existing content exactly — only add, never modify or
delete existing entries unless the user has confirmed a replacement.

Use the Microsoft 365 MCP connector to write the updated content back to SharePoint,
overwriting the file at the path above.

---

## STEP 4 — Confirm and summarise

After the file has been updated, provide an in-chat summary:

```
✅ TENDER RESPONSE LIBRARY UPDATED

Bid: [Client] — [Contract Title]
Sections added: [N]

  1. [Topic tag] — [Question / Section title] (Score: [X/Y])
  2. [Topic tag] — [Question / Section title] (Score: [X/Y])
  ...

Duplicates resolved: [None / description of any replaced entries]
Library location: SharePoint — corndel-tender-response-library in markdown.md

These entries are now available for future drafters using the tender-first-draft skill.
```

Then ask:
> "Would you like to do a quick post-bid review — noting what you'd do differently next time?
> I can log that as a lessons-learned note alongside the library entries."

---

## Edge cases

| Situation | Handling |
|---|---|
| User says "we won" but has no submission content | Ask them to upload or paste the response before proceeding — you need the actual text to extract |
| No evaluator feedback at all | Use user's own assessment of strongest sections; note in the library entry that scores are self-assessed |
| Submission was a framework / multi-lot bid | Ask which lots were won; only extract content from awarded lots |
| User wants to add content from a loss ("this section was strong even though we lost") | Proceed, but label the entry clearly: `**Result:** Lost — section retained for quality of response` |
| Microsoft 365 / SharePoint connector unavailable | Produce all library entries as a formatted markdown block in chat and ask the user to paste it manually into `corndel-tender-response-library in markdown.md` at the end of the file in SharePoint |
| Library file not accessible | Check the user is authenticated to the Microsoft 365 MCP connector; the direct URL is `https://corndel.sharepoint.com/:t:/r/Marketing%20and%20Sales/Shared%20Documents/05.%20Tenders/05.%20Tender%20Response%20Library/Tender%20Response%20Library%20in%20markdown/corndel-tender-response-library%20in%20markdown.md` |
| Very large submission (many questions) | Process confirmed high-scoring sections only — don't bulk-import everything even if the user says "just add it all"; gently push back and confirm the list |
