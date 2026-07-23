---
name: tone-of-voice
description: "De-AI a tender draft — strip out the writing patterns that make text read as machine-generated and rewrite it so it sounds like a human Corndel bid writer. Use this skill whenever a draft tender response, bid section, or any written content needs to be checked and rewritten for AI tells before review or submission. Trigger on: \"does this sound like AI?\", \"de-AI this\", \"make this sound human\", \"clean up the tone\", \"check the tone of voice\", \"strip the AI tells\", \"rewrite this so it doesn't sound like ChatGPT\", \"tone pass\", \"humanise this draft\", or any time a first draft has been produced and is about to go to colour team review. Works with Word (.docx), PDF, and pasted text. Sits after tender-first-draft and before colour-team-review in the automated-bid-process workflow. Always produces a marked-up list of every AI tell found, plus a rewritten version. Do not change facts, figures, names, or proof points — only the wording."
---

# Tone of Voice

Take a tender draft and rewrite the parts that read as AI-generated so the response
sounds like it was written by a human Corndel bid writer. Evaluators read dozens of
bids; copy that pattern-matches to ChatGPT undermines credibility and can read as
low-effort. This skill finds the tells, then rewrites — it does not score, review, or
restructure the argument.

> **Golden rule: change the wording, never the substance. Every figure, ratio, name,
> date, credential, case study, and proof point must survive the rewrite unchanged.
> If removing an AI tell would also remove a fact, keep the fact and reword around it.
> Never invent a replacement statistic or example to fill a gap left by deleted puffery.**

This skill is a **tone pass**, not a content review. It runs *after* the first draft
exists and *before* colour team review — so reviewers see human-sounding prose, not
AI boilerplate. It does not check compliance, completeness, or whether the answer is
any good — that is the colour team's job.

---

## Step 1 — Gather the draft

Locate the content to clean. It may arrive as:

- **DOCX** → `extract-text /mnt/user-data/uploads/<file>.docx` (the usual case — a
  `tender-draft-*.docx` from the tender-first-draft skill)
- **PDF** → read with `pdftotext` (check `pdffonts` first — see `/mnt/skills/public/pdf-reading/SKILL.md`)
- **Pasted text** → use directly from context

If multiple drafts are present, ask which one (or confirm you should clean all of them
in turn). Do not start rewriting until you know which text is the target.

**Keep the original.** You will produce a rewritten version alongside it, not overwrite
it — the bid writer needs to see what changed.

---

## Step 2 — Detect the AI tells

Read the draft and flag every instance of the patterns below. These are the recurring
signs of AI writing catalogued by Wikipedia's *Signs of AI writing* project
(en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and widely corroborated. None of
these is *proof* of AI authorship — humans write this way too — but in a tender they
read as generic, inflated, or machine-made, and should go.

Work through the draft against this checklist. Mark each hit with the pattern number.

### A. Inflated language and puffery

| # | Tell | Example | Why it fails in a bid |
|---|---|---|---|
| A1 | **AI vocabulary** — over-used LLM words | delve, tapestry, intricate, pivotal, underscore, landscape, foster, testament, leverage, robust, seamless, holistic, navigate, realm, embark, harness, unlock, elevate, spearhead | Reads as filler; says nothing concrete |
| A2 | **Generic/exaggerated descriptors** | "cutting-edge", "world-class", "state-of-the-art", "best-in-class", "unparalleled", "transformative" | Unsubstantiated superlatives lose marks; evaluators want evidence, not adjectives |
| A3 | **Importance-puffing** — inflating the subject's significance | "plays a vital role in", "stands as a", "is a critical cornerstone of", "in today's fast-paced world" | Padding that delays the actual answer |
| A4 | **Editorialising / vague attribution** | "it is widely regarded", "experts agree", "studies show", "some argue" | Unsourced claims; in a bid every claim must be evidenced |

### B. Formulaic structure and phrasing

| # | Tell | Example | Fix direction |
|---|---|---|---|
| B1 | **Rule of three** — reflexive triplets | "innovative, scalable, and sustainable"; "we plan, deliver, and evaluate" | Keep only the words that carry meaning; cut the rhythmic third |
| B2 | **Negative parallelism** | "It's not just training — it's transformation"; "This isn't about X, it's about Y" | State the positive claim directly |
| B3 | **False range** | "from individual learners to entire organisations", "from day one to graduation" | Replace with the actual scope, or cut |
| B4 | **Compulsive summary** | sentences opening "In summary", "Overall", "In conclusion", "Ultimately" | Delete the signpost; let the point stand |
| B5 | **Overused transitions** | "Furthermore", "Moreover", "Additionally", "It is important to note that", "It is worth noting" | Cut or replace with a plain connector |
| B6 | **Section-template phrasing** | rigid "Challenges / Our Approach / Key Benefits / Future Prospects" scaffolding, or every paragraph opening the same way | Vary openings; merge or rename forced sections |

### C. Tone and stance

| # | Tell | Example | Fix direction |
|---|---|---|---|
| C1 | **Promotional / marketing tone** | brochure-speak, breathless enthusiasm, "we are thrilled/excited/proud to" | Measured, confident, specific |
| C2 | **Hollow conclusions** | "By partnering with us, you can achieve your goals" — restating with no new information | Cut, or replace with a concrete commitment |
| C3 | **Vague hedging** | "may help to", "can potentially", "aims to support" where Corndel actually commits | Use definite commitments where the bid can stand behind them |

### D. Formatting and mechanics

| # | Tell | Example | Fix direction |
|---|---|---|---|
| D1 | **Em-dash overkill** | punchy em-dashes used where a comma, colon, or full stop belongs | Re-punctuate; keep em-dashes only where genuinely needed |
| D2 | **Bold overkill** | every key term **bolded** like a textbook | Keep bold for genuine emphasis/headings only |
| D3 | **Emoji / decorative symbols** | ✅, 🚀, ✨ in headings or bullets | Remove entirely — never appropriate in a tender |
| D4 | **Title Case In Headings** where sentence case is the house style | "Our Approach To Delivery" | Match house style (sentence case) |
| D5 | **Curly quotes / inconsistent punctuation** mixed with straight | mixed " " and " " | Make consistent with the rest of the submission |
| D6 | **Left-in instructions / placeholders** | "[insert metric here]", "As an AI…", "Certainly! Here is…" | Remove; flag any missing fact to the bid writer, do not fabricate |

**Do not flag** ordinary, correct prose just because a phrase *could* be AI. The test is
whether the wording is inflated, generic, formulaic, or mechanical — not whether a machine
*could* have produced a perfectly good sentence. When a sentence is already concrete,
specific, and human, leave it alone.

---

## Step 3 — Rewrite

Rewrite each flagged passage. Principles:

- **Preserve every fact.** Numbers, names, ratios, the 75% QAR, the 1:42 coach ratio,
  Ofsted Outstanding, case studies, dates — all carried through verbatim. If a tell is
  load-bearing (e.g. a "from X to Y" range that states real scope), reword without
  losing the scope.
- **Say the same thing in fewer, plainer words.** Most AI tells are padding; the rewrite
  is usually shorter.
- **Keep Corndel's house voice** — measured, evidence-led, specific, confident without
  hyperbole. Match the tone of the strongest past responses in the Tender Response Library
  if available (see below).
- **Do not restructure the argument or change the meaning.** If a paragraph makes a weak
  point, that is for the colour team — your job is to make it *sound* human, not to make
  it *say* something different.
- **Where a tell hides a missing fact** (e.g. puffery standing in for a real metric),
  delete the puffery and insert a clear `[NEEDS FACT: ...]` flag for the bid writer.
  Never invent the fact.

### Optional grounding — house voice

If a Tender Response Library snapshot is available, skim a high-scoring past response to
calibrate the target voice before rewriting. Try the local snapshot first:

`tender-response-library-latest.md` (refreshed weekly in the local outputs folder), or
fall back to the project file `corndel-tender-response-library_in_markdown.md`.

This is optional — the rewrite rules above stand on their own — but matching a real
winning response is the best guard against swapping AI tone for bland tone.

---

## Step 4 — Produce the output

Deliver two things.

**1. Tells log (in chat)** — a table of what was found and changed, so the bid writer can
see and approve every edit:

```
## Tone of Voice pass: [draft name]

**Tells found:** [N]  |  **Passages rewritten:** [N]  |  **Facts changed:** 0
**Flags for bid writer:** [N] [NEEDS FACT] / left-in placeholders

| # | Pattern | Original | Rewritten |
|---|---|---|---|
| 1 | A1 (AI vocab) | "We leverage a robust, holistic framework to foster…" | "Our framework covers…" |
| 2 | B2 (neg. parallelism) | "It's not just training — it's transformation." | "[concrete claim]" |
| … | | | |
```

Always state **"Facts changed: 0"** explicitly — it is the assurance that matters most.
If you could not avoid touching a fact (e.g. the original fact was itself inside a
fabricated-looking claim), do **not** change it silently; stop and flag it to the user.

**2. Rewritten draft (.docx)** — produce a clean rewritten Word file using the docx skill
(`/mnt/skills/public/docx/SKILL.md`). Name it `tender-draft-[id]-tone.docx` so it sits
next to the original without overwriting it. Match the original's headings and structure;
only the wording changes.

Then present both via `present_files` and close with:

> "Tone pass complete — [N] AI tells removed, no facts changed. [N] items flagged for you
> to supply a real figure. Ready for colour team review."

---

## Edge cases

| Situation | Handling |
|---|---|
| Draft is already clean | Say so plainly: "No significant AI tells — this reads as human-written. A few minor suggestions below, take or leave." Don't manufacture edits to look busy. |
| Removing a tell would delete a fact | Keep the fact, reword around it. If impossible, leave it and flag to the user. |
| Puffery is standing in for a missing metric | Delete the puffery, insert `[NEEDS FACT: ...]`. Never invent the number. |
| User pastes a huge document | Offer to do it section by section so the tells log stays reviewable. |
| User wants tells flagged but NOT rewritten | Produce the tells log only; skip the .docx. |
| Heavy em-dash / bold use is actually house style | Confirm with the user before stripping — house style overrides the generic rule. |
| Left-in "As an AI…" or "Certainly! Here is…" text | Remove immediately and flag prominently — this must never reach an evaluator. |
| Whole draft reads as AI throughout | Rewrite in full, but still log representative examples per pattern rather than every single instance — keep the log usable. |

---

## Reference

For DOCX reading/writing: `/mnt/skills/public/docx/SKILL.md`
For PDF reading: `/mnt/skills/public/pdf-reading/SKILL.md`
Upstream pattern source: Wikipedia, *Signs of AI writing* (WikiProject AI Cleanup)
Preceding workflow step: `/mnt/skills/user/tender-first-draft/SKILL.md`
Following workflow step: `/mnt/skills/user/colour-team-review/SKILL.md`
Orchestrator: `/mnt/skills/user/automated-bid-process/SKILL.md`
