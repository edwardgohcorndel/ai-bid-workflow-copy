---
name: "win-themes"
description: "Identify 3–5 win themes aligned to customer priorities in an RFP, wider sales intelligence, previous successful Corndel responses and the Tender Response Library on SharePoint. Use this skill whenever a user wants to identify, develop, or refine win themes, key messages, or strategic differentiators for a bid, tender, or proposal. Trigger on: \"what should our key messages be?\", \"what are our win themes?\", \"what should we lead with?\", \"help us differentiate\", \"what does the client care about?\", \"how do we position ourselves?\", or any time an RFP/ITT/tender document is present and the user needs strategic messaging guidance before or during drafting. Works with PDF, Word (.docx), pasted text, and sales intelligence. Always produces 3–5 named win themes with rationale, proof points, and embedding guidance. Use proactively whenever someone is about to start a tender response and no win themes exist."
---

# Win Themes Identification

Produce 3–5 win themes grounded in customer priorities from the RFP and any wider sales
intelligence available. Each theme must be specific, defensible, and directly usable by bid
writers. Go straight to the themes — do not produce a separate priority map or checklist first.

> **Golden rule: every win theme must rest on a verifiable customer priority and a real Corndel
> proof point. A theme with no evidence is a wish, not a strategy. Mark unsubstantiated themes
> `[NEEDS PROOF]` rather than presenting them as confirmed — and never attribute a priority to
> the buyer that is not evidenced in the RFP, capture notes, or named sales intelligence.**

---

## Step 1 — Gather inputs

Check the conversation for:

- **RFP / ITT / tender document** — the primary source of customer priorities. Read the whole
  pack, including the specification and terms, not just the response form.
- **Sales intelligence** — account notes, CRM records, relationship history, prior client
  conversations, the client's published strategy or annual report, sector context, competitor
  intelligence, previous bid feedback
- **Hot button register** — if `hot-buttons` has been run, Tier 1 hot buttons are mandatory inputs
- **Bid/No Bid scorecard** — if completed, use the Differentiators and Customer scores
- **Buyer intelligence brief** — if `rfp-intelligence` has been run, use the buyer's own published
  strategy language; quoting the buyer's board papers back to them is far stronger than
  paraphrasing sector generalities

**If no RFP is present**, ask for the key sections (background, evaluation criteria, scope, scored
quality questions). At minimum you need the evaluation criteria and scope.

**If no sales intelligence is present**, say so explicitly — themes will be RFP-only and must be
validated with the account team before use.

### 1a. Retrieve Corndel proof points from SharePoint

Ground every proof point in real content. Use the **Microsoft 365 connector**
(`sharepoint_search`, `sharepoint_folder_search`, then `read_resource`). Do not rely on local
snapshot files — they go stale and their paths change between sessions.

**Tender Response Library** — approved boilerplate, credentials, metrics, case studies:

Link:
`https://corndel.sharepoint.com/:w:/r/Marketing%20and%20Sales/_layouts/15/Doc.aspx?sourcedoc=%7BA529D225-6194-4BFF-BCD0-D3531A86E836%7D&file=Tender%20Response%20Library.docx&nav=eyJjIjoxOTg4MDk4NzQ4fQ&action=default&mobileredirect=true`

Path: `Marketing and Sales > Shared Documents > 05. Tenders > 05. Tender Response Library > Tender Response Library.docx`

Retrieve with `sharepoint_search(query="Tender Response Library", fileType="docx")` and take the
result whose `webUrl` contains `05. Tenders/05. Tender Response Library/`. **Ignore decoys** —
this title also returns stale per-bid snapshots and personal OneDrive copies. Check the modified
date.

Library sections useful for proof points: company overview and awards; curriculum content by
standard (Leadership and Management, Data, AI); added value and innovation; value-added services;
use of technology.

**Successful tender responses** — confirmed wins, the strongest possible proof:

Link:
`https://corndel.sharepoint.com/Marketing%20and%20Sales/Shared%20Documents/Forms/AllItems.aspx?id=%2FMarketing%20and%20Sales%2FShared%20Documents%2F05%2E%20Tenders%2F11%2E%20Successful%20tender%20responses&viewid=b311671f%2D62cf%2D490c%2Dbf2c%2De30a3e389590`

Path: `Marketing and Sales > Shared Documents > 05. Tenders > 11. Successful tender responses`

Retrieve with `sharepoint_folder_search(name="Successful tender responses")`, then `read_resource`
on the folder URI. Prefer the **`Markdown versions`** subfolder — it holds
`Successful tender responses in markdown.zip`, which parses faster than .docx. A proof point that
has already scored well with an evaluator is worth more than untested boilerplate.

**Wider archive** — `05. Tenders` holds per-client folders including `NHS Tenders`. Useful for
sector precedent. Outcomes are mixed, so treat as content only.

**Also check for evaluator feedback and win/loss records.** Search for a bid outcomes register or
tender feedback compilation. Use it to test each candidate theme against known weaknesses: if a
proposed theme maps to something evaluators have previously criticised, flag it
`[NEEDS STRENGTHENING]` rather than presenting it as a confirmed differentiator.

**If the connector is unavailable**, say so, and mark every proof point `[NEEDS PROOF]` rather
than inventing metrics, awards or case studies.

---

## Step 2 — Identify win theme candidates

A win theme is:
- **Specific to this buyer** — not a generic claim any competitor could make
- **Grounded in a real customer priority** — from RFP signals and available intel
- **Backed by proof** — evidence, metrics, case studies or credentials
- **Differentiating** — unique to Corndel, or provable better than rivals
- **Brief and memorable** — expressible as a short theme statement

Generate 5–7 candidates, then evaluate each against:
- How directly does it address a top-3 customer priority?
- How strongly can we prove it, from retrieved content?
- How hard would it be for a competitor to claim credibly?
- Does it map to where the marks actually are? A theme that speaks to a 40%-weighted section
  beats one that speaks to a 10% section.

Select the best 3–5. Fewer strong themes beat more weak ones.

**Evidence basis tags — apply to every theme:**
- `[KNOWN]` — priority explicitly stated in the RFP or confirmed via capture intelligence; cite it
- `[ASSESSED]` — inferred from RFP signals or sector context; state the inference basis
- `[ASSUMED]` — plausible but unsupported; flag clearly

**If a theme is `[ASSUMED]`**, mark it `[NEEDS PROOF]`. The account team may hold evidence not yet
shared. Never present an assumed priority as buyer-confirmed.

**Consider an inoculation theme.** Where Corndel has a known, publicly visible weakness relevant
to a scored question — a published metric, an employer feedback signal, a gap in delivery
evidence — a theme that names it and shows the fix is stronger than silence. Evaluators find
these things. Better they read your version first.

---

## Step 3 — Develop each win theme

```
### Theme [N]: [Short theme name]

**Evidence basis:** [KNOWN / ASSESSED / ASSUMED — [NEEDS PROOF]]
**Customer priority source:** [Document section, capture note, or named sales intel confirming the
buyer cares about this — mandatory for KNOWN and ASSESSED]

**Theme statement:** [One sentence — the core message in plain language, expressed as a benefit to
the buyer, not a feature of Corndel.]

**Customer priority addressed:** [Which buyer priority or evaluation criterion this speaks to,
with its weighting if known]

**Rationale:** [2–3 sentences on why this theme is both true and differentiated. What makes it
credible? Why does it matter to this buyer specifically?]

**Proof points:**
- [Metric, case study, credential or named example — cite the source document and location]
- [Second proof point — cite source]
- [Third — or [NEEDS PROOF: what evidence would strengthen this, and who could provide it]]

**Competitive positioning:** [Why is this harder for likely competitors to claim? What would a
rival have to argue against it, and how strong is that counter?]

**Where it lands:** [Which scored questions this theme should appear in]

**Expression guidance:**
- Open: [Suggested opening sentence or phrase for a section leading with this theme]
- Vary with: [Alternative formulations to avoid repetition across sections]
- Avoid: [Phrases or framings that would undermine or dilute this theme]
```

---

## Step 4 — Produce the output

Deliver the themes in chat, formatted for bid team use.

```
## Win Themes: [Opportunity / Client Name]

**Prepared:** [today's date]
**Based on:** [RFP title/version] + [sales intel sources, or "RFP only — validate with account team"]
**Proof sources retrieved:** [SharePoint documents used, with win status]
**Evidence quality:** [KNOWN]: [X] | [ASSESSED]: [X] — validate | [NEEDS PROOF]: [X] flagged for
account team input

---

[Repeat the Step 3 structure for each of the 3–5 themes]
```

Then ask: **"Do these feel right, or would you like to refine any before I use them in the
drafts?"** Wait for confirmation — the confirmed themes are a mandatory input to
`tender-first-draft`.

---

## Edge cases

| Situation | Handling |
|---|---|
| Microsoft 365 connector unavailable | Say so. Mark every proof point `[NEEDS PROOF]`. Do not invent metrics, awards or case studies. |
| Search returns several copies of the Tender Response Library | Use only the copy at `05. Tenders > 05. Tender Response Library`. Ignore per-bid snapshots and personal OneDrive copies. |
| No evaluation criteria in the RFP | Infer from question wording, sector norms and stated objectives. Flag all inferences. |
| Themes already provided by the user | Validate each against evidenced customer priorities. Flag weak or unsubstantiated ones and suggest refinements — do not rubber-stamp. |
| Very competitive or commoditised market | Focus on proof quality and risk reduction rather than capability, which every rival will claim. |
| Re-bid or incumbent defence | Include a continuity or reduced-transition-risk theme, but only if the track record genuinely supports it. |
| No sales intelligence available | Produce RFP-only themes labelled "provisional". Prompt for an account team review before submission. |
| User wants only 1–2 themes | Comply, but note that evaluators read many bids and a single theme risks being lost. Recommend 3 as a minimum. |
| Themes conflict | Flag the tension. "Lowest cost" and "most innovative" are hard to hold at once — the user should choose which leads. |
| Client has had a bad experience with Corndel | Acknowledge it. A lessons-learned or improved-delivery theme may be needed. Do not ignore it. |
| Proof point is out of date | Use it but state the vintage and recommend verification. Stale figures in a bid become contractual claims. |
| Proof point involves a named learner or client contact | Anonymise learner case studies. Named client references need consent and a lawful basis under UK GDPR before use. |

---

## Reference

For hot buttons (run this first if not already done): the `hot-buttons` skill
For buyer intelligence: the `rfp-intelligence` skill
For competitor vulnerabilities to counter-position against: the `competitor-analysis` skill
For generating a tender draft using these themes: the `tender-first-draft` skill
For scoring a draft response: the `rfp-scorer` skill
For the bid/no bid decision: the `bid-no-bid` skill

