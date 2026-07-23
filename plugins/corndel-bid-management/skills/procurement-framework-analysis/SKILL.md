---
name: procurement-framework-analysis
description: "Analyse the pros and cons of different procurement frameworks and routes to market. Use this skill whenever a user wants to understand, compare, or select a procurement vehicle, framework, or route to market. Trigger on: what framework should we use, should we go via G-Cloud, what are the options for this tender, explain this procurement route, what is the difference between a DPS and a framework, how do we get on this framework, is this a CCS framework, what does it mean if they are using a DPS, or any time a procurement notice or opportunity refers to a specific procurement route and the team needs to understand its implications for bidding, pricing, or relationship strategy. Works from a framework name, procurement notice, or buyer description. Always produces a structured pros/cons analysis with strategic implications for Corndel. Use proactively whenever a new opportunity mentions a specific procurement route and the team has not yet assessed what it means."
---

# Procurement Framework Analysis

Analyse the procurement vehicle or framework in play, explain how it works, and surface the specific strategic implications for Corndel as a bidder. Different routes to market have fundamentally different competitive dynamics, timelines, relationship requirements, and pricing expectations. The wrong read on a procurement route leads to mispriced bids, missed qualification gates, and wasted pursuit resource.

Do not produce generic procurement theory. Ground every point in what it means for this opportunity.

---

## Step 1 — Identify what is in play

Check the conversation for:

- **Framework or route name** — e.g. G-Cloud, RM6240, Crown Commercial Service (CCS) framework lot, Dynamic Purchasing System (DPS), open competition, restricted procedure, competitive dialogue, innovation partnership, direct award
- **Buyer type** — central government department, local authority, NHS, further/higher education, private sector (not subject to public procurement rules), devolved administration
- **Contract value and duration** — affects which thresholds and rules apply
- **Procurement notice or ITT** — a Find a Tender (FTS) or Contracts Finder notice will state the procedure explicitly
- **Call-off or framework competition** — is this a direct call-off, a mini-competition, or a fresh open competition?

**If the framework or route is named**, proceed directly to Step 2.

**If it is ambiguous**, ask:
1. What is the name or reference number of the framework or procurement route?
2. Who is the buying organisation?
3. What is the approximate contract value?

Do not guess the framework type. Procurement routes have different rules; misidentifying them produces incorrect analysis.

---

## Step 2 — Classify the procurement route

Identify which of the following categories applies. Then load the relevant reference file from `/mnt/skills/user/procurement-framework-analysis/references/`.

| Category | Examples | Reference file |
|---|---|---|
| **CCS Frameworks** | RM6240 (L&D), RM6187 (Management Consultancy), RM6263 (Digital Outcomes), and other Crown Commercial Service frameworks | `ccs-frameworks.md` |
| **G-Cloud / DOS / Digital Marketplace** | G-Cloud 14, Digital Outcomes and Specialists (DOS) | `digital-marketplace.md` |
| **Dynamic Purchasing System (DPS)** | Education DPS, NHS Shared Business Services DPS | `dps.md` |
| **Open / Restricted Procedure** | Direct OJEU/FTS tender, not via a framework | `open-restricted.md` |
| **Competitive Dialogue / Negotiated Procedure** | High-complexity, above-threshold contracts where the requirement is not fully defined | `competitive-dialogue.md` |
| **Direct Award / Single Source** | Existing contract extension, sole source justification | `direct-award.md` |
| **Sector-specific frameworks** | ESPO, YPO, NHS Supply Chain, Crescent Purchasing Consortium, APUC (Scotland), NEUPC, JISC | `sector-frameworks.md` |
| **Private sector / non-regulated** | Commercial tender not subject to the Procurement Act 2023 | `private-sector.md` |

> ⚠️ **Note:** UK procurement law changed significantly with the **Procurement Act 2023**, which came into force on **24 February 2025**. References to PCR 2015 (Public Contracts Regulations 2015) apply to contracts procured before that date. For new procurements from February 2025 onwards, the Procurement Act 2023 applies. If the opportunity is live now, assume the new Act governs unless otherwise stated. If unsure, flag this to the user.

> ⚠️ **[PLACEHOLDER]:** Framework-specific details (lot numbers, scope descriptions, award dates, renewal windows, supplier list sizes) should be verified against the current CCS catalogue, Contracts Finder, or the framework authority's website before use in a bid strategy conversation. Do not rely on this skill alone for up-to-date framework status.

---

## Step 3 — Produce the analysis

For the identified route, deliver a structured analysis covering the following sections. Tailor length to complexity — a G-Cloud analysis is different from a competitive dialogue analysis.

### 3.1 How it works

Explain the mechanism in plain language:
- How does a buyer access suppliers via this route?
- What are the stages? (e.g. framework award → mini-competition → call-off)
- What are the key rules or constraints for buyers and suppliers?
- Is Corndel currently on this framework? **[CHECK WITH USER — do not assume]**

### 3.2 Pros for Corndel as a bidder

Be specific. Generic pros ("reduces competition") are not useful. State *why* this route advantages Corndel or what conditions make it favourable.

Examples of specific pros to consider (not an exhaustive list):
- Reduced competition if supplier lists are small or qualification is hard to obtain
- Faster route to award if buyer is under time pressure
- Price transparency that rewards value-for-money positioning
- Relationship leverage if Corndel already holds a preferred position
- Lower bid cost if the process is lightweight (e.g. direct call-off)
- Reduced legal/compliance risk if rules are well-established

### 3.3 Cons and risks for Corndel as a bidder

Be specific. Name the real risks.

Examples to consider:
- Corndel is not (or may not be) on the framework — assess whether this is a blocker
- Price pressure: framework rates may be published and suppressed by competition
- Volume: the buyer may run a mini-competition across all lot suppliers, not just a shortlist
- Dilution: a large supplier list reduces differentiation
- Timeline: framework renewal or re-procurement creates uncertainty
- Scope restrictions: the framework lot may not cover all of what Corndel is proposing
- Compliance overhead: some frameworks impose reporting, KPI, or audit obligations

### 3.4 Strategic implications

Two to four sentences on what the route means for *how Corndel should approach this opportunity*. Cover:
- Relationship: who is the right person to engage, and when?
- Pricing: what pricing strategy does this route favour?
- Positioning: what does Corndel need to lead with to win in this vehicle?
- Timing: are there gates or windows that change the urgency of pursuit?

### 3.5 Questions to resolve

List any gaps that materially affect the analysis. These are not clarification questions for the buyer — they are internal questions the bid team needs to answer before committing to a pursuit.

Format:

```
| # | Question | Why it matters | Owner |
|---|---|---|---|
| 1 | Is Corndel currently listed on [framework name], lot [X]? | Cannot bid via this route if not on the framework | Commercial/frameworks team |
| 2 | When does this framework expire / next open for applications? | May need to join before pursuing this opportunity | [PLACEHOLDER: confirm with frameworks team] |
| 3 | ... | ... | ... |
```

---

## Step 4 — Flag integration points

At the end of the analysis, prompt the user on which other skills should run next given the route identified:

- **If framework status is uncertain** → recommend checking with the commercial team before bid/no bid
- **If a mini-competition is likely** → recommend running `/mnt/skills/user/bid-no-bid/SKILL.md` to confirm pursuit is warranted
- **If pricing is a key risk** → flag for pricing strategy review **[PLACEHOLDER: pricing skill does not yet exist — flag to bid team]**
- **If competitor landscape is unclear** → recommend `/mnt/skills/user/competitor-analysis/SKILL.md` — framework supplier lists are often public
- **If this is a new opportunity without a tender document yet** → recommend `/mnt/skills/user/rfp-intelligence/SKILL.md`

---

## Edge cases

| Situation | Handling |
|---|---|
| Framework is named but Corndel is not on it | State this clearly. Do not proceed as if bidding is an option without first confirming whether a route exists (e.g. is a new application window open, is a sub-contractor route possible?). Flag as a blocker. |
| Multiple frameworks are in play | Analyse each separately, then produce a comparison table recommending which route to prioritise and why. |
| Buyer is a private sector organisation | Private sector procurement is not governed by the Procurement Act. Different rules apply. Note this explicitly and flag that the analysis is based on commercial norms, not statutory procurement procedure. |
| Framework is expired or unknown status | Flag that framework status must be verified before any pursuit decision. Do not assume the framework is live. |
| The procurement notice mentions "competitive flexible procedure" | This is a new procedure introduced by the Procurement Act 2023. It replaces competitive dialogue and some restricted procedures. Treat as a complex/negotiated procedure and flag that this is post-February 2025 guidance. |
| User is asking about joining a framework (supplier-side) rather than bidding via one | Shift focus: explain the application process, qualification criteria, and typical timeline for the relevant framework. Note that application windows are periodic and may be closed. **[PLACEHOLDER: detailed application guidance not included in this skill — refer to CCS or framework authority directly]** |
| Devolved procurement (Scotland, Wales, Northern Ireland) | Procurement rules and framework bodies differ. Scotland uses Public Contracts Scotland (PCS) and its own frameworks (e.g. APUC, Scotland Excel). Wales uses WCCP (Welsh Government). Note the jurisdiction and flag that specific devolved rules apply. |

---

## References

- UK Government Procurement Act 2023: https://www.legislation.gov.uk/ukpga/2023/54 *(verify current guidance)*
- Crown Commercial Service framework catalogue: https://www.crowncommercial.gov.uk/agreements *(check live status)*
- Find a Tender Service (FTS): https://www.find-tender.service.gov.uk *(successor to OJEU for UK post-Brexit)*
- Contracts Finder: https://www.contractsfinder.service.gov.uk
- Digital Marketplace: https://www.digitalmarketplace.service.gov.uk

For competitor intelligence on framework supplier lists: `/mnt/skills/user/competitor-analysis/SKILL.md`
For bid/no bid decision once route is confirmed: `/mnt/skills/user/bid-no-bid/SKILL.md`
For RFP intelligence on the buying organisation: `/mnt/skills/user/rfp-intelligence/SKILL.md`
For clarification questions on route ambiguity: `/mnt/skills/user/clarification-questions/SKILL.md`

---

> **Accuracy note:** This skill works from established knowledge of UK public procurement. Framework-specific details (lot numbers, supplier counts, contract values, renewal dates) change frequently and must be verified against live sources before use in a pursuit decision. The skill will clearly label any detail it cannot confirm as **[VERIFY]** rather than stating it as fact.
