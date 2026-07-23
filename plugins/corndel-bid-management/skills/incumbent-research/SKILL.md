---
name: incumbent-research
description: >
  Research who currently holds a contract before Corndel bids, profiling the
  incumbent's delivery model, contract history, vulnerabilities, and buyer
  relationship — to inform transition narrative and differentiation strategy.
  Use whenever the team needs to know who currently delivers a contract, or
  when the incumbent is mentioned or implied in an RFP. Trigger on: "who has
  this contract?", "who is the current provider?", "who are we displacing?",
  "is there an incumbent?", "who do they use now?", "what's the switch risk?",
  "who holds this framework lot?", or any time an RFP/ITT is present and the
  current supplier is unknown. Works from a buyer name and contract subject
  alone. Always produces a structured Incumbent Profile — confirmed findings
  only, blank fields left blank, never hallucinated, always sourced. Use
  proactively when bid-no-bid or win-themes work begins and no incumbent
  intelligence exists yet. Do not hallucinate.
---

# Incumbent Research

Identify and profile the organisation currently delivering the contract Corndel
is bidding on. This intelligence shapes the transition narrative, de-risks the
switching conversation, and informs how the bid positions Corndel as the better
choice — without dismissing or misrepresenting the current supplier.

> **Golden rule: never guess, never infer without flagging, never fill a blank
> with speculation.** A blank field is always more useful than a wrong answer.
> Every finding must be traceable to a named source. If you are not confident,
> say so explicitly.

---

## Step 1 — Gather what is already known

Check the conversation for:

- **Buyer name and contract type** — who is the buyer, and what is the scope
  being procured (e.g. "L4 Data Analyst apprenticeships", "leadership
  development", "L5 Operations Manager")?
- **RFP / ITT / tender document** — may name the incumbent directly, reference
  TUPE obligations (which confirm an incumbent exists), or contain evaluation
  language that signals how much weight is given to transition experience
- **Contract notice or procurement history** — user may already have a prior
  award notice, framework lot list, or Contracts Finder link
- **Account team knowledge** — any CRM notes, relationship context, or prior
  conversations that name or hint at the current provider
- **Bid outcomes register** — check whether Corndel has bid against this buyer
  before; a prior win or loss may name a competitor who now holds the contract

Files may arrive as:
- **PDF** → read with `pdftotext` (see `/mnt/skills/public/pdf-reading/SKILL.md`)
- **DOCX** → `extract-text /mnt/user-data/uploads/<file>.docx`
- **Pasted text** → use directly from context

If only a buyer name and contract subject are available, proceed to Step 2 —
that is sufficient to begin the research sequence.

---

## Step 2 — Search for the incumbent across public sources

Work through each source below in order. For every finding, record the source
URL and date accessed. If a source yields nothing, note that you searched it
and move on — do not fill the gap with inference.

### 2a. Find a Tender / Contracts Finder (primary source)

These are the most reliable sources for named incumbents.

Search queries to use:

```
site:find-tender.service.gov.uk "[buyer name]" "[contract subject]"
site:find-tender.service.gov.uk "[buyer name]" contract award notice
site:contractsfinder.service.gov.uk "[buyer name]" "[contract subject]" award
"[buyer name]" "contract award" "[apprenticeship standard]" site:gov.uk
```

What to look for:
- **Contract Award Notices (CANs)** — these name the winning supplier, contract
  value, and award date. A CAN from 2–5 years ago is the strongest possible
  confirmation of the current incumbent.
- **Prior Invitation to Tender or OJEU/FTS notices** — may not name the winner
  but confirm scope, lot structure, and timeline of the prior procurement
- **Framework standing offer notices** — some buyers award via frameworks
  (CCS RM, ESPO, YPO); if a framework lot holder is named, they are the de facto
  incumbent for that vehicle

If a CAN is found, **record it as confirmed** with the notice number, award
date, supplier name, and contract value. This is the highest-confidence source.

### 2b. Public sector board papers and committee minutes

For NHS trusts, local authorities, universities, and arm's-length bodies, board
papers are often public and frequently name current suppliers.

Search queries:

```
"[buyer name]" board papers "[contract subject]" provider
"[buyer name]" committee minutes "[apprenticeship]" OR "[training]" supplier
"[buyer name]" board minutes site:[buyer-domain]
```

What to look for:
- Approval papers for contract awards or renewals — frequently name the supplier
- Performance review papers — may name and assess the current provider
- Procurement strategy papers — may list current suppliers by category

### 2c. LinkedIn

LinkedIn can confirm an incumbent through supplier tagging, case study posts,
and employee job histories.

Search queries:

```
"[buyer name]" "[training provider]" LinkedIn
"[buyer name]" apprenticeship LinkedIn case study
```

What to look for:
- Buyer's LinkedIn page — tagged supplier posts, "proud to partner with" announcements
- Provider's LinkedIn page — case study posts naming the buyer, account
  manager profiles listing the buyer as a client
- Individual employee profiles — a provider's account manager listing "[buyer
  name]" as a client in their job history is a moderate-confidence signal

**Flag LinkedIn findings as "moderate confidence — not a formal public record."**
LinkedIn data can be outdated and should be corroborated where possible.

### 2d. Press releases and news

Providers often issue press releases when they win significant contracts.

Search queries:

```
"[buyer name]" "[training provider]" contract apprenticeship
"[buyer name]" "we are delighted" OR "pleased to announce" training OR apprenticeship
"[buyer name]" apprenticeship provider partnership [last 3 years]
```

What to look for:
- Press releases from the provider announcing the contract win
- News articles covering the procurement outcome
- Case studies on the provider's own website naming the buyer

### 2e. Framework lot holders

If the buyer is known to use a framework (CCS, ESPO, YPO, Bloom, HealthTrust
Europe), the lot holders on that framework are all potential incumbents.

Search queries:

```
"[framework name]" lot holders [apprenticeship standard] [year]
CCS RM[number] suppliers list
ESPO "[category]" approved suppliers
```

What to look for:
- The full list of suppliers on the relevant lot
- Whether the lot is exclusive (single supplier) or multi-supplier
- Whether the buyer has published a direct award or mini-competition result

If the framework lot is multi-supplier, the incumbent is whoever was selected
via the buyer's internal selection process — this may not be publicly available.
Flag this and note which lot holders are most plausible based on buyer sector
and contract scale.

### 2f. TUPE signals in the ITT

If TUPE (Transfer of Undertakings) is mentioned anywhere in the tender
documents, this confirms an incumbent exists with staff likely to transfer.
TUPE references sometimes include:

- A staff schedule listing current provider employees
- A named employer in the TUPE schedule
- A reference to "the current provider" without naming them

If TUPE is mentioned but no name is given, note this as **"incumbent confirmed
by TUPE reference — identity unconfirmed"** and escalate to the account team.

---

## Step 3 — Profile the incumbent (if identified)

Once the incumbent is confirmed (or plausibly identified with appropriate
caveats), build a profile using public sources. Do not profile an unconfirmed
incumbent — if identity is uncertain, note the candidate(s) with confidence
level and skip this step.

### 3a. Ofsted / ESFA data

For registered training providers, check:

- **Ofsted inspection rating** — search `"[provider name]" Ofsted report` or
  check `reports.ofsted.gov.uk`
- **ESFA achievement rate data** — published annually at
  `find-apprenticeship-training.service.gov.uk` or search
  `"[provider name]" ESFA QAR achievement rate`
- **ESFA register status** — is the provider on the Register of Apprenticeship
  Training Providers? Are there any conditions or concerns?

Record the most recent rating and date. If more than 2 years old, flag as
potentially outdated.

### 3b. Companies House

For any provider: `find.companieshouse.gov.uk`

Look for:
- Turnover and headcount (from filed accounts) — gives scale context
- Recent directors or ownership changes — signals instability or acquisition
- Any CCJs, late filings, or financial distress flags — a weakened incumbent
  is a strategic opportunity

### 3c. Provider's own website and case studies

Search: `[provider name] [buyer name] case study` or browse the provider's
"our clients" or "case studies" section.

Look for:
- Whether the buyer is featured as a named client — confirms the relationship
- What the provider claims to have delivered — may reveal scope gaps or
  performance claims that can be checked against the ITT requirements
- Any awards or certifications they promote that are relevant to this bid

### 3d. Sector reputation and news

Search: `[provider name] Ofsted OR ESFA OR review [last 3 years]`
Search: `[provider name] apprenticeship quality concerns OR issues`

Look for:
- Recent negative press, Ofsted concerns, or ESFA funding suspensions
- Any published learner complaints or employer dissatisfaction
- Leadership changes in the past 12 months — a new CEO or MD is a disruption signal

---

## Step 4 — Assess switching risk and transition implications

This step translates the raw intelligence into bid strategy. Think through the
following questions and answer only where evidence supports it:

**Switching risk factors (each increases buyer reluctance to change):**

| Factor | Signal to look for | Where to find it |
|--------|--------------------|-----------------|
| Long tenure | Contract running 5+ years, multiple renewals | CAN history, board papers |
| Large learner cohort in progress | Mid-programme learners would be disrupted | ITT background section, board papers |
| Deep integration | Incumbent named in buyer's systems, processes, or branding | Buyer website, board papers |
| Personal relationships | Named account manager, long-standing contacts | LinkedIn, press releases |
| TUPE implications | Staff transfer required | ITT TUPE schedule |
| Incumbent is re-bidding | Same provider expected to bid again | Market knowledge, framework lot status |

**Switching opportunity factors (each increases buyer openness to change):**

| Factor | Signal to look for | Where to find it |
|--------|--------------------|-----------------|
| Poor Ofsted rating | Requires improvement or Inadequate | Ofsted website |
| Low ESFA achievement rates | Below national average | ESFA data |
| Buyer dissatisfaction signals | Board papers naming issues, re-procurement within contract | Board papers, news |
| Scope gaps | ITT asks for something the incumbent clearly cannot deliver | ITT vs provider profile |
| Market testing language | ITT says "we want to explore the market" | ITT background section |
| Short incumbency | Recent award, buyer testing alternatives | CAN date |
| Price pressure | Buyer mentions cost efficiency targets | Budget docs, ITT |

---

## Step 5 — Produce the Incumbent Profile

Deliver in chat, clearly formatted. Every field that has no confirmed evidence
must be left blank. Do not substitute speculation for research.

```
## Incumbent Research Profile: [Buyer Name] — [Contract Subject]

**Prepared:** [today's date]
**Researcher note:** [any significant gaps, unavailable sources, or caveats on confidence level]

---

### Incumbent Identity

**Known incumbent:**
[Provider name — or "Not confirmed" if unresolved]

**Confidence level:**
[Confirmed (CAN or board paper) / Probable (press release or LinkedIn) /
Possible (inferred from framework lot) / Not identified]

**Source:**
[Document name, URL, and date accessed — or "Not found after searching:
Find a Tender, Contracts Finder, board papers, LinkedIn, press releases"]

**Contract reference (if known):**
[CAN notice number or contract reference — blank if not found]

**Contract value (if known):**
[£ figure from CAN or prior award — blank if not found]

**Contract start and end dates (if known):**
[From CAN or board paper — blank if not found]

**Reason for recompete (if known):**
[Natural expiry / scope change / performance / strategic review —
only if evidenced — blank if not confirmed]

---

### Incumbent Profile

**Ofsted rating (if applicable):**
[Grade, report date, and link — or "Not registered with Ofsted" or blank]

**ESFA achievement rate (if available):**
[Most recent QAR % and year — or blank]

**ESFA register status:**
[On register / conditions / suspended — or blank]

**Scale and financial health:**
[Turnover, headcount from Companies House — or blank]

**Relevant case studies or named clients:**
[Other public sector clients of similar type — or blank]

**Recent news or reputational flags:**
[Any concerning coverage, Ofsted concerns, leadership changes, or "No
significant concerns identified in public sources"]

---

### Switching Risk Assessment

**Overall switching risk:** [Low / Medium / High — only assign if evidence supports it]

**Factors increasing switching risk:**
- [Factor + evidence — or "None identified"]

**Factors increasing switching opportunity:**
- [Factor + evidence — or "None identified"]

**TUPE status:**
[TUPE confirmed in ITT / TUPE not mentioned / Unknown]

---

### Transition Narrative Implications

[3–5 bullet points linking the intelligence to specific bid writing implications.
Each bullet should name a finding and state a concrete recommendation for how the
Corndel bid should address it. Only include bullets that are based on confirmed or
probable intelligence.]

Examples of the type of insight to include (do not copy these verbatim —
produce findings from actual research):
- If incumbent has a poor Ofsted rating: position Corndel's Double Excellent ESFA
  rating as a quality upgrade, not just a like-for-like switch
- If incumbent has low QAR: quantify the achievement rate gap in the bid response
- If TUPE applies: address transition management explicitly — plan, timeline, TUPE
  coordinator role
- If long incumbent tenure: acknowledge the relationship value and frame Corndel's
  transition as building on it, not replacing it
- If no incumbent history found: this may be a new contract or an internal service
  being externalised — frame Corndel as a partner building from scratch

---

### Intelligence Gaps

[List any fields left blank above. For each gap, note:
(a) which sources were searched, and
(b) how the gap could be filled — e.g. "account team direct enquiry",
"pre-bid clarification question if permitted", "sector network intelligence"]

---

### Sources

| Source | URL | Date accessed | Confidence |
|--------|-----|---------------|------------|
| [Document or page name] | [URL] | [date] | [High / Medium / Low] |
| [Add a row for every source searched, whether it yielded findings or not] | | | |
```

---

## Step 6 — Recommend next actions

After delivering the profile, prompt the user:

- **If incumbent is confirmed with a poor quality record** → recommend this
  be built into win themes as a quality upgrade narrative; proceed to
  `/mnt/skills/user/win-themes/SKILL.md`
- **If TUPE applies** → flag for mobilisation planning and recommend the bid
  includes a named transition manager and timeline; this is a hot button
- **If incumbent is likely re-bidding** → treat them as Tier 1 in competitor
  analysis; proceed to `/mnt/skills/user/competitor-analysis/SKILL.md`
- **If switching risk is high** → recommend the bid explicitly addresses
  continuity, risk mitigation, and relationship transfer — buyers need
  permission to switch
- **If incumbent is not identifiable** → recommend escalation to account team
  and, if market engagement is permitted, a targeted question in the
  clarification round; proceed to `/mnt/skills/user/clarification-questions/SKILL.md`
- **If contract value is confirmed** → feed into commercial review and pricing
  strategy — use the prior contract value as a pricing anchor

---

## Edge cases

| Situation | Handling |
|-----------|----------|
| Incumbent named in the ITT | Record as confirmed with the ITT as source. Highest confidence — skip identity research and go straight to profiling. |
| Multiple possible incumbents (framework multi-supplier) | List all lot holders as "possible incumbents", flag that the specific selection is not public, and identify the most plausible based on buyer sector and scale. |
| Corndel is the incumbent | Flip the analysis: assess Corndel's own vulnerabilities as a defending supplier. What will challengers attack? What must the re-bid protect? Do not use this skill's normal output format — produce a "defending incumbent" brief instead. |
| Incumbent is not an apprenticeship provider | If the current delivery is internal (L&D team) or via a non-apprenticeship route, there is no external incumbent. Flag this and note it as a "new to market" opportunity with no direct displacement risk. |
| Incumbent is a university or FE college | Ofsted ratings apply differently; check the relevant inspection framework (e.g. Further Education and Skills). ESFA QAR data is still relevant. |
| Find a Tender shows no prior award | May mean: (a) the contract was below OJEU/FTS threshold and not published; (b) awarded via a framework without a standalone CAN; (c) first-time procurement. Note which explanation is most likely and flag for account team. |
| Press release exists but is several years old | Use as supporting evidence but flag that the contract may have been re-awarded since. Check for a more recent CAN. |
| Provider has been acquired or rebranded | Note the acquisition and current trading name. The incumbent relationship may be structurally different under new ownership — flag as a potential disruption signal. |
| No public information available at all | Confirm which sources were searched and note the gap. Recommend direct account team enquiry. Do not guess. |

---

## Important reminders

- **Never hallucinate a provider name.** If research yields no confirmed result,
  say so. A wrong incumbent name is worse than a blank field — it will mislead
  the bid strategy.
- **Cite every finding.** Every named provider, contract value, date, and quality
  rating must be traceable to a specific URL and access date.
- **Flag confidence levels explicitly.** A LinkedIn post is not the same as a
  Contract Award Notice. The bid team needs to know how reliable each finding is.
- **Note searches that returned nothing.** A null search result is still evidence
  — it tells the bid team which routes have been tried. Record it in the Sources
  table.
- **Do not profile unconfirmed incumbents as if they were confirmed.** If the
  incumbent is "probable" or "possible", say so at every point in the profile.

---

## Reference

For PDF reading: `/mnt/skills/public/pdf-reading/SKILL.md`
For DOCX reading: `/mnt/skills/public/file-reading/SKILL.md`
For buyer background research: `/mnt/skills/user/rfp-intelligence/SKILL.md`
For identifying all likely competitors (not just the incumbent): `/mnt/skills/user/competitor-analysis/SKILL.md`
For surfacing hot buttons from this intelligence: `/mnt/skills/user/hot-buttons/SKILL.md`
For building win themes informed by the switching narrative: `/mnt/skills/user/win-themes/SKILL.md`
For the clarification question log: `/mnt/skills/user/clarification-questions/SKILL.md`
For the bid/no-bid decision: `/mnt/skills/user/bid-no-bid/SKILL.md`
