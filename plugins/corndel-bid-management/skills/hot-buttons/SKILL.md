---
name: hot-buttons
description: "Surface, validate, and prioritise the customer's hot buttons as the foundation for win themes. Use this skill whenever a user wants to identify what the customer really cares about beneath the stated requirements — even if they don't use the phrase 'hot buttons'. Trigger on: 'what does the client really care about?', 'what are their pain points?', 'what worries them?', 'what are the hot buttons?', 'what will they score on?', 'what went wrong last time?', 'what are the customer's priorities?', 'help me understand the buyer', or any time an RFP/ITT/tender document or sales intelligence is present and the user needs to understand customer motivations before or during drafting. Works with PDF, Word (.docx), pasted text, CRM notes, and capture intelligence. Always produces a ranked hot button register with evidence tags, intensity ratings, and clear links to evaluation factors. Use proactively at the start of any bid — if win themes are being built and no hot button analysis exists, run this first."
---

# Hot Buttons Analysis

Surface, validate, and prioritise the customer's hot buttons — the real concerns that will shape how evaluators read and score proposals. Hot buttons live beneath the stated requirement. They are what the customer is worried about, has been burned by, and is really hoping for. Win themes that do not connect to hot buttons talk to no one.

> **Golden rule: distinguish sharply between what is known, what is assessed, and
> what is assumed. A hot button labelled `[ASSUMED]` that is built into win themes
> as if it were confirmed will produce a response that answers a question the buyer
> did not ask. Always show your working — tag every hot button with its evidence
> basis and leave the bid team to judge which ones to rely on.**

Go straight to the analysis. Do not produce generic capability lists or restate the RFP.

---

## Step 1 — Gather inputs

Check the conversation for:

- **RFP / ITT / tender document** — primary source: Section M (evaluation), Section C (requirements), PWS/SOW (what is measured), Q&A responses, industry-day notes
- **Capture intelligence** — what program-office contacts emphasised, repeated, or worried aloud about
- **Acquisition history** — why this contract is being recompeted, problems with the incumbent, what changed in scope and why
- **Mission context** — budget pressures, oversight, schedule mandates, political attention, strategic priorities of the customer organisation
- **Sales intelligence** — CRM notes, account history, call notes, prior bid feedback, win/loss reviews, competitor intelligence

Files may arrive as:
- **PDF** → read with `pdftotext` (check `pdffonts` first — see `/mnt/skills/public/pdf-reading/SKILL.md`)
- **DOCX** → `extract-text /mnt/user-data/uploads/<file>.docx`
- **Pasted text** → use directly from context

**If no RFP is present**, ask the user to paste at minimum: the evaluation criteria, scope summary, and any background on the procurement history.

**If no capture intelligence is present**, note this explicitly — hot buttons will be inferred from the document alone. Signal clearly which hot buttons are *assessed* rather than *known*, and recommend an account team review before building themes.

---

## Step 2 — Identify hot button candidates

Scan all inputs for signals. Draw candidates from:

### Signal sources and what to look for

| Source | Signals |
|---|---|
| Section M / evaluation criteria | High weightings; factors with many sub-criteria; criteria phrased as risks or negatives ("must demonstrate…", "evidence of managing…") |
| Section C / PWS | Topics that recur across multiple paragraphs; requirements stated as constraints not just goals; explicit measurement language |
| Q&A / industry day | Questions the customer answered at length; topics they deflected or reworded; corrections issued in amendments |
| Capture notes | Issues the customer repeated, asked about more than once, or raised unprompted; language they used themselves |
| Acquisition history | Root cause of the recompete; what the incumbent did or failed to do; changes made to the requirement |
| Mission context | External pressures on the customer organisation: budget cycles, oversight bodies, public commitments, regulatory mandates |

Generate 6–10 candidate hot buttons before filtering.

---

## Step 3 — Classify each candidate

Assign each candidate to one of five types:

| Type | Definition |
|---|---|
| **Past pain** | Something went wrong before — a schedule slip, a security incident, a transition failure, cost growth. The customer will reward an offer that visibly removes the chance of it recurring. |
| **Risk fear** | A specific failure the customer dreads, even if it has not happened to them. Transition risk, staffing risk, security risk, data loss. |
| **Mission priority** | A positive outcome the customer is pushing toward — a modernisation goal, a performance target, a capability the organisation needs. |
| **Constraint** | A hard limit the customer lives under — a budget ceiling, a fixed deadline, a workforce cap, a statutory mandate. |
| **Preference and bias** | A leaning — toward proven low-risk approaches, toward innovation, toward continuity, toward a particular methodology or supplier profile. |

---

## Step 4 — Validate each candidate

Treat every hot button as a hypothesis until it has support. For each candidate, apply three tests:

**Evidence** — What specifically indicates the customer cares about this? A direct statement, a document emphasis, a procurement history? Tag each as:
- `[KNOWN]` — explicitly stated by the customer or documented in capture; cite the specific source (document section, meeting note, call date)
- `[ASSESSED]` — inferred from document signals or context; reasonable but not confirmed; state what signals support the inference
- `[ASSUMED]` — a plausible guess with no supporting evidence; flag clearly, do not build themes on it; recommend capture action to confirm or refute

**Source citation requirement:** Every `[KNOWN]` and `[ASSESSED]` hot button must include a source signal in the register — the document section, capture note date, or procurement history event that supports it. A hot button with no source is effectively `[ASSUMED]` regardless of how it is tagged.

**Intensity** — Is this a genuine priority or a mild preference?
- `HIGH` — if it drives the evaluation, has high weighting, or was raised repeatedly in capture
- `MEDIUM` — relevant and real, but secondary
- `LOW` — present but unlikely to separate bidders

**Reach** — Does it connect to an evaluation factor where it can actually be scored?
- `DIRECT` — maps clearly to a scored criterion
- `INDIRECT` — influences the evaluator's overall confidence but is not a named criterion
- `NONE` — cannot be expressed in evaluation; limited leverage even if real

Drop or downgrade candidates that are `[ASSUMED]` and have no evaluation reach. Flag them as findings for the capture team, not inputs for themes. Never build a win theme solely on an `[ASSUMED]` hot button — if the evidence is not there, say so.

---

## Step 5 — Prioritise

Rank surviving hot buttons by combining intensity and evaluation reach. The ranking governs where win themes should concentrate.

| Priority tier | Criteria |
|---|---|
| **Tier 1 — Theme-worthy** | HIGH intensity + DIRECT or INDIRECT reach + KNOWN or ASSESSED evidence |
| **Tier 2 — Supporting** | MEDIUM intensity, or HIGH intensity with INDIRECT reach only |
| **Tier 3 — Noted** | LOW intensity, or ASSUMED evidence, or no evaluation reach |

A proposal that addresses Tier 3 concerns brilliantly and misses Tier 1 concerns loses.

---

## Step 6 — Produce the Hot Button Register

Deliver the register in chat, clearly formatted for bid team use.

```
## Hot Button Register: [Opportunity / Client Name]

**Prepared:** [today's date]
**Based on:** [RFP title/version] + [intel sources used, or "RFP only — validate with account team"]
**Evidence basis note:** [KNOWN] = explicitly confirmed with source citation. [ASSESSED] = inferred
from document signals — source stated. [ASSUMED] = no supporting evidence — do not build themes on these.

---

### Tier 1 — Theme-worthy

#### HB-1: [Short name]
- **Type:** [Past pain / Risk fear / Mission priority / Constraint / Preference and bias]
- **Evidence tag:** [KNOWN / ASSESSED / ASSUMED]
- **Source signals:** [Specific document location, section number, capture note date, or procurement history event that supports this — mandatory for KNOWN and ASSESSED; state "None — ASSUMED" if no source]
- **Intensity:** HIGH
- **Evaluation reach:** DIRECT — [which factor or criterion]
- **What the customer cares about:** [2–3 sentences in plain language. What went wrong, what they fear, or what they need. Use the customer's perspective, not bid language.]
- **Strategy note:** [One sentence on how a discriminator here could win points — or what happens if we miss it]

[Repeat for each Tier 1 hot button]

---

### Tier 2 — Supporting

[Shorter entries: name, type, evidence tag, source signal (one line), intensity, reach, and a single sentence on what the customer cares about]

---

### Tier 3 — Noted / capture findings

[List only — name, why it is not Tier 1, evidence tag, and any capture action needed to confirm or upgrade it]

---

### Strategy gaps

[For any Tier 1 hot button where no known Corndel discriminator addresses it, name it here explicitly. This is a gap — the proposal will meet that concern on table stakes alone while a competitor with a real discriminator scores against it. Flag for the capture team and note as a bid risk.]

---

### Evidence quality summary

| Evidence tag | Count | Action needed |
|---|---|---|
| [KNOWN] | [X] | None — sourced and confirmed |
| [ASSESSED] | [X] | Validate with account team before building themes |
| [ASSUMED] | [X] | Do not build themes on these; capture team to confirm or discard |
```

---

## Step 7 — Bridge to win themes

A hot button is only half of a theme. Once the register is complete, prompt the user on next steps:

- **If Corndel discriminators are known** → pair each Tier 1 hot button with the discriminator that most directly addresses it. Where a pairing exists, that is a win theme candidate — proceed to `/mnt/skills/user/win-themes/SKILL.md`.
- **If discriminators are not yet defined** → the hot button register is an input for that conversation. Recommend completing the discriminator assessment before building themes.
- **If strategy gaps exist** → escalate to the capture team before bid submission. A gap at Tier 1 is a strategic risk, not a drafting problem.

---

## Edge cases

| Situation | Handling |
|---|---|
| No capture intelligence available | Produce RFP-only hot buttons. Label all as ASSESSED or ASSUMED. Strongly recommend an account team review session before themes are finalised. |
| Incumbent is known | Treat transition risk as a structural hot button regardless of whether the RFP mentions it. The customer chose to recompete for a reason. |
| Procurement is for a new capability | Emphasis shifts from past pain to mission priority and risk fear (the customer has no history to draw on). Look harder at mission context and constraints. |
| Multiple lots or evaluation phases | Produce a separate hot button register per lot if they have different evaluation criteria. Hot buttons are buyer-and-context specific. |
| User has already identified hot buttons | Validate each against the framework. Tag evidence, intensity, and reach. Flag any that are ASSUMED or have no evaluation reach. Do not rubber-stamp. |
| Very limited RFP (only scope provided) | Note the analysis is speculative. Recommend requesting clarification or running a formal Q&A. |
| Hot button contradicts another | Flag the tension explicitly. E.g. the customer may fear both disruption (favouring continuity) and stagnation (favouring innovation). Both are real; the proposal will need to navigate the tension, not pretend it does not exist. |
| Re-bid / incumbent defence | Past pain hot buttons are especially high-stakes — the customer knows what actually went wrong. Do not soften or omit. Address them head-on. |

---

## Reference

For PDF reading: `/mnt/skills/public/pdf-reading/SKILL.md`
For DOCX reading: `/mnt/skills/public/file-reading/SKILL.md`
For building win themes from this register: `/mnt/skills/user/win-themes/SKILL.md`
For the bid/no bid decision (competitive context): `/mnt/skills/user/bid-no-bid/SKILL.md`
For competitor intelligence (who will exploit the gaps): `/mnt/skills/user/competitor-analysis/SKILL.md`
