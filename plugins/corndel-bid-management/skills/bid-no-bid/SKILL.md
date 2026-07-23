---
name: bid-no-bid
description: >
  Run a structured Bid/No Bid analysis on an opportunity, tender, RFP, or contract.
  Use this skill whenever a user wants to decide whether to pursue a bid, tender,
  proposal, or contract opportunity — even if they don't use those exact words.
  Trigger on phrases like: "should we bid on this?", "is this worth pursuing?",
  "bid decision", "go/no-go", "should we respond to this RFP?", "is this a good
  opportunity for us?", "help me decide whether to bid", or any time an opportunity
  document (RFP, ITT, tender notice, contract notice) is present and the user needs
  a pursuit decision. Works with PDF, Word (.docx), and pasted text. Always produces
  a scored criteria table, a clear Bid / No Bid / Conditional Bid recommendation,
  and a set of next actions.
---

# Bid / No Bid Analyser

Produce a structured, evidence-based Bid/No Bid recommendation using Corndel's
standard scorecard. Output:
1. **Criteria scorecard** — 8 criteria scored 1–5, total out of 40
2. **Risk flags** — showstoppers and significant concerns
3. **Clear verdict** — BID / NO BID / CONDITIONAL BID with rationale
4. **Next actions** — what to do immediately if the decision is BID or CONDITIONAL BID

---

## Step 1 — Gather inputs

Check the conversation for:
- **The opportunity document** — RFP, ITT, tender notice, contract notice, or pasted summary
- **Any context about Corndel's position** — relationships, prior work, capacity, pricing history
- **Decision owner** — Director of Growth New Client Acquisition, Director of Account Management,
  or Director of Commercial Training (as appropriate)

**If no opportunity document is present**, ask the user to paste the key details or upload it.

Files may arrive as:
- **PDF** → read with `pdftotext` (check `pdffonts` first — see `/mnt/skills/public/pdf-reading/SKILL.md`)
- **DOCX** → `extract-text /mnt/user-data/uploads/<file>.docx`
- **Pasted text** → use directly from context

---

## Step 2 — Extract opportunity facts

Before scoring, extract and note:

| Field | Value |
|-------|-------|
| Client / Buyer | |
| Contract title | |
| Estimated value / budget | |
| Submission deadline | |
| Anticipated contract start | |
| Quality / Price split (award criteria) | |
| Key deliverables / scope | |
| Eligibility requirements | |

Flag any fields that are unknown — these will affect scoring.

---

## Step 3 — Score the 8 criteria

Use the exact scoring descriptors below. Score only on evidence from the opportunity
document and any context provided. If information is unavailable, score 3 and note
"insufficient information."

All 8 criteria are weighted equally. Maximum score = 40.

---

### 1. Strategy
*Does this opportunity align with our long-term goals?*

| Score | Descriptor |
|-------|-----------|
| 1 | The opportunity does not align with our strategic priorities, target markets, services, or growth plans. It may distract from more important opportunities. |
| 2 | There is limited strategic alignment. Some elements are relevant, but the opportunity is not clearly connected to our long-term direction. |
| 3 | The opportunity has reasonable strategic fit. It supports some business goals, but it is not a priority market, service, or account. |
| 4 | The opportunity strongly supports our strategic priorities, growth plans, target sectors, or service development. |
| 5 | The opportunity is highly strategic. Winning would significantly support long-term growth, strengthen our market position, open up future opportunities, or help secure a priority account/sector. |

---

### 2. Resource Availability
*Do we have the resources available to produce a strong bid without taking resource away from other important projects?*

| Score | Descriptor |
|-------|-----------|
| 1 | We do not have the capacity to produce a credible bid. Pursuing it would significantly affect other priority bids, projects, or business-critical work. |
| 2 | Resource is very stretched. We could only bid by compromising quality, delaying other work, or relying on significant last-minute input. |
| 3 | Resource is available, but there are some constraints. We can produce a reasonable bid if priorities are managed carefully. |
| 4 | We have sufficient resource available to produce a strong bid without major impact on other priorities. |
| 5 | We have strong resource availability, the right people are available, and the timeline allows us to produce a high-quality, well-considered bid. |

---

### 3. Price
*Can we do what the commissioner is looking for within the budget? What price has the client already seen?*

| Score | Descriptor |
|-------|-----------|
| 1 | The stated or expected budget is unrealistic. We cannot deliver the required scope at the price point without unacceptable compromise, loss, or risk. |
| 2 | The budget appears challenging. We may be able to respond, but only by reducing scope, accepting low margin, or making assumptions that may not be accepted. |
| 3 | The budget appears broadly workable, but there are uncertainties around scope, expectations, previous pricing, or affordability. |
| 4 | The budget is realistic for the likely scope, and we have a credible pricing approach. Any prior pricing seen by the client supports our position. |
| 5 | The budget is well aligned to the requirement, the client understands the value of our offer, and we have strong evidence that our pricing will be competitive and acceptable. |

---

### 4. Differentiators
*E.g. 1:1 coaching — what sets us apart?*

| Score | Descriptor |
|-------|-----------|
| 1 | We have no clear differentiators. Our offer is likely to look similar to or weaker than competitors. |
| 2 | We have some potential differentiators, but they are generic, unproven, or unlikely to matter strongly to the commissioner. |
| 3 | We have relevant differentiators, but they may not be unique or decisive. We can present a credible case, but it may not stand out strongly. |
| 4 | We have strong differentiators that are relevant to the client's needs and likely to improve our chances of winning. |
| 5 | We have compelling, evidence-backed differentiators that competitors are unlikely to match, and these directly address the commissioner's priorities. |

---

### 5. Customer
*Do we have a strong relationship with the client? Is this a strategic account we need to get?*

| Score | Descriptor |
|-------|-----------|
| 1 | We have no meaningful relationship with the client, limited insight into their needs, and no clear route to influence or understand the opportunity. |
| 2 | We have limited relationship or awareness. We may know the organisation, but we lack strong contacts, insight, or influence. |
| 3 | We have a reasonable relationship or some useful insight. The client may know us, but the relationship is not yet strong or strategic. |
| 4 | We have a strong relationship with relevant stakeholders, good insight into client needs, and a credible position with the account. |
| 5 | The client is a strategic account or priority target, we have strong senior relationships, clear insight into their needs, and a strong reason to believe they value our offer. |

---

### 6. Capability
*Can we fulfil the customer's requirements? Can our competitors fulfil the customer's requirements?*

| Score | Descriptor |
|-------|-----------|
| 1 | We cannot credibly meet the customer's requirements, or doing so would require significant new capability, untested delivery, or unacceptable risk. |
| 2 | We can meet some requirements, but there are important gaps, dependencies, or uncertainties. Competitors may be better placed. |
| 3 | We can meet the core requirements, but there are areas where we need to adapt, partner, clarify, or strengthen the solution. |
| 4 | We can meet the requirements well, with proven capability, relevant experience, and a strong delivery model. |
| 5 | We are exceptionally well placed to meet or exceed the requirements, with proven capability, strong evidence, and an offer that competitors may find difficult to match. |

---

### 7. Profitability
*Will the project be profitable?*

| Score | Descriptor |
|-------|-----------|
| 1 | The opportunity is unlikely to be profitable, or profitability depends on unrealistic assumptions, excessive delivery stretch, or unacceptable commercial risk. |
| 2 | Profitability is weak or uncertain. The opportunity may generate revenue but margin is likely to be low or vulnerable. |
| 3 | The opportunity appears potentially profitable, but there are uncertainties around cost, scope, volume, pricing, or delivery assumptions. |
| 4 | The opportunity is expected to be profitable with a credible margin and manageable commercial risk. |
| 5 | The opportunity is strongly profitable, commercially attractive, scalable, and likely to deliver good margin without disproportionate risk. |

---

### 8. Competition
*Do you know who we are competing against and can we win?*

| Score | Descriptor |
|-------|-----------|
| 1 | We do not understand the competitive field, have no clear route to win, or believe a competitor is strongly favoured. |
| 2 | We have limited insight into the competition. We may be able to compete, but our win probability appears low or uncertain. |
| 3 | We have some understanding of likely competitors and a reasonable chance of winning, but our advantage is not yet clear. |
| 4 | We understand the competitive landscape and have a credible route to win based on relationship, solution, price, evidence, or differentiation. |
| 5 | We have strong competitive insight and a clear, evidence-backed route to win. We know why we should beat likely competitors. |

---

## Step 4 — Check for showstoppers

Before issuing a verdict, check for disqualifying conditions. If any apply, the
recommendation must be **NO BID** regardless of the score:

- Eligibility requirement we cannot meet (certifications, turnover threshold, geography)
- Submission deadline already passed or too tight to produce a quality response
- Contract terms with uncapped liability or risk we cannot insure against
- Core deliverable completely outside our capability with no viable solution
- Conflict of interest we cannot resolve

List any showstoppers found prominently in the output.

---

## Step 5 — Calculate the verdict

**Total score = sum of all 8 criteria scores (max 40)**

**Verdict thresholds:**

| Score | Verdict |
|-------|---------|
| 28–40 (70%+) | **BID** — pursue this opportunity |
| 20–27 (50–69%) | **CONDITIONAL BID** — bid only if named conditions can be resolved |
| Below 20 (<50%) | **NO BID** — do not pursue |

A CONDITIONAL BID must name the specific conditions that need resolving before proceeding.

Also note the target win ratio context: Corndel aims for an XX% win ratio — factor
probability of success into the rationale.

---

## Step 6 — Produce the output

```
## Bid / No Bid Scorecard: [Opportunity Title]

**Client:** [name]  
**Value:** [£ or TBC]  
**Deadline:** [date]  
**Decision Owner:** [Director of Growth / Account Management / Commercial Training]  
**Quality/Price split:** [X% / X%]  
**Probability of success:** [X%]

---

### Scorecard

| Criteria | Score (1–5) | Rationale |
|----------|-------------|-----------|
| 1. Strategy | | |
| 2. Resource Availability | | |
| 3. Price | | |
| 4. Differentiators | | |
| 5. Customer | | |
| 6. Capability | | |
| 7. Profitability | | |
| 8. Competition | | |
| **TOTAL** | **XX / 40** | |

---

### Risk Flags

🚨 **Showstoppers** (if any)
- [item]

⚠️ **Significant concerns**
- [item]

ℹ️ **Watch points**
- [item]

---

### Verdict

## ✅ BID  /  ⛔ NO BID  /  🔶 CONDITIONAL BID

**[One-paragraph rationale covering the key drivers of the score, the most
significant strengths and risks, and why this verdict is appropriate.]**

**Conditions to resolve (CONDITIONAL BID only):**
1. [Specific condition]
2. ...

---

### Next Actions

1. [Specific action with owner and date]
2. [Specific action — e.g. "Confirm delivery capacity with [team] by [date]"]
3. [Specific action — e.g. "Request clarification from buyer on [ambiguous requirement]"]
4. [Assign bid owner and kick off capture plan / notify portal of no bid]
```

---

## Edge cases

- **Very sparse opportunity notice** — Note each unknown, score unknowns as 3, and recommend a pre-bid meeting or buyer clarification call before committing.
- **Re-bid / incumbent defence** — Adjust Customer and Competition scores to reflect whether the incumbent (us or a competitor) has an entrenched advantage.
- **Existing account opportunity** — Weight Customer and Strategy more heavily in the rationale; this is typically a Director of Account Management decision.
- **Quick gut-check request** — If the user says "quick take" or similar, produce the scorecard with brief one-line rationale per criterion rather than full descriptors, plus the verdict. Offer the full analysis if needed.
- **User has already scored some criteria** — Accept their scores, fill in what you can from the document, flag any criteria you couldn't score.

---

## Reference

For PDF reading: `/mnt/skills/public/pdf-reading/SKILL.md`  
For DOCX reading: `/mnt/skills/public/file-reading/SKILL.md`  
For scoring a draft proposal response: `/mnt/skills/user/rfp-scorer/SKILL.md`
