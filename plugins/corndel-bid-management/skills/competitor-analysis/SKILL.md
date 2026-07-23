---
name: competitor-analysis
description: >
  Identify likely competitors from RFP signals, research their known strengths,
  past awards with the buyer, and likely response approach to inform Corndel's
  tender strategy. Use this skill whenever competitive intelligence is needed for
  a bid or tender. Trigger on: "who are we up against?", "who else will bid?",
  "what's the competitive field?", "who might beat us?", "who else does this
  buyer use?", "how do we beat [competitor]?", or any time an RFP/ITT/tender is
  present and competitive insight is needed. Works with PDF, Word (.docx), pasted
  text, and sales intel. Always produces a shortlist of likely competitors, a
  profile for each, and strategic implications for Corndel's response. Use
  proactively whenever Bid/No Bid or Win Themes work has started and the
  Competition score is low or unknown.
---

# Competitor Analysis

Identify which organisations are most likely to bid against Corndel, profile their
known strengths and vulnerabilities, and derive concrete strategic implications for
the tender response. Do not just list names — every section must drive a decision
or an action.

> **Golden rule: never assert a competitor fact without a source or a clear inference
> flag. Confident-sounding guesses about competitor strengths, past awards, or buyer
> relationships are more dangerous than gaps — they mislead bid strategy. A flagged
> unknown is always more useful than a fabricated answer.**

> **Battlecard intelligence available:** Before profiling QA, Multiverse, or Cambridge
> Spark, read `references/battlecards.md`. It contains Corndel's internal intelligence
> on all three — performance metrics, strengths, weaknesses, win tactics, and objection
> responses — and must be used to populate Steps 4 and 5 for those competitors.

---

## Step 1 — Gather inputs

Check the conversation for:

- **RFP / ITT / tender document** — the primary source of structural signals
- **Buyer identity and sector** — who the client is and what market they operate in
- **Contract history or incumbent information** — who currently holds the contract,
  if known
- **Corndel's existing sales intelligence** — CRM notes, relationship context,
  previous losses to named competitors
- **Any named competitors** — if the user has already named rivals, include them
  and validate; do not replace what the user knows with guesses
- **Bid/No Bid scorecard** — if completed, the Competition score and rationale are
  useful inputs
- **Contract value and scope** — filters which competitors are plausible at this scale

**If no RFP is present**, ask the user to share the key sections (scope, lot structure,
eligibility, evaluation criteria, and any TUPE / incumbent signals). You need at minimum
the scope and buyer identity.

Files may arrive as:
- **PDF** → read with `pdftotext` (check `pdffonts` first — see `/mnt/skills/public/pdf-reading/SKILL.md`)
- **DOCX** → `extract-text /mnt/user-data/uploads/<file>.docx`
- **Pasted text** → use directly from context

---

## Step 2 — Read the RFP for competitor signals

Before naming competitors, analyse the RFP document for structural signals that
indicate which type of providers are in scope and which incumbents may be favoured.

Work through the following signal categories:

### 2a. Scope and delivery model signals

| Signal | What it suggests |
|--------|-----------------|
| Requirement for specific accreditations (e.g. OfS registration, ESFA funding) | Narrows field to registered providers; rules out pure commercial training firms |
| Blended / digital-first delivery specified | Favours providers with established LMS / tech platforms |
| Coaching or mentoring explicitly required | Favours providers where coaching is a core offer, not an add-on |
| Apprenticeship levy funding mentioned | Signals ESFA-regulated competitors (QA, Multiverse, Babcock, Capita, etc.) |
| Very large volume or national coverage required | Favours large providers (QA, Multiverse); may disadvantage smaller specialist firms |
| Strong sector-specific language (NHS, MOD, Local Gov, Financial Services) | Signals sector-specialist providers who have prior frameworks |
| Lot structure splitting delivery types | Competitors may differ per lot — analyse each lot separately |
| TUPE mention or reference to current provider | Incumbent is likely named or inferable; treat as strong favourite |
| Data / AI / tech skills focus | Multiverse, QA, Cambridge Spark all likely; assess tier from scope and scale |
| Google tech stack specified | Multiverse or Cambridge Spark advantaged; Corndel has Google DP3 and agnostic programmes |
| Microsoft stack specified | QA or Corndel advantaged; both are approved Microsoft providers |
| Emphasis on individual learner outcomes, coaching, 1:1 support | Corndel's model is directly aligned; QA and Multiverse are not |
| L7 AI programme required | QA and Cambridge Spark offer this; Corndel does not (standard outdated since 2021) |

### 2b. Buyer history signals

Consider what is known or inferable about the buyer's prior procurement behaviour:

- Has this buyer run this type of procurement before?
- Are they on a framework (e.g. Crown Commercial Service, ESPO, YPO, G-Cloud)?
  If so, who holds relevant lots?
- Is there a stated preference for SMEs, local providers, or specific equality criteria
  that would disadvantage or advantage certain competitors?
- Does the question structure or scoring model favour a particular response style
  (e.g. heavy case-study weighting vs. methodology weighting)?

### 2c. Eligibility filter signals

Note any requirements that filter the likely field:
- Minimum turnover thresholds
- Minimum years of trading
- ISO certifications or specific quality frameworks
- Insurance / professional indemnity levels
- References from comparable contracts (size, sector, volume)

Summarise your signal-reading in a short paragraph before proceeding to name competitors.

---

## Step 3 — Identify likely competitors

Based on the signals from Step 2, produce a shortlist of likely competitors.
Distinguish between three tiers:

**Tier 1 — High probability bidders**
Organisations that almost certainly have the scope, track record, and commercial
appetite to bid and be taken seriously by this buyer.

**Tier 2 — Plausible bidders**
Organisations that could credibly bid but may face gaps in scale, sector experience,
or delivery model.

**Tier 3 — Wildcard / watch**
Organisations that are less likely but worth monitoring — e.g. an incumbent in an
adjacent lot, a new entrant, or a consortium.

For each competitor identified, note the primary reason they appear on the list **and
the confidence basis** (see below). Limit the overall shortlist to 8 competitors
maximum. Prioritise quality of insight over quantity of names.

### Confidence basis for each competitor on the list

Every named competitor must be accompanied by one of these tags in the shortlist and
their profile:

- `[CONFIRMED]` — known from a Contract Award Notice, framework lot record, or named
  in the RFP/ITT directly
- `[PROBABLE]` — prior relationship with buyer evidenced via press release, board
  paper, LinkedIn, or account team intelligence
- `[INFERRED]` — derived from RFP signals (scope, scale, sector, eligibility filters)
  with no direct buyer relationship evidence; reasonable but not verified
- `[SPECULATIVE]` — included as a watch item only; limited evidence; should not be
  the basis for counter-positioning without further research

Never profile a `[SPECULATIVE]` competitor as if they are confirmed. If a competitor
appears in the RFP as the named incumbent, they are automatically `[CONFIRMED]`
Tier 1.

**Known Corndel competitors to consider** (assess fit to this specific opportunity —
do not include automatically):

- **QA Ltd** ← battlecard intelligence available in `references/battlecards.md`
- **Multiverse** ← battlecard intelligence available in `references/battlecards.md`
- **Cambridge Spark** ← battlecard intelligence available in `references/battlecards.md`
- Babcock International
- Capita / Capita Learning
- Reed Learning / Reed in Partnership
- BPP Professional Education
- Kaplan
- FDM Group
- Baltic Apprenticeships
- Corndel's sector-specific local rivals (prompt the user if you don't have this)

If the user names competitors not on this list, include them and profile them.

---

## Step 4 — Profile each Tier 1 and Tier 2 competitor

For each competitor in Tier 1 and Tier 2, produce the following profile.

**For QA, Multiverse, and Cambridge Spark:** read `references/battlecards.md` first
and draw directly from the internal intelligence there. Do not rely on general
knowledge when specific Corndel battlecard data is available.

**For all other competitors:** use what is known from public sources, sector
knowledge, and any sales intel provided by the user. Apply evidence tags to every
factual claim (see below). Where knowledge is limited, leave the field blank and
flag it explicitly — do not fill gaps with plausible-sounding guesses.

### Evidence tags for competitor profile fields

Every factual claim in a competitor profile must carry one of:
- `[BC]` — sourced from Corndel's internal battlecard (`references/battlecards.md`)
- `[PUBLIC]` — sourced from a publicly accessible document; note the source
- `[ACCOUNT]` — sourced from account team intelligence or CRM notes
- `[INFERRED]` — reasonably derived from known facts; label the basis
- `[UNKNOWN]` — not known; field left blank or explicitly flagged

Do not omit the tag to make output look cleaner. A claim without a tag is a claim
without a source — treat it as unverified and flag it.

```
### [Competitor Name]

**Confidence basis:** [CONFIRMED / PROBABLE / INFERRED / SPECULATIVE]
**Tier:** [1 / 2]
**Why they're likely to bid:** [One sentence — connection to this buyer, sector, or contract type] [evidence tag]

**Known strengths relevant to this opportunity:**
- [Strength with brief explanation of why it matters here] [evidence tag]
- [Strength] [evidence tag]
- [Or: "Limited public information available — see Intelligence gaps below"]

**Known weaknesses or vulnerabilities:**
- [Weakness — be specific, not generic. E.g. "coaching is outsourced, not delivered
  in-house" rather than "may have delivery gaps"] [evidence tag]
- [Weakness] [evidence tag]

**Past relationship with this buyer (if known):**
- [Prior awards, framework lots held, named account contacts] [evidence tag]
- [Or: "No confirmed prior relationship — [INFERRED] from sector/framework positioning"]

**Likely response approach:**
- [How will they frame their bid?] [INFERRED or BC]
- [What questions or sections will they answer strongest?]
- [What will they probably avoid or be weakest on?]

**Win risk level:** [Low / Medium / High]
**Primary risk if they win:** [What would their win mean for Corndel]

**Intelligence gaps:**
- [List any fields above that could not be completed, which sources were checked,
  and how the gap could be filled — e.g. "Check Find a Tender for prior awards
  with this buyer", "Account team to confirm via sector network"]
```

For Tier 3 competitors, produce a briefer two-bullet note: why they're on the radar
and what to watch for.

---

## Step 5 — Strategic implications for Corndel

Translate the competitor profiles into concrete strategic actions for the Corndel bid.
This section is the most important — do not stop at the profiles.

For bids where QA, Multiverse, or Cambridge Spark are in the field, the battlecard
`references/battlecards.md` contains specific counter-positioning language and objection
responses that should inform this section directly.

Structure under three headings:

### 5a. Differentiation priorities
What must Corndel emphasise to stand out from the specific competitors identified?
What are the 2–3 things Corndel can credibly claim that none (or few) of the named
rivals can match? Link each to a specific competitor vulnerability.

**Standing Corndel differentiators to deploy when relevant (draw from battlecards for specifics):**
- 1:1 dedicated coaching model (ratio 1:42 vs QA 1:68, Multiverse up to 1:110)
- Double Excellent ESFA rating — only national provider rated Excellent by both learners and employers
- QAR: 75%+ achievement vs 61% (QA), 52–59% (Multiverse), 48–68% (Cambridge Spark)
- Imperial College London partnership — academic credibility and associate alumni status
- Tech-stack agnostic programmes (Google and Microsoft environments)
- Evidence-led impact measurement framework

### 5b. Anticipatory counter-positioning
What will the buyer likely hear from competitors that could undermine Corndel's position?
For each likely competitor claim, suggest how Corndel should inoculate or pre-empt it
in the response.

Example format:
> **Likely competitor claim:** "We have national delivery infrastructure across X locations"
> **Corndel's counter:** Lead with quality-per-learner data and coaching depth rather than
> volume. Reframe scale as a risk of impersonal delivery, not an advantage.

**Known competitor claims to pre-empt (from battlecards):**
- Multiverse: "We're Ofsted Outstanding" → counter with Double Excellent ESFA and 27% higher QAR
- Multiverse: "We have AI tools (Atlas)" → counter with human-led coaching that AI enhances, not replaces
- QA: "We're the approved Microsoft partner" → confirm Corndel is also an approved Microsoft provider, plus stack-agnostic
- Cambridge Spark: "We specialise in data/tech" → counter with Corndel's breadth (Data + Tech + L&M) and superior QAR

### 5c. Evaluation scoring implications
Given what competitors are likely to write, where does Corndel need to score highest
to win? Identify 2–3 evaluation criteria where competitor responses will be strong and
Corndel must not concede ground — and 1–2 criteria where Corndel can create separation.

---

## Step 6 — Produce the output

Deliver the full analysis in chat, clearly formatted.

```
## Competitor Analysis: [Opportunity / Client Name]

**Prepared:** [today's date]
**Based on:** [RFP title] + [any supplementary intel used, or "RFP signals only — validate with account team"]
**Opportunity value:** [£ or TBC]

---

### RFP Signal Summary
[Short paragraph from Step 2 — what the RFP signals about the likely competitive field]

---

### Competitor Shortlist

**Tier 1 — High probability bidders**
1. [Name] — [one-line reason] [CONFIRMED / PROBABLE / INFERRED]
2. ...

**Tier 2 — Plausible bidders**
1. [Name] — [one-line reason] [INFERRED / SPECULATIVE]
2. ...

**Tier 3 — Wildcards / watch**
1. [Name] — [one-line note] [SPECULATIVE]

---

### Competitor Profiles

[Repeat the Step 4 structure for each Tier 1 and Tier 2 competitor]

---

### Strategic Implications for Corndel

#### Differentiation priorities
[Step 5a content]

#### Anticipatory counter-positioning
[Step 5b content]

#### Evaluation scoring implications
[Step 5c content]

---

### Intelligence gaps and recommended research actions

| Competitor | Gap | Sources already checked | Recommended action |
|------------|-----|-------------------------|--------------------|
| [Name] | [What is unknown] | [Sources searched] | [How to fill — e.g. Find a Tender, account team, LinkedIn] |

---

### Recommended next actions

1. [Action with owner]
2. [Action]
3. [Action]
```

---

## Edge cases

| Situation | Handling |
|---|---|
| No RFP available — user just names the buyer | Infer from buyer sector, size, and any stated procurement approach. Flag all competitors as `[INFERRED]` and note "validate before use" prominently. |
| Incumbent is named in the RFP | Treat as Tier 1 `[CONFIRMED]` automatically. Assess re-bid risk carefully. Flag whether TUPE applies and how that affects risk scoring. |
| User names a competitor not in the known list | Include and profile. Apply evidence tags honestly; flag gaps explicitly. |
| Very limited public information on a competitor | Profile only what is known with tags. Leave unknown fields blank with an explicit note. Do not fill gaps with plausible-sounding claims — this is the highest hallucination risk in this skill. |
| Framework procurement (CCS, ESPO, YPO, etc.) | Check which providers hold relevant lots — lot holders are `[CONFIRMED]` Tier 1 on that vehicle. |
| User says "we know who we're up against" | Ask them to name the competitors. Use that as the starting point; validate with RFP signals; do not add names they've excluded without flagging it. |
| Consortium bids likely | Note consortium risk separately. Identify which competitors might partner and what that combined offer would look like. Flag as `[INFERRED]` unless confirmed. |
| Re-bid / Corndel is the incumbent | Flip the analysis: profile Corndel's vulnerabilities as a defender, then assess which challengers pose the most credible threat to each vulnerability. |
| QA, Multiverse, or Cambridge Spark named | Read `references/battlecards.md` before profiling — do not rely on general knowledge for these competitors. |
| User presses for competitor facts that are not known | State the gap clearly. Do not speculate to appear helpful. Recommend the specific research action that would fill the gap. |

---

## Reference

**Battlecard intelligence (QA, Multiverse, Cambridge Spark):** `references/battlecards.md` — read before profiling any of these three

For PDF reading: `/mnt/skills/public/pdf-reading/SKILL.md`
For DOCX reading: `/mnt/skills/public/file-reading/SKILL.md`
For the bid/no bid decision: `/mnt/skills/user/bid-no-bid/SKILL.md`
For identifying win themes using this competitive context: `/mnt/skills/user/win-themes/SKILL.md`
For drafting tender responses informed by this analysis: `/mnt/skills/user/tender-first-draft/SKILL.md`
For scoring a draft against evaluation criteria: `/mnt/skills/user/rfp-scorer/SKILL.md`
