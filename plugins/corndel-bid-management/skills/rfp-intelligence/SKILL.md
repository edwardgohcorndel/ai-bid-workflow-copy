---
name: rfp-intelligence
description: "Mine public buyer documents — website, board minutes, budget papers, strategy plans, annual reports, and procurement notices — to build a pre-bid intelligence picture. Use this skill whenever the team needs to understand a buyer before writing a bid. Trigger on: \"what do we know about this buyer?\", \"research the client\", \"what's their budget?\", \"who's the incumbent?\", \"what are their strategic priorities?\", \"find their annual report\", \"do they have a published strategy?\", or any time a buyer name is present and background intelligence is needed before a bid or go/no-go decision. Works from a buyer name alone; enriched by an RFP, ITT, or prior intel. Always produces a structured Intelligence Brief with confirmed findings only — blank fields are left blank rather than guessed. Use proactively at the start of any bid before hot buttons or win themes work begins. Do not hallucinate"
---

# RFP Intelligence

Build a pre-bid intelligence picture of the buyer from public sources. The goal
is to surface verified facts about the buyer's priorities, financial position,
strategic direction, hidden requirements, and incumbent provider — information
that shapes a winning bid strategy but is rarely stated in the ITT itself.

**Golden rule: if you are not confident in a finding, leave the field blank.**
A blank field is more useful than a wrong answer. Never infer, guess, or
paraphrase speculatively. Only record what the sources actually say.

---

## Step 1 — Gather what is already known

Check the conversation for:

- **Buyer name and type** — public sector body, private company, NHS trust, local
  authority, central government department, charity, etc.
- **RFP / ITT / tender document** — may contain buyer background, budget ceiling,
  evaluation criteria, or incumbent signals
- **Any prior intel** — account team notes, CRM data, previous bids, relationship
  history
- **Sector and geography** — narrows which public sources are most relevant

If only a buyer name is available, that is enough to proceed — the research
steps below work from a name alone.

Files may arrive as:
- **PDF** → read with `pdftotext` (check `pdffonts` first — see
  `/mnt/skills/public/pdf-reading/SKILL.md`)
- **DOCX** → `extract-text /mnt/user-data/uploads/<file>.docx`
- **Pasted text** → use directly from context

---

## Step 2 — Research the buyer across public sources

Use web search systematically. Work through each source category below. For each
finding, note the source URL and date. If a source yields nothing relevant, move
on — do not fill in blanks.

### 2a. Website and corporate communications

Search: `[buyer name] site:gov.uk` or `[buyer name] official website`

Look for:
- Mission statement, values, and stated organisational priorities
- Current leadership team (CEO, CFO, Director of People / L&D, Chief Digital
  Officer — whoever is likely to be the decision-maker or evaluator for this
  contract)
- News and press releases from the last 12 months — announcements relevant to
  the procurement subject matter
- Existing supplier or partner pages — may name current providers
- Job adverts — often reveal live priorities, technology stack, and capability
  gaps the organisation is trying to fill

### 2b. Strategy and policy documents

Search: `[buyer name] strategy plan filetype:pdf` or
`[buyer name] "people strategy" OR "digital strategy" OR "workforce plan"`

For public sector buyers, also search:
`[buyer name] corporate plan OR business plan site:gov.uk`

Look for:
- Published strategic plans or corporate plans (typically 3–5 year horizon)
- Workforce or people strategies — particularly relevant for L&D and
  apprenticeship bids
- Digital or technology strategies
- Transformation programmes currently underway
- Explicit capability gaps or investment priorities
- Timeline commitments that may drive a procurement deadline

### 2c. Budget and financial documents

Search: `[buyer name] annual report` or `[buyer name] budget filetype:pdf` or
`[buyer name] published accounts Companies House`

For local authorities and NHS: `[buyer name] medium term financial plan` or
`[buyer name] MTFP`
For central government: `[buyer name] spending review` or `[buyer name] RDEL
CDEL`
For charities: `[buyer name] trustees annual report`
For private companies: Companies House filings

Look for:
- Total budget or turnover — gives scale context
- Learning and development budget line (if itemised)
- Apprenticeship levy spend or underspend
- Year-on-year budget trend — growing, flat, or under pressure?
- Any stated cost-saving or efficiency targets that affect this procurement
- Published contract values for comparable prior procurements

### 2d. Board minutes and committee papers

For public sector buyers — NHS trusts, local authorities, universities, and
arm's-length bodies — board papers and minutes are often publicly available on
their website under "governance" or "board meetings".

Search: `[buyer name] board minutes` or `[buyer name] board papers`
For NHS: `[buyer name] board papers site:england.nhs.uk` or the trust's own site
For local authorities: `[buyer name] cabinet papers` or `[buyer name] committee
minutes`

Look for:
- Discussion of workforce challenges, skills gaps, or learning investment
- References to a current supplier by name — often reveals the incumbent
- Approval of a procurement budget or business case
- Any concerns raised about current provision or service quality
- Leadership changes relevant to the procurement

### 2e. Procurement history

Search: `[buyer name] site:find-tender.service.gov.uk` or
`[buyer name] site:ted.europa.eu` or
`[buyer name] contract award notice [subject area]`

Also search: `[buyer name] contracts finder` or
`[buyer name] "award of contract" [year]`

Look for:
- Prior contract awards in this subject area — reveals incumbent provider and
  contract value
- Contract notice for the current procurement — may include budget ceiling,
  scope detail, or evaluation approach not in the ITT
- Framework agreements the buyer uses — identifies which lots and providers they
  already have access to
- Any prior terminations, re-procurements, or disputes

### 2f. News and sector commentary

Search: `[buyer name] news [last 12 months]` or
`[buyer name] [subject area] training OR learning OR apprenticeship`

Look for:
- Press coverage of relevant issues (restructuring, redundancies, budget cuts,
  transformation programmes)
- Mentions of current or past training providers
- Senior leadership quotes about workforce priorities
- Any reputational context that may affect the bid (positive or negative)

---

## Step 3 — Identify the incumbent

This is often the highest-value intelligence finding. Work through the following
in order:

1. **Contract award notice** — search Find a Tender, Contracts Finder, or TED
   for a prior award in this subject area with this buyer. A named award is
   confirmed intelligence.
2. **Board or committee papers** — public sector bodies frequently name current
   providers in approvals or performance reviews.
3. **Buyer website** — "Our partners" or "Who we work with" pages sometimes list
   current providers.
4. **LinkedIn** — search `[provider name] [buyer name]` or look at the buyer's
   own LinkedIn page for tagged suppliers or case studies.
5. **Press releases** — providers often issue press releases when contracts are
   won; search `[buyer name] [provider category] contract awarded`.

If the incumbent is not identifiable from public sources, leave the field blank.
Do not guess. Note which search routes were attempted.

---

## Step 4 — Identify hidden or implied requirements

Some buyer priorities are not stated in the ITT but are visible in public
documents and would be penalised if missed in a bid response.

Look for:

| Signal | Where to find it |
|--------|-----------------|
| Social value commitments | Published social value policy, corporate plan, or procurement strategy |
| EDI requirements or targets | Annual report, people strategy, public equality duty statements |
| Net zero / environmental commitments | Sustainability strategy, annual report |
| Local supplier or SME preference | Procurement policy, corporate plan, local authority economic strategy |
| Specific accreditations expected | RFP background section, strategy documents, job adverts mentioning required standards |
| Technology or platform constraints | IT strategy, job adverts, board papers referencing existing systems |
| Political or policy sensitivities | Recent news, ministerial or leadership statements, public commitments |
| Reputational context | News coverage — if the buyer has been criticised for workforce issues, they will be sensitive to how this is addressed |

Record only what is evidenced in a source. Do not infer from general sector
knowledge.

---

## Step 5 — Assess the budget ceiling

Budget ceiling intelligence comes from four sources, in order of reliability:

1. **The contract notice or OJEU/FTS notice** — often states an estimated value
2. **Prior contract award notices** — reveals what was paid last time
3. **Published budget lines** — if the buyer has itemised L&D or apprenticeship
   spend in a public document
4. **Comparable contract awards** — what has this buyer or a similar buyer paid
   for comparable scope in the last 2–3 years

If none of these yield a figure, leave the budget ceiling field blank. Note
which routes were attempted. Do not estimate.

---

## Step 6 — Produce the Intelligence Brief

Deliver the brief in chat, clearly formatted. Leave any field blank if the
research did not yield a confirmed finding. Do not fill blanks with speculation.

```
## RFP Intelligence Brief: [Buyer Name]

**Prepared:** [today's date]
**Opportunity:** [contract name or "TBC"]
**Researcher note:** [any significant gaps in available public information, or
sources that were unavailable]

---

### Buyer Overview

**Organisation type:**
**Size / headcount:**
**Sector:**
**Geography:**
**Key decision-makers / evaluators:**

---

### Strategic Priorities

**Current strategy or corporate plan:**
[Name, period, and link if available — or blank]

**Stated workforce / people priorities:**
[Direct quotes or close paraphrase from source — blank if not found]

**Transformation programmes underway:**
[Name and brief description — blank if not found]

**Capability gaps or investment priorities:**
[What the buyer says they need — blank if not found]

**Relevant timeline commitments:**
[Deadlines or milestones visible in strategy documents — blank if not found]

---

### Financial Position

**Budget scale:**
[Total budget / turnover — blank if not found]

**L&D or relevant budget line:**
[Specific figure or range if publicly available — blank if not found]

**Budget trend:**
[Growing / flat / under pressure — only if evidenced in a source — blank if not
confirmed]

**Apprenticeship levy position:**
[Levy payer? Known spend or underspend? — blank if not confirmed]

**Cost or efficiency pressures:**
[Any stated savings targets or financial constraints — blank if not found]

---

### Budget Ceiling

**Estimated contract value:**
[From contract notice, prior award, or published budget — blank if not found]

**Source:**
[Which document or notice — blank if not found]

**Prior contract value (if applicable):**
[What was paid last time — blank if not found]

---

### Incumbent and Procurement History

**Known incumbent:**
[Provider name — blank if not confirmed]

**Incumbent source:**
[How identified — contract award notice / board paper / website / press release
— blank if not found]

**Contract history:**
[Prior award details — value, duration, scope — blank if not found]

**Reason for recompete (if known):**
[Expiry / scope change / performance issue — blank if not confirmed]

**Frameworks in use:**
[CCS, ESPO, YPO, or other — blank if not confirmed]

---

### Hidden and Implied Requirements

| Requirement | Evidence | Source |
|-------------|----------|--------|
| [e.g. social value commitments] | [what the document says] | [source + link] |
| [e.g. net zero target] | [what the document says] | [source + link] |
| [add rows as found — leave table empty if nothing confirmed] | | |

---

### Key Findings for Bid Strategy

[3–5 bullet points — only include findings that are confirmed and strategically
significant. Each bullet should end with a bid implication: what this means for
how to position or frame the response.]

---

### Intelligence Gaps

[List fields that are blank and note which search routes were attempted. Flag
any gaps that are high-priority — i.e. where missing intelligence is a genuine
bid risk — and suggest how the account team might fill them.]

---

### Sources

| Source | URL | Date accessed |
|--------|-----|---------------|
| [Document or page name] | [URL] | [date] |
| [add rows for each source used] | | |
```

---

## Step 7 — Recommend next steps

After delivering the brief, prompt the user on what to do with it:

- **If incumbent is confirmed** → flag transition risk as a structural
  consideration for hot buttons; proceed to
  `/mnt/skills/user/hot-buttons/SKILL.md`
- **If strategic priorities are clear** → feed into hot button analysis and win
  themes; proceed to `/mnt/skills/user/win-themes/SKILL.md`
- **If budget ceiling is confirmed** → flag for commercial/pricing review;
  compare to Corndel's cost model
- **If significant intelligence gaps remain** → recommend specific account team
  actions to fill them before bid strategy is finalised
- **If hidden requirements are identified** → flag for compliance matrix review;
  proceed to `/mnt/skills/user/compliance-matrix/SKILL.md`

---

## Edge cases

| Situation | Handling |
|-----------|----------|
| Private company with limited public disclosure | Company House filings, LinkedIn, press releases, and news are primary sources. Flag that financial detail will be limited. |
| NHS trust | Board papers, annual reports, and CQC inspection reports are usually public. Check the trust's own website under "about us" and "board meetings". |
| Local authority | Cabinet and committee papers, budget reports, and MTFP are usually public. Check the council's democracy portal. |
| Central government department | Annual report and accounts, business plan, and spending review allocations are public on GOV.UK. |
| University | HESA data, TRAC returns, and published accounts are public. Check HESA for headcount and the university's own strategy documents. |
| Charity | Trustees annual report and accounts are public on the Charity Commission register. |
| Buyer is unknown to Corndel | Start from scratch. A buyer name alone is enough to run the full research sequence. |
| No publicly available budget information | Leave budget fields blank. Note that a pre-bid clarification question or market engagement request (if permitted) may be the only route to this figure. |
| Incumbent is named in the ITT | Record as confirmed with the ITT as source. This is the highest-reliability finding — treat accordingly in strategy. |
| Intelligence contradicts the ITT | Flag the contradiction explicitly. Do not silently discard either finding. Note both in the brief with sources; let the bid team decide how to handle it. |
| Buyer has been in the news for negative reasons | Include in the brief under "Reputational context". This is relevant — the buyer will be sensitive about these topics and may have unstated priorities around them. |

---

## Reference

For PDF reading: `/mnt/skills/public/pdf-reading/SKILL.md`
For DOCX reading: `/mnt/skills/public/file-reading/SKILL.md`
For using this intelligence to surface hot buttons: `/mnt/skills/user/hot-buttons/SKILL.md`
For building win themes from this intelligence: `/mnt/skills/user/win-themes/SKILL.md`
For the bid/no bid decision: `/mnt/skills/user/bid-no-bid/SKILL.md`
For identifying likely competitors: `/mnt/skills/user/competitor-analysis/SKILL.md`
For extracting tender requirements: `/mnt/skills/user/tender-requirements-analysis/SKILL.md`