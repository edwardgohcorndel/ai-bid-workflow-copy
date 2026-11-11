---
name: "tone-of-voice"
description: "De-AI a tender draft and rewrite it in Corndel's proven house voice: the sentence structure, word choice, grammar and language of Corndel's successful tender responses and the Tender Response Library. Use whenever a draft tender response, bid section or other bid content needs checking for AI tells or voice drift before review or submission. Trigger on: \"does this sound like AI?\", \"de-AI this\", \"make this sound human\", \"make this sound like us\", \"match our winning bids\", \"clean up the tone\", \"tone pass\", \"humanise this draft\", or any time a first draft is about to go to colour team review. Works with .docx, PDF and pasted text. Sits after tender-first-draft and before colour-team-review in automated-bid-process. Always produces a log of every AI tell and voice-drift fix, plus a rewritten version. Never changes facts, figures, names or proof points, only the wording."
---

# Tone of Voice

Take a tender draft and rewrite it so it reads like Corndel's winning bids. Two jobs, in one pass:

1. **Strip AI tells** — the patterns that make text read as machine-generated.
2. **Match the house voice** — the sentence structure, word choice, grammar and language that
   Corndel's successful tender responses and the Tender Response Library (TRL) actually use.

Removing AI tone without replacing it with Corndel's voice just produces bland text. The benchmark
is not "sounds human"; it is "sounds like the bids we won".

> **Golden rule: change the wording, never the substance.** Every figure, ratio, name, date,
> credential, case study and proof point in the draft survives unchanged. If removing a tell would
> also remove a fact, keep the fact and reword around it. Never invent a replacement statistic or
> example to fill a gap left by deleted puffery.
>
> **The corpus is a style source, not a fact source.** Read the wins and the TRL for *how* Corndel
> writes. Never copy a figure, client name or claim from them into the draft. Content is
> `tender-first-draft`'s job; if the draft is missing evidence, flag it.

This is a **tone and voice pass**, not a content review. It does not check compliance,
completeness or whether the answer is any good. That is the colour team's job.

---

## Step 1 — Gather the draft

The content may arrive as:

- **DOCX** — usually a `tender-draft-*.docx` from `tender-first-draft`. Extract the text.
- **PDF** — read with `pdftotext`; check `pdffonts` first (see the `pdf` skill).
- **Pasted text** — use directly.

If several drafts are present, ask which one, or confirm you should clean all of them in turn.

Also establish, from the draft or the ITT:

- **Buyer and buyer type** — public-sector ITT, private-sector RFP/proposal, or short supplier
  questionnaire. Register differs by type (see Step 2C).
- **The buyer's own terms** — their strategy names, team names, values, and the words the ITT
  uses for roles (e.g. "tutor", "trainee", "provider"). The rewrite mirrors these.
- **Word or page limits** per question.

**Keep the original.** Produce the rewrite alongside it, never overwrite.

---

## Step 2 — Load the house voice

This step is **required**, not optional. Calibrate against real Corndel writing before you touch
the draft.

### 2A. Retrieve the benchmark (Microsoft 365 connector)

Follow the `corndel-bid-content-sources` skill for locations and decoy warnings. In short:

**Successful tender responses** — the style benchmark. Confirmed wins outrank boilerplate.
`Marketing and Sales > Shared Documents > 05. Tenders > 11. Successful tender responses`
`sharepoint_search(query="<buyer type or subject>", folderName="11. Successful tender responses")`
Read the .docx files directly. The `.zip` archives in this folder (including
`Markdown versions/Successful tender responses in markdown.zip`) cannot be read through the
connector; do not report them as read.

**Tender Response Library** — approved boilerplate and house terminology.
`sharepoint_search(query="Tender Response Library", fileType="docx")` → take the result whose
`webUrl` contains `05. Tenders/05. Tender Response Library/` and check `lastModifiedDateTime`.
Ignore per-bid snapshots and personal OneDrive copies.

Pick **two or three wins closest to this draft** (same buyer type first, then same subject), plus
the TRL section(s) covering the same questions. Note which files you used; they go in the log.

**If the connector is unavailable**, say so plainly and fall back to the Voice Profile in 2B. Do
not claim to have read files you did not read.

### 2B. Corndel Voice Profile

Derived from the master TRL (28 Aug 2026 version) and three recent wins in the Successful tender responses folder:
Win A (private-sector RFP), Win B (university ITT) and Win C (supplier questionnaire), sampled
October 2026. Use it to read the retrieved benchmark, and as the fallback when retrieval fails.
Where the live benchmark contradicts this profile, the live benchmark wins.

#### Sentence structure

| # | Pattern | What it looks like in the wins |
|---|---|---|
| S1 | **Answer first.** The opening sentence answers the question directly, naming Corndel as subject. | Win B Q1 opens "Corndel offers nine Levy-aligned Digital, Data and AI apprenticeships…"; Win C answers "Yes, Corndel has delivered to…" |
| S2 | **Credential lead-in clause** for overview or first answers: award or ranking, then Corndel, then the claim. | "As CMI's Training Provider of the Year … Corndel has…" (TRL, Win C, Win A) |
| S3 | **Buyer link in sentence two.** Second sentence ties the answer to the buyer's own strategy, named exactly. | Win B maps levels to the university's named AI strategy; Win C uses the buyer's mission and values by name |
| S4 | **Mechanism, then proof.** Describe the named process or role, then give the figure with its source. | Coach model → "Coach retention is 94%…" |
| S5 | **Short declarative commitments** to close a point. Five to twelve words, no hedge. | "No learner joins a cohort until every requirement is fully met." "No other provider offers this." |
| S6 | **Tail contrasts, used sparingly.** A short ", not X" or "rather than X" clause that contrasts a concrete practice with a weaker one. Roughly one per answer, never as a slogan. | "so support is planned, not reactive"; "embedded as a delivery principle rather than a standalone module" |
| S7 | **Label-colon paragraphs and bullets.** A short bold label, colon, then a full sentence. Win A also uses "Label – description" bullets. | "Tailored delivery:", "Quality at scale:", "Dedicated Support Team:" |
| S8 | **Time-bound specifics** in delivery and risk text. | "within 48 hours", "at least four weeks before cohort start", "within 12 weeks of contract award" |
| S9 | **Tables** for KPIs, multi-year data and risk/mitigation, not prose. | Win B QAR table and mitigation table; TRL risk register |

#### Word choice

- **Corndel's own nouns, capitalised as in the TRL:** Coach (capital C for the Corndel role),
  Account Manager, Client Director, Delivery Director, Learner Success Team, Excellence Team,
  Learner Hub, Skills Radar, Aptem, Power BI, MASR, three-person / tripartite review, RAG,
  Individual Learning Plan (ILP), KSBs, off-the-job (OTJ), End-Point Assessment (EPA), closed /
  open cohort, mobilisation, Imperial masterclasses, Phillips ROI framework.
- **Learners and apprentices**, not "students", "trainees" or "participants" (unless the ITT uses
  that word).
- **Mirror the buyer's terms.** Use their strategy names, team names, values and role words. Where
  the ITT says "tutor", answer in their word and then name the Corndel role ("your tutor — a
  dedicated Corndel Coach").
- **Working verbs:** deliver, co-design, tailor, embed, align, map, contextualise, mobilise,
  track, support, review, escalate.
- **Buyer by name.** Name the buyer exactly as the ITT does. The TRL's "the customer" is a placeholder — it must
  never survive into a submitted draft.
- **Person:** "we/our" and "Corndel" for the provider; "you/your" for the buyer in proposals.
  Formal ITTs lean more on "Corndel" as subject.

#### Grammar and mechanics

- **UK English** throughout: programme, organisation, personalise, contextualise, mobilisation,
  behaviour, centre, licence (noun).
- **Commitments in "will".** "Your Account Manager will run a mobilisation discovery…" Use "can"
  only for genuine options ("we can flex where required"). No "aims to", "seeks to", "may help".
- **Numbers:** one to nine as words in prose timeframes ("two weeks", "five working days"); 10 and
  above as digits ("12 weeks", "48 hours"). Percentages, ratios and money always as digits
  ("94%", "1:42", "£21,300+"). Spell out a number that starts a sentence ("Ninety-two percent…").
- **Figure format:** "13.8 percentage points above the national average" in prose; "pp" only in
  tables. Plus-signs on approximate counts ("500+", "40,000+").
- **Source in brackets after the figure:** "(DfE QAR 2024/25)", "(n=4,806, Corndel Completion
  Survey)", "(2025 impact report with professional services company)".
- **Serial comma:** the wins mostly omit it ("fairness, transparency and accountability"). Default
  to no Oxford comma unless leaving it out creates ambiguity.
- **Headings:** the wins are not uniform (Win B uses Title Case subheads; Win A mostly sentence
  case). Match the ITT's or the template's convention and keep it consistent within the
  submission.

#### Language and positioning

- **Evidence-led confidence.** Superlatives appear only with a figure or source attached:
  "#1 among the 20 largest providers", "the only large provider rated 'Excellent' by both…".
- **Named competitors with figures** where a comparison helps (Win B and TRL compare QAR against
  named providers). Never unnamed digs.
- **Consultative candour.** Corndel will advise against the buyer's stated choice when it has
  grounds, then offer an alternative. Win A: Corndel can deliver Level 6 but "would not
  necessarily recommend" it for Heads of and Directors. Keep this; do not soften it into
  agreement.
- **Reflect the buyer back.** Proposals open by restating what the buyer said they need, in the
  second person ("You've emphasised…", "We understand…", "We recognise…").
- **Partnership, not sales.** Plain, practical, warm. Measured enthusiasm only in closing lines of
  private proposals ("We look forward to…"); none in formal ITT answers.

### 2C. Register by document type

| Type | Example win | Register |
|---|---|---|
| Formal public-sector ITT | Win B | Question-by-question; answer first; headed subsections; tables; "Corndel" as subject; no sign-off. |
| Private-sector RFP / proposal | Win A | Opens with "What we've heard"; second person; recommendations and options; "Why Corndel" summary; next steps. |
| Short supplier questionnaire | Win C | Direct yes/no or one-line answer first, then two or three short supporting paragraphs. |

---

## Step 3 — Detect

Read the draft and flag every instance below. Mark each with its code.

### A. Inflated language

| # | Tell | Handling |
|---|---|---|
| A1 | **AI vocabulary not used in Corndel's wins:** delve, tapestry, realm, embark, testament, pivotal, underscore, spearhead, elevate, intricate, holistic | Always cut or replace with a plain word. |
| A1b | **Words the wins do use, but sparingly:** leverage, robust, seamless, foster, harness, cutting-edge, world-class, transformational, navigate, unlock | Keep only when attached to a specific noun or evidence and used once. Cut when unanchored ("a robust approach") or stacked ("robust, seamless, holistic"). |
| A2 | **Unsourced superlatives:** "best-in-class", "unparalleled", "industry-leading" with no figure | Attach the source already in the draft, or cut. If the claim needs a figure the draft lacks → `[NEEDS FACT: …]`. |
| A3 | **Importance-puffing:** "plays a vital role in", "in today's fast-paced world", "is a cornerstone of" | Cut; lead with the answer (S1). |
| A4 | **Vague attribution:** "experts agree", "studies show", "it is widely recognised" | Name the source if the draft has one; otherwise `[NEEDS FACT: source]`. |

### B. Formulaic structure

| # | Tell | Handling |
|---|---|---|
| B1 | **Reflexive triplets of abstract adjectives** ("innovative, scalable and sustainable") | Keep concrete lists (modules, roles, tools); cut abstract ones to the word that carries meaning. |
| B2 | **Slogan negative parallelism:** "It's not just training — it's transformation", "This isn't about X, it's about Y" | Rewrite as a positive claim. The house tail contrast (S6) is fine once per answer when it contrasts two concrete practices. Flag S6 if used more than twice in one answer. |
| B3 | **False range:** "from day one to graduation", "from individual learners to entire organisations" | Replace with the actual scope, or cut. |
| B4 | **Compulsive summary:** "In summary", "Overall", "Ultimately", "In conclusion" | Delete the signpost. |
| B5 | **Stock transitions:** Furthermore, Moreover, Additionally, "It is important to note that" | Cut or use a plain connector. |
| B6 | **Template scaffolding:** every answer split into "Challenges / Our Approach / Key Benefits" | Restructure to the house order: answer → buyer link → mechanism → proof → commitment. |

### C. Tone and stance

| # | Tell | Handling |
|---|---|---|
| C1 | **Promotional tone:** "we are thrilled / excited / proud to" | Measured and specific. Warmth only in a proposal's closing line. |
| C2 | **Hollow conclusions:** "By partnering with us, you can achieve your goals" | Cut, or replace with a commitment already stated in the draft. |
| C3 | **Soft commitments:** "aims to", "seeks to", "may help to", "can potentially" | "will" where Corndel commits; "can" only for real options. |
| C4 | **Hedging clusters:** "generally", "typically", "often" stacked in one sentence | Commit, or state the real condition as a figure ("approximately 8% of workshops"). |

### D. Mechanics

| # | Tell | Handling |
|---|---|---|
| D1 | **Dash overkill** | Re-punctuate. Dashes are rare in the wins outside label–description bullets and ranges. |
| D2 | **Bold overkill** | Bold for S7 labels and headings only. |
| D3 | **Emoji or decorative symbols** | Remove entirely. |
| D4 | **Inconsistent heading case** | Match the ITT or template; consistent across the submission. |
| D5 | **Mixed curly and straight quotes** | Make consistent. Straight is safer for portals that mangle curly quotes. |
| D6 | **Left-in instructions, placeholders or AI preamble** ("[insert metric]", "Certainly! Here is…", "XX") | Remove; flag missing facts. Never fabricate. |

### V. Voice drift — departs from the house voice

| # | Drift | Fix direction |
|---|---|---|
| V1 | **Answer buried** — opening sentence is context, not the answer | Move the direct answer to sentence one (S1). |
| V2 | **Generic buyer** — "the client", "the customer", "your organisation", or a leftover TRL placeholder | Use the buyer's name and their own strategy/team names (S3). |
| V3 | **Wrong Corndel terms** — "tutor/trainer/mentor" for the Coach role, "students", lowercase "coach", unbranded "our platform" where Aptem is meant | House nouns per 2B; mirror the ITT's term once where it differs. |
| V4 | **Figure without source** in the same sentence or bracket | Attach the source already elsewhere in the draft; otherwise `[NEEDS FACT: source for X]`. |
| V5 | **Figure format off** — "13.8pp" in prose, "two percent", "12" vs "twelve" inconsistency | Apply the number rules in 2B. |
| V6 | **US spelling** | UK English. |
| V7 | **Vague timing** — "promptly", "in a timely manner", "regularly" where a timeframe exists in the draft | Use the stated timeframe (S8). If none exists → `[NEEDS FACT: timeframe]`. |
| V8 | **Lost candour** — a recommendation softened into agreement, or a caveat deleted | Restore the advisory line as written in the draft. |
| V9 | **Register mismatch** — proposal warmth in a formal ITT, or ITT stiffness in a proposal | Adjust to 2C. |
| V10 | **Prose where the wins use a table** — KPIs over years, risk and mitigation | Suggest the table; do not change the figures. |

**Do not flag** ordinary, correct prose just because a phrase *could* be AI. When a sentence is
concrete, specific and already sounds like the benchmark, leave it.

---

## Step 4 — Rewrite

- **Preserve every fact.** Achievement rates, ratios, Ofsted outcomes, named clients, case studies,
  dates, contract values, accreditations: carried through verbatim.
- **Write to the benchmark.** For each rewritten passage, ask: would this sentence sit unnoticed in
  the closest win you retrieved? If not, adjust structure and word choice until it would.
- **Follow the house order** where the draft's order is weaker: answer → buyer link → mechanism →
  proof with source → short commitment.
- **Fewer, plainer words.** The rewrite is usually shorter. Watch word limits; freed space is for
  evidence, which is the colour team's call to fill.
- **Do not restructure the argument or change the meaning.** Reorder sentences within an answer
  for S1; do not move content between answers.
- **Puffery hiding a missing fact** → delete it and insert
  `[NEEDS FACT: what is required and where it comes from]`. Never invent the fact, and never copy
  one from the corpus.
- **Keep required repetition.** Where the ITT forbids cross-referencing, repetition across answers
  is correct.
- **Respect mandated formatting** (font, size, spacing).
- **Do not imitate corpus errors.** The wins contain typos, spacing glitches, leftover
  placeholders and inconsistent figures (for example, different percentage-point gaps quoted for
  the same QAR within one response). Copy the voice, not the mistakes; those belong to
  `tender-proofread`.

---

## Step 5 — Produce the output

**1. Log (in chat)**

```
## Tone of Voice pass: [draft name]

**Voice benchmark:** [win 1], [win 2], TRL ([version date]) | Register: [ITT / proposal / questionnaire]
**AI tells fixed:** [N]  |  **Voice-drift fixes:** [N]  |  **Facts changed:** 0
**Word count:** [before] → [after]  (limit: [X])
**Flags for bid writer:** [N] [NEEDS FACT] / placeholders / contradictions

| # | Code | Original | Rewritten |
|---|---|---|---|
| 1 | A1 | "We leverage a robust, holistic framework to foster…" | "Our framework covers…" |
| 2 | V1 | "In today's sector, quality matters. Corndel has…" | "Corndel offers…" |
| 3 | V3 | "Each student is assigned a tutor…" | "Each learner has a dedicated Coach…" |
| … | | | |
```

Always state **"Facts changed: 0"**. If a fact could not be left untouched, stop and flag it; never
change it silently. If the draft contains two different figures for the same thing, list it under
flags and leave both as written.

If the benchmark files could not be read, say which and that the fallback profile was used.

**2. Rewritten draft (.docx)** — build with the `docx` skill. Name it
`tender-draft-[id]-tone.docx` so it sits beside the original. Match the original's headings,
structure and any ITT-mandated formatting; only the wording changes.

Hand both files to the user, then close with:

> "Tone pass complete — [N] AI tells and [N] voice-drift issues fixed against [benchmark files],
> no facts changed, word count [before] → [after]. [N] items flagged for you to supply. Ready for
> colour team review."

---

## Edge cases

| Situation | Handling |
|---|---|
| Draft already matches the benchmark | Say so: "Reads like our wins — no significant tells. A few minor suggestions below, take or leave." Do not manufacture edits. |
| No close-match win for this buyer type | Use the nearest win plus the TRL; say in the log that the match is approximate. |
| A phrase is on the A1b list but is verbatim approved TRL text | Leave it unless it is stacked with other A1b words; note it in the log. |
| Removing a tell would delete a fact | Keep the fact, reword around it. If impossible, leave it and flag it. |
| Puffery standing in for a missing metric | Delete it, insert `[NEEDS FACT: …]`. Never invent or import the number. |
| Rewrite pushes over a word limit | Should not happen. If it does, report it and cut padding before evidence. |
| Very long document | Offer to work section by section so the log stays reviewable. |
| User wants flags only | Produce the log; skip the .docx. |
| User or ITT specifies a house style that conflicts with the profile | The explicit instruction wins. |
| Left-in "As an AI…", "Certainly! Here is…" or TRL "XX"/"the customer" placeholders | Remove or flag prominently. These must never reach an evaluator. |
| Whole draft reads as AI | Rewrite in full but log representative examples per code. Flag upstream: a wholly AI-sounding draft usually means `tender-first-draft` retrieval was thin. |
| Named learner or individual in the draft | Flag for anonymisation (personal data; possibly special category in health or care settings). |
| Named client referee with contact details | Flag: consent and lawful basis needed before sharing. |

---

## Reference

Content locations and decoy warnings: `corndel-bid-content-sources`
DOCX reading and writing: `docx` | PDF reading: `pdf`
Mechanical errors (typos, placeholders, inconsistent figures): `tender-proofread`
Preceding step: `tender-first-draft` | Following step: `colour-team-review`
Orchestrator: `automated-bid-process`
AI-tell catalogue: Wikipedia, *Signs of AI writing* (WikiProject AI Cleanup), reconciled against
Corndel's corpus so that words and constructions the wins actually use are not stripped on sight.

**Refresh the Voice Profile** (2B) when new wins are filed or the TRL gets a major revision. Re-sample
the closest wins, check each S/V rule still holds, and update the source list and date above.
