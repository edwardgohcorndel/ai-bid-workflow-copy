---
name: rfp-scorer
description: "Score a proposal draft against the evaluation criteria in an RFP (Request for Proposal). Use this skill whenever a user wants to evaluate, review, or score a bid, proposal, tender, or draft response against a specification, RFP, ITT, or similar procurement document. Trigger on phrases like: \"score my draft\", \"check this against the RFP\", \"how does our proposal stack up\", \"evaluate our bid\", \"review this tender response\", or any time both an RFP/specification and a draft response are present. Works with PDF, Word (.docx), and pasted text. Always produces a scored table using the RFP's own criteria and scale, a prioritised gap/improvement list, AND a Corndel Risk Radar flagging known recurring weaknesses from past lost bids."
---

# RFP Scorer

Score a proposal draft against an RFP's own evaluation criteria. Produces:
1. A **scored table** — one row per criterion, using the RFP's own scoring scale and rationale
2. A **prioritised gap list** — ranked actions the draft writer should address
3. A **Corndel Risk Radar** — flags known recurring weaknesses from past lost bids, even where the RFP does not make them explicit criteria

---

## Step 1 — Identify what you have

Check the conversation for:
- The **RFP** (or ITT / specification / scoring guide) — source of criteria and scale
- The **draft proposal** (or bid / tender response) — what you are scoring

Both are required. If either is missing, ask the user to upload or paste it before proceeding.

Files may arrive as:
- **PDF** → read with `pdftotext` (check `pdffonts` first; if no fonts, use OCR path — see `/mnt/skills/public/pdf-reading/SKILL.md`)
- **DOCX** → read with `extract-text`
- **Pasted text** → already in context; use directly

```bash
# PDF example
pdffonts /mnt/user-data/uploads/rfp.pdf
pdftotext /mnt/user-data/uploads/rfp.pdf -

# DOCX example
extract-text /mnt/user-data/uploads/draft.docx
```

Read both documents fully before proceeding.

---

## Step 2 — Extract the scoring framework from the RFP

Carefully read the RFP and extract:

1. **Evaluation criteria** — every named criterion the evaluator will score
2. **Scoring scale** — the exact scale used (e.g. 0–10, 1–5, Pass/Fail, % weighting bands)
3. **Any descriptors** — what each score level means (e.g. "5 = Fully meets requirement")
4. **Any mandatory/threshold criteria** — items that must pass regardless of score

If the RFP does not state a scoring scale, fall back to 1–5 and note this clearly.

Document the extracted framework mentally before scoring — do not start scoring until you have a clear list of all criteria.

---

## Step 3 — Score the draft against each criterion

For **each criterion**:

1. Locate the relevant section(s) in the draft
2. Judge how well the draft addresses it against the RFP's own descriptors
3. Assign a score on the RFP's scale
4. Write a concise rationale (2–4 sentences): what the draft does well, what is missing or weak

Be rigorous and honest. A draft that gestures at a topic without concrete evidence should score lower than one with specific examples, data, or commitments.

---

## Step 4 — Produce the scored table

Output a markdown table with these columns:

| Criterion | Max Score | Draft Score | Rationale |
|-----------|-----------|-------------|-----------|

- **Criterion** — exact name from the RFP
- **Max Score** — the top of the scale (e.g. 10, 5, Pass)
- **Draft Score** — your assessed score
- **Rationale** — what the draft does and does not do for this criterion

After the table, add a summary line:

> **Overall: X / Y criteria fully met. [Brief one-sentence verdict.]**

Do **not** calculate a weighted total unless the user asks.

---

## Step 5 — Produce the prioritised gap list

After the table, add a section:

### Priority Improvements

List every gap or weakness identified during scoring, ranked by impact on the overall evaluation (highest-scoring criteria with the largest shortfall first). For each item:

- **Criterion affected** — which criterion this relates to
- **Current weakness** — what is missing or underserved in the draft
- **Recommended action** — a specific, actionable fix (e.g. "Add a case study showing X", "Include a named project manager with relevant credentials", "Quantify cost savings in section 3")

Format as a numbered list, most critical first.

---

## Step 6 — Corndel Risk Radar

After the gap list, add a section:

### ⚠ Corndel Risk Radar

Check the draft against **seven recurring weaknesses** drawn from Corndel's past lost bids. For each, state whether the draft **addresses it well**, **partially addresses it**, or **does not address it**, with a one-sentence note.

These checks apply regardless of whether the RFP explicitly scores them — evaluators frequently penalise these gaps even when they are embedded in broader criteria.

| Risk | Status | Note |
|------|--------|------|
| **1. Partnership mechanics not evidenced** | ✅ / ⚠️ Partial / ❌ Missing | Does the draft explain *how* partnerships (e.g. Imperial College, EPAOs, specialist providers) actually work in delivery — not just that they exist? HMRC and MOD evaluators penalised "name-drop only" references. |
| **2. SLAs and KPIs without named owners** | ✅ / ⚠️ Partial / ❌ Missing | Are commitments (marking turnaround, response times, escalation) expressed as measurable thresholds with named roles responsible? Cabinet Office PP5 and DWP scored Corndel down for absent SLA specifics. |
| **3. Teaching qualifications not evidenced for delivery staff** | ✅ / ⚠️ Partial / ❌ Missing | Does the draft confirm that tutors/coaches hold (or are working towards) Level 5+ teaching qualifications — not just occupational competency? MFT scored this 1/4 (significantly fails). |
| **4. Functional skills coverage insufficient** | ✅ / ⚠️ Partial / ❌ Missing | Is there a clear plan for maths/English support, tutor assignment timelines, and how readiness for functional skills testing is assessed? MFT scored this 1/4; FCA flagged a gap too. |
| **5. Standards or geographic scope gaps** | ✅ / ⚠️ Partial / ❌ Missing | Does the draft address all standards and geographies the buyer requires — including devolved nations (SCQF/Wales), lower-level standards, or adjacent programmes? BT lost all three RFIs partly on this. |
| **6. Social value lacks measurable KPIs** | ✅ / ⚠️ Partial / ❌ Missing | Are social value commitments quantified with KPIs, timelines, and a named action plan — not just described in principle? MOD DA4 and HMRC BA3/DP3 both flagged this. |
| **7. Retention/leaver rates not addressed** | ✅ / ⚠️ Partial / ❌ Missing | Does the draft acknowledge QAR retention data, explain leaver rates, and show an improvement trajectory? MOD DA4 scored this 30% — the lowest single criterion. |

After the table, add a one-line summary:

> **Risk Radar: [X/7 risks flagged. Highest priority: [risk name(s)].]**

---

## Output format

````
## RFP Score: [Document/Bid Title if identifiable]

| Criterion | Max | Score | Rationale |
|-----------|-----|-------|-----------|
| ...       | ... | ...   | ...       |

**Overall: X / Y criteria fully met. [Verdict sentence.]**

---

### Priority Improvements

1. **[Criterion]** — [Weakness] → [Action]
2. ...

---

### ⚠ Corndel Risk Radar

| Risk | Status | Note |
|------|--------|------|
| 1. Partnership mechanics not evidenced | ... | ... |
| 2. SLAs and KPIs without named owners | ... | ... |
| 3. Teaching qualifications not evidenced | ... | ... |
| 4. Functional skills coverage insufficient | ... | ... |
| 5. Standards or geographic scope gaps | ... | ... |
| 6. Social value lacks measurable KPIs | ... | ... |
| 7. Retention/leaver rates not addressed | ... | ... |

**Risk Radar: [X/7 risks flagged. Highest priority: ...]**
````

---

## Edge cases

- **Criteria buried in prose** — RFPs sometimes embed criteria in narrative sections, not just scoring tables. Read the full RFP; flag any criteria you inferred rather than found explicitly.
- **Pass/Fail items** — treat these as a separate block above the scored table. A failed mandatory item is a disqualifying finding; flag it prominently.
- **Missing sections in the draft** — if the draft does not address a criterion at all, score it 0 (or Fail) and note "Not addressed" in the rationale.
- **Conflicting signals** — if the draft partially addresses a criterion in multiple places inconsistently, score on the weakest substantive claim and note the inconsistency.
- **Unclear RFP criteria** — if a criterion is ambiguous, state your interpretation before scoring.
- **Risk Radar vs RFP gaps** — if a Risk Radar item is already captured in the Priority Improvements list, cross-reference rather than repeating the full recommendation. The Risk Radar is a completeness check, not a duplicate.

---

## Reference

For PDF reading strategies (scanned docs, OCR, tables): `/mnt/skills/public/pdf-reading/SKILL.md`
For DOCX reading: `/mnt/skills/public/file-reading/SKILL.md`
