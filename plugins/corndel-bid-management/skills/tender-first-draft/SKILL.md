---
name: tender-first-draft
description: "Generate a first-draft tender response to a specific question or lot from an RFP/ITT document. Use this skill whenever the user wants to write, draft, or respond to a tender question, bid section, or procurement requirement, including when they just say \"help me answer this question\" and there's an RFP or tender context present. The skill retrieves verbatim content chunks from the Tender Response Library or previous bids to ground every claim in real evidence, mirrors the house style, applies Shipley/APMP best practices, and incorporates win themes and discriminators. Always produces a downloadable .docx file. Trigger on phrases like: \"draft a response\", \"write this section\", \"answer this tender question\", \"help me respond to this ITT\", \"first draft for question X\", or any time a tender question and example content are both present. Do not hallucinate."
---

# Tender First-Draft Generation Skill

Generates a bid-ready first draft for a specific tender question or lot response.
Output is always a downloadable Word (.docx) file.

**Core principle: every factual claim in the draft must be traceable to a retrieved chunk of
real content from the Tender Response Library or a previous bid response. If no real content
exists to support a claim, insert a `[PLACEHOLDER: description]` rather than inventing facts.**

---

## Before you write anything: read the DOCX skill

**Mandatory first step:** Read `/mnt/skills/public/docx/SKILL.md` before generating any file.
It contains the exact Python/library approach required for .docx creation in this environment.

---

## Inputs required

The user must supply all of the following. If anything is missing, ask before proceeding.

| Input | How it's provided |
|---|---|
| **RFP / ITT document** | Uploaded file or pasted text |
| **Target question(s)** | Identified by the user (e.g. "Question 3.2", "Lot 1 - Social Value") |
| **Tender Response Library / past bids** | Via file connector (Google Drive / SharePoint) or user-uploaded files -- **mandatory** |
| **Word / page limit** | Stated in the RFP, or confirmed by the user |
| **Win themes** | Optional but strongly encouraged -- ask if not provided |

---

## STEP 0 -- Mandatory retrieval (do this before any drafting)

This step is non-negotiable. Do not write a single sentence of the draft until you have
retrieved real content chunks. AI-generated text without grounding in real source material
produces fluent but factually hollow responses that fail evaluators.

### 0a. Identify what to retrieve

From the target question, extract the 3-5 key topics the response must address. Examples:
- "Social value" question: retrieve past social value responses, community impact data,
  named charity partnerships, apprenticeship numbers, local spend percentages
- "Methodology" question: retrieve past methodology sections, named tools/systems,
  process descriptions, team structure descriptions, delivery timelines

### 0b. Retrieve from the Tender Response Library

**Priority 1 — Read the local snapshot first (fastest, always try this first):**

A weekly-refreshed local snapshot is kept at:
`C:\Users\HarryHopla\AppData\Roaming\Claude\local-agent-mode-sessions\0333aa08-c819-4bf7-8a5d-32afd181c4e5\71d05db8-61cf-4403-99b0-e3aa11abd102\local_8c8808d0-1a35-4b97-a8aa-6d9baf2e52f3\outputs\tender-response-library-latest.md`

Attempt to `Read` this file. If it exists and has content, use it as your primary TRL source —
it is kept in sync with the live SharePoint version every Friday at 16:30.

**Priority 2 — Also check the tender feedback snapshot:**

Past evaluator feedback (wins, losses, scores, recurring themes) is compiled at:
`C:\Users\HarryHopla\AppData\Roaming\Claude\local-agent-mode-sessions\0333aa08-c819-4bf7-8a5d-32afd181c4e5\71d05db8-61cf-4403-99b0-e3aa11abd102\local_8c8808d0-1a35-4b97-a8aa-6d9baf2e52f3\outputs\tender-feedback-latest.md`

Read this file to identify recurring strengths and weaknesses relevant to the current question.
For example, if drafting a Quality section, check whether past feedback flagged quality evidence
as insufficient. Use this intelligence to steer emphasis and avoid known blind spots.

**Priority 3 — Fall back to SharePoint only if local files are absent or empty:**

If the local files above are not found, use the SharePoint connector:
1. Search the library using topic keywords from Step 0a
2. Retrieve the **full text** of 2-4 relevant past responses or boilerplate documents.
   Where the library flags scoring or outcome (e.g. "won", "scored 5/5", "high-scoring"),
   prioritise those documents -- they are the primary style reference for Step 1a.
   If no scoring metadata is available, use recency as the next filter.
3. From each retrieved document, extract verbatim **content chunks** -- specific paragraphs,
   sentences, or data points that are directly relevant to the current question
4. Log each chunk with its source filename, page/section reference, and win status if known
   (e.g. "won -- [client name, year]" or "outcome unknown")

**If neither local files nor a connector are available:**
- Ask the user to paste or upload at least one relevant past response or approved content block
- Make clear this is required to proceed: *"To avoid making up facts, I need real content from
  your Tender Response Library before I can draft. Can you paste a past response on a similar
  topic, or upload a document from your library?"*
- If the user explicitly accepts that no library content is available, proceed -- but every
  factual claim must be marked `[PLACEHOLDER: description]` rather than invented

### 0c. Build the Content Inventory

Before drafting, produce a brief **Content Inventory** (in-chat, not in the .docx) showing
the chunks you have retrieved and will draw on:

```
CONTENT INVENTORY
---------------------------------------------------------
Source: [filename / document title]
Section: [page or heading reference]
Chunk: "[verbatim extract -- up to ~100 words]"
Relevance: [which part of the response this supports]

Source: [filename / document title]
...
---------------------------------------------------------
Total chunks retrieved: [N]
Gaps identified (no source content found): [list topics where placeholders will be needed]
```

Ask the user: **"Here's what I've retrieved. Does this look like the right content to draw on,
or should I search for anything else before I start drafting?"**

Wait for confirmation before proceeding.

---

## Step 1 -- Analyse the inputs

### 1a. Style fingerprint (from winning responses)

The style fingerprint must be built from the highest-scoring or confirmed-winning responses
retrieved in Step 0b -- not from all retrieved content equally. Where win status is unknown,
use the most recent responses as the fallback. Losing or unscored bids should not set the
style benchmark.

Read those winning/high-scoring documents and extract:
- **Tone**: formal/semi-formal, first-person/third-person, active/passive voice ratio
- **Sentence structure**: typical length, use of bullet lists vs prose, paragraph length.
  Note specifically whether winning responses use short declarative sentences or longer
  evidence-led sentences -- this is the pattern to replicate.
- **Opening conventions**: how winning responses begin each section (statement of capability,
  direct answer to the question, named example, data point -- note which is most common)
- **Vocabulary register**: technical depth, acronym usage, sector-specific language
- **Structural patterns**: how sections open and close, use of headers/subheadings
- **Evidence style**: how data, case studies, and named individuals are cited in winning bids
- **Approved terminology**: recurring formulations the organisation uses (e.g. how they
  refer to themselves, standard commitment phrases) -- reuse these verbatim in the draft

If no confirmed winning responses are available, note this explicitly and base the fingerprint
on the most recent high-quality responses available. Flag this to the user if it affects
confidence in the style match.

Do **not** summarise this analysis to the user -- hold it internally and apply it in Step 3.

### 1b. Question deconstruction (Shipley)

For each target question, identify:
- **Stated requirements**: what the evaluator explicitly asks for
- **Unstated requirements**: compliance, risk management, cultural fit signals implied by the RFP
- **Evaluation criteria / weightings**: extract from the RFP scoring section if present
- **Hot buttons**: recurring themes or priorities the buyer has signalled across the RFP

### 1c. Win theme alignment

If win themes were provided, map each to the question. If not, prompt once:
> "Do you have any win themes or key messages you want incorporated into this response? (e.g.
> 'lowest risk provider', 'best social value', 'most experienced team') -- if not, I'll infer
> them from the RFP."

If the user declines, infer 2-3 candidate themes from the RFP and state them briefly.

---

## Step 2 -- Draft structure plan

Output a brief structure plan (3-8 bullet points) showing:
- The sections / flow of the response
- Where each win theme will appear
- Which retrieved chunk supports each section (reference the Content Inventory)
- Where `[PLACEHOLDER: description]` will be inserted (topics with no real content found)

Ask: **"Does this structure work, or would you like to adjust it before I write the draft?"**

Wait for confirmation (or a "just go ahead") before proceeding to Step 3.

---

## Step 3 -- Write the first draft

### Retrieval-grounded writing rules

These rules govern how retrieved chunks become draft prose:

1. **Use retrieved chunks as the factual skeleton.** Restructure and reword them to fit the
   question and style -- do not copy wholesale -- but every fact, figure, named example,
   commitment, and metric must come from a retrieved chunk or be marked as a placeholder.

2. **Never invent specifics.** Do not fabricate:
   - Percentages, statistics, or financial figures
   - Named individuals, roles, or team members
   - Client names, project names, or contract values
   - Accreditations, certifications, or awards
   - Dates, timelines, or delivery commitments

   If you don't have a real value from the retrieved content, write `[PLACEHOLDER: e.g. "insert
   apprenticeship completion rate from HR data"]`

3. **Cite your sources inline (draft-internal).** After any paragraph that draws on a specific
   retrieved chunk, add a soft inline tag: `{src: filename, section}` -- this will be stripped
   before the final .docx but helps the user verify provenance during review.

4. **Placeholder discipline.** Every placeholder must:
   - Be specific enough that someone knows exactly what data to find: correct: `[PLACEHOLDER: %
     of contracts delivered on time -- source: PMO dashboard]` not `[PLACEHOLDER: add evidence]`
   - Be visually distinct in the .docx (bold red text)
   - Be counted and listed in the post-draft summary

### Shipley / APMP principles

- **Lead with outcomes, not activities**: open with what the buyer gains from this approach, stated in concrete terms (cost, time, risk reduction) where the retrieved content supports it
- **Ghost the competition**: reference evaluator hot buttons in ways that highlight where competitors fall short, without naming them
- **Prove every claim**: assertion followed by evidence (from retrieved chunk) or placeholder -- never assertion alone
- **Comply then differentiate**: answer the stated requirement first, then add the discriminator
- **Use the buyer's language**: mirror RFP terminology; avoid substituting synonyms that introduce unfamiliar framing

### Win themes

- Reference agreed win themes across all major sections of the response, not only in the opening paragraph
- Each major section should connect to at least one win theme via a specific claim or example, not a generic statement
- Reword win theme language from section to section; repeated verbatim phrases flag as formulaic to evaluators

### Style matching

- Apply the style fingerprint from Step 1a to every section. The fingerprint was built from
  winning or high-scoring responses -- the draft should be indistinguishable in register,
  sentence pattern, and structural convention from those responses.
- Match sentence length, paragraph length, and evidence citation style to the winning
  responses identified in Step 0b, not to lower-scoring or outcome-unknown content.
- Follow the first/third person choice, heading style, and bullet vs prose ratio from
  the winning responses.
- Where winning responses open sections with a data point or named example rather than
  a capability statement, replicate that pattern -- it is a deliberate style choice, not
  incidental.

### Word count discipline

- Target the word/page limit from the RFP
- Priority order if space is tight: compliance first, win themes second, supporting evidence third, additional colour last

---

## Step 4 -- Produce the .docx file

After reading `/mnt/skills/public/docx/SKILL.md`:

- Create a well-formatted Word document containing the draft response
- Include a header with the question number/title
- Use Heading 2 for subheadings within the response
- Mark all placeholders clearly in **bold red**: `[PLACEHOLDER: brief description]`
- Strip the inline `{src: ...}` citation tags from the body text (they were for internal use only)
- Save to `/mnt/user-data/outputs/tender-draft-[question-id].docx`
- Present the file with `present_files`

---

## Step 5 -- Post-draft summary (in chat)

After presenting the file, provide a brief in-chat summary:

```
**Draft complete -- [Question X.X]: [Question title]**
Word count: [X] / [limit]
Win themes covered: [list]
Placeholders: [N] -- these must be filled with real data before submission
  -> [list each placeholder with its description]
Library sources used: [filenames / document titles retrieved in Step 0]
Style benchmark: [filenames of winning/high-scoring responses used for Step 1a fingerprint,
  with win status noted -- e.g. "Q3 Social Value Response, NHS Coventry 2024 (won)"]
Chunks used: [N] retrieved chunks incorporated into the draft
Invented facts: NONE (if any facts were inferred rather than retrieved, list them here)
Key assumptions made: [list any inferences about tone, structure, or content]
```

Then ask: *"Would you like to adjust the structure, tone, or emphasis -- or move on to the
next question?"*

---

## Edge cases

| Situation | Handling |
|---|---|
| User has no Tender Response Library at all | Draft with 100% placeholders for all factual claims; explain that every `[PLACEHOLDER]` represents a risk the user must resolve before submission |
| Library content is from a different sector | Flag the mismatch; use the chunks for style and structure but treat all sector-specific facts as placeholders needing replacement |
| No winning or high-scoring responses in the library | Note this in the post-draft summary under Style benchmark; base the fingerprint on the most recent available responses and flag that the style has not been validated against confirmed wins |
| Multiple questions requested at once | Complete Step 0 retrieval for all questions first, then draft one at a time |
| RFP word limit not found | Ask the user to confirm before drafting |
| Retrieved content contradicts itself (e.g. two different headcount figures) | Surface the conflict to the user and use a placeholder until they confirm the correct figure |
| User wants to iterate on the draft | Treat feedback as a revision instruction; re-apply retrieval rules; regenerate the .docx |
| User explicitly says "just write something, don't use placeholders" | Acknowledge the risk clearly, then proceed -- but flag in the summary that the response contains unverified claims |
