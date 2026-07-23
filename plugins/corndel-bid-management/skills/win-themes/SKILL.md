---
name: win-themes
description: "Identify 3–5 win themes aligned to customer priorities in an RFP, wider sales intelligence and previous successful responses and what is in the Tender Response Library. Use this skill whenever a user wants to identify, develop, or refine win themes, key messages, or strategic differentiators for a bid, tender, or proposal. Trigger on: \"what should our key messages be?\", \"what are our win themes?\", \"what should we lead with?\", \"help us differentiate\", \"what does the client care about?\", \"how do we position ourselves?\", \"what are the hot buttons?\", or any time an RFP/ITT/tender document is present and the user needs strategic messaging guidance before or during drafting. Works with PDF, Word (.docx), pasted text, and sales intelligence. Always produces 3–5 named win themes with rationale, proof points, and embedding guidance. Use proactively whenever someone is about to start a tender response and no win themes exist."
---

# Win Themes Identification

Produce 3–5 win themes grounded in customer priorities from the RFP and any wider sales
intelligence available. Each theme must be specific, defensible, and directly usable by bid
writers. Go straight to the themes — do not produce a separate priority map or checklist first.

> **Golden rule: every win theme must rest on a verifiable customer priority and a
> real Corndel proof point. A theme with no evidence is a wish, not a strategy.
> Mark unsubstantiated themes `[NEEDS PROOF]` rather than presenting them as
> confirmed — and never attribute a priority to the buyer that is not evidenced
> in the RFP, capture notes, or named sales intelligence.**

---

## Step 1 — Gather inputs

Check the conversation for:

- **RFP / ITT / tender document** — the primary source of customer priorities
- **Sales intelligence** — any of the following are valuable:
  - Account notes, CRM records, or relationship history
  - Prior conversations with the client (call notes, meeting summaries)
  - The client's published strategy, annual report, or stated priorities
  - Sector context (regulatory drivers, market pressures, peer benchmarks)
  - Intelligence on likely competitors
  - Previous bid feedback (win/loss reviews)
- **Corndel's known differentiators** — what genuinely sets Corndel apart in this context
- **Bid/No Bid scorecard** — if already completed, use the Differentiators and Customer scores

**If no RFP is present**, ask the user to paste the key sections (background, evaluation criteria,
scope, any scored quality questions). At minimum you need the evaluation criteria and scope.

**If no sales intelligence is present**, note this explicitly — win themes will be inferred from
the RFP alone and should be validated with the account team before use.

Files may arrive as:
- **PDF** → read with `pdftotext` (check `pdffonts` first — see `/mnt/skills/public/pdf-reading/SKILL.md`)
- **DOCX** → `extract-text /mnt/user-data/uploads/<file>.docx`
- **Pasted text** → use directly from context

### 1a. Read the local TRL and feedback snapshots

Before generating themes, read these two files to ground your proof points in real content:

**Tender Response Library snapshot** (Corndel's boilerplate and past winning responses):
`C:\Users\HarryHopla\AppData\Roaming\Claude\local-agent-mode-sessions\0333aa08-c819-4bf7-8a5d-32afd181c4e5\71d05db8-61cf-4403-99b0-e3aa11abd102\local_8c8808d0-1a35-4b97-a8aa-6d9baf2e52f3\outputs\tender-response-library-latest.md`

**Tender feedback snapshot** (evaluator scores, win/loss analysis, recurring strengths/weaknesses):
`C:\Users\HarryHopla\AppData\Roaming\Claude\local-agent-mode-sessions\0333aa08-c819-4bf7-8a5d-32afd181c4e5\71d05db8-61cf-4403-99b0-e3aa11abd102\local_8c8808d0-1a35-4b97-a8aa-6d9baf2e52f3\outputs\tender-feedback-latest.md`

These are refreshed every Friday. If a file is not found, fall back to the SharePoint connector
to search for `corndel-tender-response-library in markdown.md` and `bid_outcomes_register`.

Use the TRL to surface real proof points (metrics, case studies, credentials) for each candidate
theme. Use the feedback file to check whether any proposed theme maps to a known weakness —
if so, flag it as `[NEEDS STRENGTHENING]` rather than presenting it as a confirmed differentiator.

---

## Step 2 — Identify win theme candidates

A win theme is:
- **Specific to this buyer** — not a generic claim any competitor could make
- **Grounded in a real customer priority** — drawn from RFP signals and any intel available
- **Backed by proof** — we have evidence, metrics, case studies, or credentials to support it
- **Differentiating** — either unique to Corndel, or something we can prove better than rivals
- **Brief and memorable** — expressible in a short phrase or sentence (the "theme statement")

Generate 5–7 candidate themes, then evaluate each against:
- How directly does it address a top-3 customer priority?
- How strongly can we prove it?
- How difficult would it be for a competitor to claim the same thing credibly?

Select the best 3–5. Fewer strong themes beat more weak ones.

**Evidence basis tags — apply to every theme:**
- `[KNOWN]` — customer priority explicitly stated in the RFP or confirmed via capture intelligence; cite the source
- `[ASSESSED]` — priority inferred from RFP signals or sector context; state the inference basis
- `[ASSUMED]` — plausible but unsupported; flag clearly

**If a theme is `[ASSUMED]`**, mark it `[NEEDS PROOF]` rather than presenting it as confirmed — the account team may have evidence not yet shared. Do not present assumed priorities as buyer-confirmed. Flag this clearly so the bid team can decide whether to pursue, defer, or discard it.

---

## Step 3 — Develop each win theme

For each of the 3–5 selected themes, produce the following structure:

```
### Theme [N]: [Short theme name]

**Evidence basis:** [KNOWN / ASSESSED / ASSUMED — [NEEDS PROOF]]
**Customer priority source:** [Document section, capture note, or sales intel that confirms the buyer cares about this — mandatory for KNOWN and ASSESSED]

**Theme statement:** [One sentence — the core message in plain language. Should be expressible
as a benefit to the buyer, not a feature of Corndel.]

**Customer priority addressed:** [Which buyer priority or evaluation criterion this speaks to]

**Rationale:** [2–3 sentences explaining why this theme is both true and differentiated.
What makes it credible? Why does it matter to this buyer specifically?]

**Proof points:**
- [Metric, case study, credential, or named example that substantiates the theme — cite source]
- [Second proof point — cite source]
- [Third proof point — or [NEEDS PROOF: describe what evidence would strengthen this and who could provide it]]

**Competitive positioning:** [Why is this harder for likely competitors to claim?
What would a rival have to argue against it, and how strong is that counter?]

**Expression guidance:**
- Open: [Suggested opening sentence or phrase for a bid section leading with this theme]
- Vary with: [Alternative formulations to avoid repetition across sections]
- Avoid: [Phrases or framings that would undermine or dilute this theme]
```

---

## Step 4 — Produce the output

Deliver the themes directly in chat, clearly formatted for bid team use.

```
## Win Themes: [Opportunity / Client Name]

**Prepared:** [today's date]
**Based on:** [RFP title/version] + [sales intel sources used, or "RFP only — validate with account team"]
**Evidence quality:** [KNOWN]: [X] themes fully evidenced | [ASSESSED]: [X] themes inferred — validate | [NEEDS PROOF]: [X] themes flagged for account team input

---

[Repeat the Step 3 structure for each of the 3–5 themes]
```

---

## Edge cases

| Situation | Handling |
|---|---|
| No evaluation criteria in RFP | Infer from question wording, sector norms, and any stated objectives. Flag all inferences clearly. |
| Themes already provided by user | Validate each against the Priority Map. Flag any that are weak or unsubstantiated. Suggest refinements or additions, don't just rubber-stamp. |
| Very competitive or commoditised market | Focus themes on proof quality and risk reduction rather than capability (which all rivals will claim). |
| Re-bid / incumbent defence | Include a theme around continuity, reduced transition risk, or demonstrated performance — but only if the track record genuinely supports it. |
| No sales intelligence available | Produce RFP-only themes clearly labelled as "provisional". Prompt the user to schedule an account team review before bid submission. |
| User wants only 1–2 themes | Comply, but note that evaluators read many bids and a single theme risks being lost. Recommend 3 as a minimum. |
| Themes conflict with each other | Flag the tension. E.g. "lowest cost" and "most innovative" are hard to hold simultaneously — the user should choose which to lead with. |
| Client has had a bad experience with Corndel | Acknowledge this risk. A theme around "lessons learned / improved delivery model" may be needed. Do not ignore it. |

---

## Reference

For PDF reading: `/mnt/skills/public/pdf-reading/SKILL.md`
For DOCX reading: `/mnt/skills/public/file-reading/SKILL.md`
For generating a tender draft using these themes: `/mnt/skills/user/tender-first-draft/SKILL.md`
For scoring a draft response: `/mnt/skills/user/rfp-scorer/SKILL.md`
For the bid/no bid decision (which informs competitive context): `/mnt/skills/user/bid-no-bid/SKILL.md`