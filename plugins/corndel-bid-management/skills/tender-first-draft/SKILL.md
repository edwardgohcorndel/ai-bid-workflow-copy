---
name: "tender-first-draft"
description: "Generate a first-draft tender response to a specific question or lot from an RFP/ITT document. Use this skill whenever the user wants to write, draft, or respond to a tender question, bid section, or procurement requirement, including when they just say \"help me answer this question\" and there's an RFP or tender context present. The skill retrieves verbatim content chunks from Corndel's Tender Response Library and the Successful Tender Responses folder on SharePoint to ground every claim in real evidence, mirrors the house style, applies Shipley/APMP best practices, and incorporates win themes and discriminators. Always produces a downloadable .docx file. Trigger on phrases like: \"draft a response\", \"write this section\", \"answer this tender question\", \"help me respond to this ITT\", \"first draft for question X\", or any time a tender question and example content are both present. Do not hallucinate."
---

# Tender First-Draft Generation Skill

Generates a bid-ready first draft for a specific tender question or lot response.
Output is always a downloadable Word (.docx) file.

**Core principle: every factual claim in the draft must be traceable to a retrieved chunk of
real content from the Tender Response Library or a previous Corndel bid response. If no real
content exists to support a claim, insert a `[PLACEHOLDER: description]` rather than inventing
facts.**

---

## Canonical content sources (SharePoint)

These two locations are the authoritative sources. Access them with the **Microsoft 365
connector** (`sharepoint_search`, `sharepoint_folder_search`, then `read_resource` on the
returned URI). Do not rely on local snapshot files — they go stale and their paths change
between sessions.

### 1. Tender Response Library — approved boilerplate and reusable content

**Link:**
`https://corndel.sharepoint.com/:w:/r/Marketing%20and%20Sales/_layouts/15/Doc.aspx?sourcedoc=%7BA529D225-6194-4BFF-BCD0-D3531A86E836%7D&file=Tender%20Response%20Library.docx&nav=eyJjIjoxOTg4MDk4NzQ4fQ&action=default&mobileredirect=true`

**Resolved path:**
`Marketing and Sales > Shared Documents > 05. Tenders > 05. Tender Response Library > Tender Response Library.docx`

**How to retrieve it:**
```
sharepoint_search(query="Tender Response Library", fileType="docx")
```
Take the result whose `webUrl` contains `05. Tenders/05. Tender Response Library/` — that is the
canonical master. Then `read_resource` on its `uri`.

**Beware of decoys.** Searching this title returns many stale copies: snapshots inside individual
bid folders (`NHS Tenders/...`, `Ministry of Defence/...`), and personal OneDrive copies under
`corndel-my.sharepoint.com/personal/...`. Never draft from these. Always confirm the
`05. Tender Response Library` path and check `lastModifiedDateTime` is recent.

**Known structure of the library** — use these headings to target retrieval:
- Common bid questions
- Executive summary / company overview; Proposed solution; Awards
- Curriculum content by standard — Leadership and Management, Data, AI
- Added value and innovation; value-added services; use of technology

### 2. Successful tender responses — confirmed wins, the style benchmark

**Link:**
`https://corndel.sharepoint.com/Marketing%20and%20Sales/Shared%20Documents/Forms/AllItems.aspx?id=%2FMarketing%20and%20Sales%2FShared%20Documents%2F05%2E%20Tenders%2F11%2E%20Successful%20tender%20responses&viewid=b311671f%2D62cf%2D490c%2Dbf2c%2De30a3e389590`

**Resolved path:**
`Marketing and Sales > Shared Documents > 05. Tenders > 11. Successful tender responses`

**How to retrieve it:**
```
sharepoint_folder_search(name="Successful tender responses")
```
Then `read_resource` on the folder `uri` to list contents. The folder contains a
**`Markdown versions`** subfolder holding `Successful tender responses in markdown.zip` — prefer
the markdown versions for retrieval where available, as they parse cleanly and are faster to
search than .docx.

**Everything in this folder is a confirmed win.** These documents — and only these — set the
style fingerprint in Step 1a.

### 3. Wider tender archive (context, not style benchmark)

`Marketing and Sales > Shared Documents > 05. Tenders` also holds per-client folders including
an `NHS Tenders` subfolder. Useful for sector-specific precedent, but outcomes are mixed —
treat as content source only, never as the style benchmark. Search by client or subject:
```
sharepoint_search(query="<client name> <subject>", fileType="docx")
```

---

## Before you write anything: read the DOCX skill

**Mandatory first step:** Read the `docx` skill's SKILL.md before generating any file.
It contains the exact Python/library approach required for .docx creation in this environment.

---

## Inputs required

| Input | How it's provided |
|---|---|
| **RFP / ITT document** | Uploaded file or pasted text |
| **Target question(s)** | Identified by the user (e.g. "Question 3.2", "Lot 1 - Social Value") |
| **Tender Response Library and past wins** | Retrieved from SharePoint per the section above — **mandatory**. Only ask the user to upload if the connector is unavailable. |
| **Word / page limit** | Stated in the RFP, or confirmed by the user |
| **Win themes** | Optional but strongly encouraged — ask if not provided |

Do not ask the user for the library location. It is defined above. Retrieve it yourself.

---

## STEP 0 — Mandatory retrieval (do this before any drafting)

Non-negotiable. Do not write a single sentence of the draft until you have retrieved real
content chunks. Ungrounded AI text produces fluent but factually hollow responses that fail
evaluators — and where the response document becomes a contract schedule, invented content
becomes a contractual obligation.

### 0a. Identify what to retrieve

From the target question, extract the 3–5 key topics the response must address. Examples:
- Social value question: past social value responses, community impact data, named partnerships,
  apprenticeship numbers, local spend percentages
- Methodology question: past methodology sections, named tools and systems, process descriptions,
  team structures, delivery timelines
- Curriculum question: the library's "Curriculum content by standard" section for the relevant
  family (Leadership and Management, Data, AI), plus any past bid covering the same standard
  reference number

### 0b. Retrieve from SharePoint

Work in this order:

1. **Successful tender responses folder first.** `sharepoint_folder_search(name="Successful
   tender responses")`, read the folder, and prefer the `Markdown versions` subfolder. These are
   confirmed wins — they carry the most weight for both content and style.
2. **Tender Response Library second.** Retrieve the canonical master and pull the sections
   matching your Step 0a topics.
3. **Sector or client precedent third.** Search `05. Tenders` for close matches — same standard,
   same sector, same buyer type. A response to a near-identical requirement is worth more than
   generic boilerplate.

From each document, extract verbatim **content chunks** — specific paragraphs, sentences or data
points directly relevant to the current question. Log each with its source filename, section
reference, and win status.

**If the connector is unavailable:**
- Ask the user to paste or upload at least one relevant past response or approved content block
- Be explicit that this is required: *"To avoid making up facts, I need real content from the
  Tender Response Library before I can draft. I can't reach SharePoint right now — can you paste
  a past response on a similar topic, or upload a document from the library?"*
- If the user accepts that no library content is available, proceed — but every factual claim
  must be marked `[PLACEHOLDER: description]` rather than invented

### 0c. Build the Content Inventory

Before drafting, produce a brief **Content Inventory** (in chat, not in the .docx):

```
CONTENT INVENTORY
---------------------------------------------------------
Source: [filename / document title]  (win status: won / unknown)
Location: [SharePoint path + section or heading reference]
Chunk: "[verbatim extract — up to ~100 words]"
Relevance: [which part of the response this supports]

Source: ...
---------------------------------------------------------
Total chunks retrieved: [N]
Confirmed-win sources: [N]
Gaps identified (no source content found): [list topics needing placeholders]
```

Ask: **"Here's what I've retrieved. Does this look like the right content to draw on, or should
I search for anything else before I start drafting?"**

Wait for confirmation before proceeding.

---

## Step 1 — Analyse the inputs

### 1a. Style fingerprint (from confirmed wins only)

Build the fingerprint from documents in `11. Successful tender responses`. Where none is
relevant, fall back to the most recent high-quality response and say so. Losing or unscored bids
must not set the style benchmark.

Extract:
- **Tone**: formal/semi-formal, first/third person, active/passive ratio
- **Sentence structure**: typical length, bullets vs prose, paragraph length. Note specifically
  whether winning responses use short declarative sentences or longer evidence-led ones
- **Opening conventions**: how winning responses begin each section — capability statement,
  direct answer, named example, or data point. Note which dominates
- **Vocabulary register**: technical depth, acronym usage, sector language
- **Structural patterns**: how sections open and close, header and subheading use
- **Evidence style**: how data, case studies and named individuals are cited
- **Approved terminology**: recurring formulations Corndel uses about itself and its standard
  commitment phrases — reuse these verbatim

Hold this internally. Do not summarise it to the user; apply it in Step 3.

### 1b. Question deconstruction (Shipley)

For each target question identify:
- **Stated requirements** — what the evaluator explicitly asks for, including every named
  sub-requirement in bullet lists ("your response should include, but not be limited to...")
- **Unstated requirements** — compliance, risk management and cultural fit signals implied by
  the RFP and any accompanying specification
- **Evaluation criteria and weightings** — from the RFP scoring section
- **Hot buttons** — recurring themes the buyer has signalled across the whole pack

Read the specification, not just the response form. Most scoreable detail hides there.

### 1c. Win theme alignment

If win themes were provided, map each to the question. If not, prompt once:
> "Do you have win themes or key messages you want incorporated? If not, I'll infer them from
> the RFP."

If the user declines, infer 2–3 candidate themes and state them briefly.

---

## Step 2 — Draft structure plan

Output a brief structure plan (3–8 bullets) showing:
- The sections and flow of the response
- Where each win theme appears
- Which retrieved chunk supports each section (reference the Content Inventory)
- Where `[PLACEHOLDER: description]` will be inserted

Ask: **"Does this structure work, or would you like to adjust it before I write the draft?"**

Wait for confirmation (or a "just go ahead").

---

## Step 3 — Write the first draft

### Retrieval-grounded writing rules

1. **Retrieved chunks are the factual skeleton.** Restructure and reword to fit the question and
   style — do not copy wholesale — but every fact, figure, named example, commitment and metric
   must come from a retrieved chunk or be marked as a placeholder.

2. **Never invent specifics.** Do not fabricate percentages, statistics, financial figures, named
   individuals, roles, client names, project names, contract values, accreditations, awards,
   dates, timelines or delivery commitments. If you don't have a real value, write
   `[PLACEHOLDER: e.g. "insert apprenticeship completion rate — source: MI dashboard"]`.

3. **Cite sources inline (draft-internal).** After any paragraph drawing on a specific chunk,
   add `{src: filename, section}`. Strip these before the final .docx.

4. **Placeholder discipline.** Every placeholder must be specific enough that someone knows
   exactly what to find — `[PLACEHOLDER: % of contracts delivered on time — source: PMO
   dashboard]`, not `[PLACEHOLDER: add evidence]`. Render in bold red, and count them in the
   post-draft summary.

### Shipley / APMP principles

- **Lead with outcomes, not activities** — open with what the buyer gains, in concrete terms
- **Ghost the competition** — address evaluator hot buttons in ways that highlight where rivals
  fall short, without naming them
- **Prove every claim** — assertion followed by evidence or placeholder, never assertion alone
- **Comply then differentiate** — answer the stated requirement first, then add the discriminator
- **Use the buyer's language** — mirror RFP terminology exactly; do not substitute synonyms
- **Answer every named sub-requirement explicitly.** Where a question lists elements, structure
  the answer so an evaluator can tick each one off. Do not bury them in prose.

### Standalone answers

Many ITTs prohibit cross-referencing between answers and warn that evaluators differ per
question. Where that applies, each answer must be self-sufficient even where that means
deliberate repetition across the submission. Check the instructions to bidders before drafting.

### Win themes

- Reference agreed win themes across all major sections, not only the opening
- Each major section should connect to a win theme via a specific claim or example
- Reword theme language section to section; repeated verbatim phrases read as formulaic

### Style matching

Apply the Step 1a fingerprint throughout. The draft should be indistinguishable in register,
sentence pattern and structural convention from the confirmed wins. Match evidence citation
style to the winning responses, not to outcome-unknown content. Where wins open sections with a
data point or named example rather than a capability statement, replicate that — it is a
deliberate choice, not incidental.

### Word count discipline

Target the RFP limit. Note whether words inside diagrams and images count — many ITTs say they
do. Priority order if space is tight: compliance first, win themes second, supporting evidence
third, additional colour last.

---

## Step 4 — Produce the .docx file

After reading the `docx` skill:

- Create a well-formatted Word document containing the draft response
- Header with the question number and title
- Heading 2 for subheadings
- All placeholders in **bold red**: `[PLACEHOLDER: brief description]`
- Strip the inline `{src: ...}` tags from the body
- Match any formatting the ITT mandates (font, size, line spacing)
- Save as `tender-draft-[question-id].docx` in the outputs folder
- Present the file with `present_files`

---

## Step 5 — Post-draft summary (in chat)

```
**Draft complete — [Question X.X]: [Question title]**
Word count: [X] / [limit]
Named sub-requirements addressed: [N of N]
Win themes covered: [list]
Placeholders: [N] — must be filled with real data before submission
  -> [list each placeholder with its description]
Library sources used: [filenames with SharePoint locations]
Style benchmark: [confirmed-win filenames used for the Step 1a fingerprint, e.g. "Q3 Social
  Value Response, [Buyer] 2024 (won)"]
Chunks used: [N]
Invented facts: NONE (if any facts were inferred rather than retrieved, list them here)
Key assumptions made: [list]
```

Then ask: *"Would you like to adjust the structure, tone or emphasis — or move on to the next
question?"*

---

## Edge cases

| Situation | Handling |
|---|---|
| Microsoft 365 connector unavailable | Say so plainly, ask for uploads, and do not silently substitute invented content. If the user proceeds without content, every factual claim becomes a placeholder. |
| Search returns multiple copies of the Tender Response Library | Use only the copy at `05. Tenders > 05. Tender Response Library`. Ignore per-bid snapshots and personal OneDrive copies. Check the modified date. |
| Library content is from a different sector | Flag the mismatch. Use chunks for style and structure but treat all sector-specific facts as placeholders. |
| No confirmed win covers this topic | Note it in the post-draft summary under Style benchmark; base the fingerprint on the most recent available response and flag that the style is unvalidated. |
| Multiple questions requested at once | Complete Step 0 retrieval for all questions first, then draft one at a time. Never draft several simultaneously. |
| RFP word limit not found | Ask the user to confirm before drafting. |
| Retrieved content contradicts itself (e.g. two different headcount figures) | Surface the conflict and use a placeholder until the user confirms the correct figure. Do not silently pick one. |
| Retrieved content is out of date (e.g. an achievement rate from three years ago) | Use it but flag the vintage in the summary and recommend verification. Stale figures in a contract schedule are a liability. |
| The response document becomes a contract schedule | Say so explicitly in the summary. Every claim becomes a contractual obligation, which raises the bar on placeholder discipline. |
| User wants to iterate | Treat feedback as a revision instruction, re-apply retrieval rules, regenerate the .docx. |
| User says "just write something, don't use placeholders" | Acknowledge the risk clearly, then proceed — but flag in the summary that the response contains unverified claims, and list them. |
| Content involves personal data (learner case studies, named referees, staff CVs) | Anonymise case studies. Flag that referee and staff personal data needs consent and a lawful basis under UK GDPR before it goes to a buyer. |

