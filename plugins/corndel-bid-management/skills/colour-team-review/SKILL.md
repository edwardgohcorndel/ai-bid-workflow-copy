---
name: colour-team-review
description: >
  Run structured colour team reviews on a tender proposal or bid response,
  following the Blue–Pink–Red–Green–Gold–White review framework. Use this
  skill whenever a user wants to review, evaluate, quality-check, or improve
  a proposal or bid at any stage of development. Trigger on phrases like:
  "blue team review", "pink team", "red team review", "green team", "gold
  team", "white team", "colour team", "color team", "review my proposal",
  "review my bid", "check my draft", "is my proposal ready?", "proposal
  review", or any time a bid or tender response is present and the user
  wants structured feedback. Works with PDF, Word (.docx), and pasted text.
  Each review can be run individually by colour or as a full sequence.
  Always names the review stage clearly and produces specific, actionable
  recommendations.
---

# Colour Team Review

Run one or more structured colour team reviews on a tender proposal or bid
response at any stage of development.

Six review lenses — run the right one for where the proposal currently sits:

| Colour | Stage | Primary focus |
|--------|-------|---------------|
| 🔵 Blue | Strategy & outline | Win strategy, section outline, writer assignments |
| 🩷 Pink | First draft narrative | Compelling story, content completeness (~65–70%) |
| ❤️ Red | Near-complete draft | Clarity, compliance, gap analysis, evaluator lens |
| 💚 Green | Pricing | Cost breakdown, financial feasibility, price point |
| 🏆 Gold | Executive sign-off | High-level win themes, discriminators, pricing approval |
| 🤍 White | Final pre-submission | Spelling, grammar, formatting, consistency |

---

## Step 1 — Identify what you have

Check the conversation for:
- **The proposal / bid response** (draft or outline) — what is being reviewed
- **The RFP / ITT** (optional but strongly recommended) — provides compliance baseline
- **Which colour review** the user wants — if not stated, ask or infer from draft maturity

If the user says "review my proposal" without naming a colour, infer the appropriate
stage from the draft's apparent completeness and ask to confirm:
- Bullet-point outline with no prose → suggest **Blue**
- Rough first draft, incomplete sections → suggest **Pink**
- Complete or near-complete draft → suggest **Red**
- Pricing/financials to check → suggest **Green**
- Senior sign-off requested → suggest **Gold**
- Submission-ready draft → suggest **White**

Read uploaded documents with bash tools before proceeding:

```bash
# PDF
pdffonts /mnt/user-data/uploads/<file>.pdf
pdftotext /mnt/user-data/uploads/<file>.pdf -

# DOCX
extract-text /mnt/user-data/uploads/<file>.docx
```

For scanned PDFs or complex layouts: `/mnt/skills/public/pdf-reading/SKILL.md`
For DOCX reading: `/mnt/skills/public/file-reading/SKILL.md`

---

## Step 2 — Run the selected review(s)

Read the detailed criteria for each review in:
`/tmp/colour-team-review/references/review-criteria.md`

This file contains the full scoring rubric, question sets, and output template
for all six review colours. Always read it before producing any review output.

---

## Step 3 — Produce the review output

**Every review output must include:**

1. **Review header** — colour, date, document reviewed, reviewer (Claude)
2. **Overall verdict** — one paragraph summarising the proposal's readiness at this stage
3. **Scored assessment** — the criteria table for the selected colour (from references file)
4. **Strengths** — what is working well (minimum 3 specific points)
5. **Priority actions** — numbered list, most critical first, each with a specific fix
6. **Ready to proceed?** — clear Yes / Conditional / No verdict for advancing to next stage

---

## Running multiple reviews in sequence

If the user asks for a "full colour team review" or "all reviews":
- Run Blue → Pink → Red → Green → Gold → White in order
- Separate each with a clear heading and horizontal rule
- Note that Green and Gold may need additional inputs (pricing data, executive context)
- After all six, produce a **Combined Action Log** — every action across all reviews,
  deduplicated and ranked by urgency

---

## Edge cases

| Situation | Handling |
|---|---|
| **No RFP provided** | Run the review against general bid-writing best practice; flag that RFP compliance could not be verified |
| **Outline only (no prose)** | Only Blue review is appropriate; flag this clearly and decline other reviews until a draft exists |
| **User wants a specific section reviewed** | Focus the review on that section; note which criteria could not be assessed without the full document |
| **Pricing data not included** | For Green review, flag that pricing detail is required; assess structure and approach only |
| **Gold review — no executive context** | Conduct based on document alone; note that executive alignment could not be verified |
| **Submission tomorrow** | Prioritise White review; flag any Red-level issues still present as urgent risks |
| **Conflicting guidance across sections** | Flag as a priority action in all applicable reviews |

---

## Reference files

- Full review criteria, scoring rubrics, and output templates:
  `/tmp/colour-team-review/references/review-criteria.md`
- PDF reading (incl. OCR): `/mnt/skills/public/pdf-reading/SKILL.md`
- DOCX reading: `/mnt/skills/public/file-reading/SKILL.md`
- Compliance checking: `/mnt/skills/user/compliance-matrix/SKILL.md`
- RFP scoring against evaluator criteria: `/mnt/skills/user/rfp-scorer/SKILL.md`
- First-draft generation: `/mnt/skills/user/tender-first-draft/SKILL.md`
