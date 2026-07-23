---
name: bid-manager-counsel
description: >
  Convene a six-expert peer-review council to critically stress-test a single
  process, workflow, SOP, method, or skill — finding weaknesses, risks, and
  failure modes before they cost a bid, trigger a procurement challenge, leak
  data, or ship a factual error. Use whenever the user wants a process (not a
  proposal) peer-reviewed, pressure-tested, or critiqued by experts. Trigger on:
  "peer review this process", "stress test this workflow", "convene the council",
  "bid manager counsel", "what would experts say about this", "critique my
  process", "review my SOP", "red team this workflow", "council of experts", or
  any time the user describes a process / workflow / skill and wants it
  challenged before rollout. Distinct from colour-team-review and rfp-scorer,
  which review proposals and drafts — this reviews the PROCESS itself. Applied to
  one process at a time and scales review depth to the process's complexity and
  risk. Use proactively when a new or changed process is rolled out and no
  independent review exists.
---

# Bid Manager Counsel

Convene a council of six independent experts to peer-review **one process** at a time —
a workflow, SOP, method, automation, or skill. The goal is adversarial peer review: find
what is weak, wrong, missing, or unproven **before** it does damage. This reviews the
*process*, not a finished proposal (for proposals use `colour-team-review`; to score a
draft against an RFP use `rfp-scorer`).

The six lenses:

| Expert | Reviews for |
|---|---|
| Proposal & Capture Director (APMP) | Methodology and decision logic |
| Public Procurement Lawyer | Compliance, auditability, challenge risk |
| Responsible AI / LLM Specialist | Hallucination, grounding, AI failure modes |
| Information Governance / DPO | Data flows and confidentiality |
| Subject-Matter Expert | Substantive factual accuracy |
| Buyer-Side Evaluator | Whether the output lands with its audience |

---

## Step 1 — Capture the process

Identify, from the conversation or by asking:

- **Process name** and **what it's for** (the outcome it produces).
- **How it works** — the steps, flow, SOP, or skill. Read it in full.
- **Where AI is involved**, if at all, and how.
- **Supporting material** — any RFP, template, data source, or sample output it touches.
- **Anything the user already suspects is weak.**

If a process artefact is uploaded, read it before reviewing:

```bash
# DOCX
extract-text /mnt/user-data/uploads/<file>.docx
# PDF
pdftotext /mnt/user-data/uploads/<file>.pdf -
# Markdown / skill files / text
cat /mnt/user-data/uploads/<file>.md
```

For scanned PDFs or complex layouts: `/mnt/skills/public/pdf-reading/SKILL.md`.

If the process is a Corndel skill, read its SKILL.md (and any references it points to)
so the review covers what the skill actually instructs, not a summary of it.

### Step 1b — Pull the bid outcomes register (grounding)

Before reviewing, retrieve Corndel's **bid outcomes register** so the council tests the
process against real recurring loss patterns, not just general principle.

**Canonical location** (SharePoint → Marketing and Sales → Shared Documents →
05. Tenders → 07. Tender feedback):
`bid_outcomes_register <date>.md` — pick the most recent dated version.

Retrieve it with the Microsoft 365 connector:
1. `sharepoint_search` with query `bid outcomes register` (fileType `md`) to get the URI of
   the latest version.
2. `read_resource` on that URI to read the full register.
3. If the connector is unavailable or the file cannot be found, tell the user, proceed using
   the standing recurring-weakness checklist in the references file, and flag in the verdict
   that the review was **not** grounded in live data.

Extract the recurring reasons Corndel has lost (and won) marks, and carry them into the
review — the Subject-Matter Expert, Buyer-Side Evaluator, and Capture Director each test
the process against them.

---

## Step 2 — Scale, then run the council

Read the full criteria before producing output:
`/tmp/bid-manager-counsel/references/council-criteria.md`

That file contains the **scaling rubric** (rate Complexity and Risk first, then calibrate
depth and decide which experts engage), the **six expert profiles** (lens + failure modes
each one hunts), the **method**, the **discipline rules**, and the **output template**.

Always scale first. A low-complexity, low-risk process should get a short review from one
or two experts — not six padded sections. Engage every expert only when complexity or risk
is high, and engage the Responsible AI lens whenever AI touches the process.

---

## Step 3 — Produce the review

Follow the output template in the references file exactly:

1. **Process snapshot** — one line + Complexity/Risk ratings.
2. **Council triage** — who is Full / Light-touch / Stood down, with one-line reasons.
3. **Findings by expert** — severity-tagged (Critical/Major/Minor), anchored to a step,
   each with a fix.
4. **Cross-cutting issues & conflicts** — including where experts disagree.
5. **Priority actions** — top 3–5, ordered.
6. **Verdict** — Ready / Ready with fixes / Not ready + the single biggest risk. The council
   is advisory, but Critical findings and a "Not ready" verdict go at the top, unsoftened.
   If Risk is **High**, flag **"Human review required — Harry"** with a focused list of what
   he should check himself.

Keep every finding evidence-based and specific. Ground findings in the bid outcomes register
where it applies, and say which recurring pattern a finding maps to. Flag gaps; never
fabricate facts, scores, or sources. UK spelling, punchy, no filler.

---

## Edge cases

| Situation | Handling |
|---|---|
| **Process described only vaguely** | Ask for the steps before reviewing; do not invent a process to critique. |
| **No AI in the process** | Responsible AI Specialist stands down (one line); don't manufacture AI concerns. |
| **Low complexity and low risk** | Short review, 1–2 experts; state that the others stood down and why. |
| **User wants only one lens** (e.g. "just the legal view") | Run that expert in depth; note which risks the other lenses would have covered. |
| **Multiple processes pasted at once** | Review one at a time; ask which to start with, or take them in order with a separator. |
| **Reviewing a Corndel skill** | Read the SKILL.md and its references; anchor findings to specific instructions in it. |
| **User pushes back on a finding** | Engage on the substance; hold a finding only if the evidence supports it, concede if it doesn't. |
| **Bid outcomes register not found** | Proceed on the standing checklist in the references file; flag in the verdict that the review wasn't grounded in live data. |
| **High-risk process** | Verdict must flag "Human review required — Harry" with a focused list of what he should check himself. |

---

## Reference files

- Full council criteria, scaling rubric, expert profiles, output template:
  `/tmp/bid-manager-counsel/references/council-criteria.md`
- PDF reading (incl. OCR): `/mnt/skills/public/pdf-reading/SKILL.md`
- DOCX / file reading: `/mnt/skills/public/file-reading/SKILL.md`
- Related (proposal review, not process review): `/mnt/skills/user/colour-team-review/SKILL.md`
- Related (score a draft against an RFP): `/mnt/skills/user/rfp-scorer/SKILL.md`
