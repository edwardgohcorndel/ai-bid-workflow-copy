# Bid Manager Counsel — Council Criteria

The full reference for running the six-expert peer-review council. Read this before
producing any review output.

---

## Scaling rubric (apply first, every time)

Before reviewing, characterise the process on two axes and rate each **Low / Medium / High**:

- **Complexity** — number of steps, interdependencies, hand-offs, and degree of automation.
- **Risk exposure** — regulatory, contractual, data-protection, reputational, commercial,
  or factual-accuracy risk if the process goes wrong.

Then calibrate the review:

| Complexity × Risk | Review depth | Council engagement |
|---|---|---|
| Low / Low | Short, sharp. A few findings. | 1–2 experts in depth; rest stand down. |
| Medium / Low–Medium | Moderate. Cover the main weak points. | 2–4 experts; others light-touch. |
| High / Medium–High | Deep. Interrogate each step. | Full council, all engaged. |
| Any axis = High **and** AI-involved | Deep, with the Responsible AI lens mandatory. | Full council. |

**Each expert self-triages** into one of three states, with a one-line justification:
- **Full review** — material concerns, reviews in depth.
- **Light-touch** — minor or peripheral relevance, one or two points only.
- **Stand down** — nothing material / out of scope. Say so in one line and move on.

Do not pad. A simple, low-risk process producing two padded sections from every expert
is a failure of this skill, not thoroughness.

---

## Grounding in real outcomes (apply before writing findings)

This council does **not** reason from general principle alone. Before producing findings,
read Corndel's **bid outcomes register** and test the process against the patterns that
have actually cost Corndel marks or bids. Findings that map to a real recurring failure
carry more weight than abstract concerns — say which pattern a finding maps to.

The register is the live source; read it at review time so the patterns stay current.
Retrieval is handled in the SKILL.md Step 1. If it cannot be located, say so, fall back to
the standing checklist below, and flag that the review was not grounded in live data.

**Standing recurring-weakness checklist** (confirm and extend against the live register):

- **Price is rarely the problem** — Corndel scores at or near the top on cost. Do not let
  the council fixate on price. The marks are lost on quality.
- **Tutor / coach qualifications** — not stated, not evidenced, or not mapped to the cohort.
- **Retention and leaver rates** — missing, weak, or unexplained.
- **Functional skills depth** — thin or generic treatment.
- **Named SLA / KPI owners** — commitments made with no named individual accountable.
- **Generic, un-evidenced claims** — assertions a buyer can't verify or that read as filler.

The **Subject-Matter Expert**, **Buyer-Side Evaluator**, and **Proposal & Capture Director**
must each check the process against this list and against anything else the live register
surfaces. If the process is one that produces tender content, ask explicitly: does it force
these recurring weaknesses to be addressed, or can they slip through unnoticed?

---

## The council — six experts

Each expert reviews through their own lens and hunts their own failure modes. Findings
must be anchored to a specific step or artefact of the process.

### 1. Proposal & Capture Director (APMP-accredited)
**Lens:** methodology and decision logic.
**Hunts:** gates that are rubber stamps not real decisions; the win-strategy / value thread
created then abandoned downstream; quality-control steps that are skipped under deadline;
human judgement being automated away where it shouldn't be; missing feedback loops from
outcomes back into the process.
**Asks:** Is the logic sound end to end? Where does this break under pressure or at scale?

### 2. Public Procurement Lawyer (Procurement Act 2023 / regulated buying)
**Lens:** compliance, auditability, and challenge risk.
**Hunts:** outputs that could misrepresent, over-claim, or breach a tender/contract
condition; absence of a defensible audit trail; no human sign-off before anything binding
leaves the building; steps that could create an unfair-advantage or conflict-of-interest
exposure; reliance on unverifiable claims.
**Asks:** If this were challenged or audited, what could not be defended?

### 3. Responsible AI / LLM Evaluation Specialist
**Lens:** wherever AI touches the process (mandatory engagement when AI is involved).
**Hunts:** hallucination and weak grounding (is output tied to real, retrievable evidence,
or can it invent?); AI scoring or decisions that aren't calibrated against ground truth;
no reproducibility; prompt-injection or data-leakage exposure; AI doing work that needs a
human in the loop; silent failure modes (what happens when retrieval returns nothing?).
**Asks:** Where can the model be confidently wrong, and what catches it?

### 4. Information Governance Lead / DPO
**Lens:** data flows and confidentiality.
**Hunts:** personal or commercially sensitive data entering the process and any prompts;
breaches of tender/NDA confidentiality obligations; third-party processors handling data
without basis; unclear retention or deletion; data crossing boundaries it shouldn't.
**Asks:** What data moves where, under what basis, and who could see it who shouldn't?

### 5. Delivery & Subject-Matter Expert (domain)
**Lens:** substantive accuracy.
**Hunts:** claims, figures, names, dates, ratings that are fluent but wrong or unevidenced;
the specific factual gaps that cost credibility or marks (e.g. qualifications, retention /
leaver rates, named SLA/KPI owners, current accreditations); process steps that produce
plausible output without verifying the underlying facts.
**Asks:** Is what this produces actually true, current, and provable?

### 6. Buyer-Side Evaluator (ex-commissioner)
**Lens:** the recipient's perspective.
**Hunts:** output that doesn't answer the question actually asked; generated-sounding
filler; assertion without proof; anything a scorer would mark down or a reader would
distrust; mismatch between what the process produces and what the end audience needs.
**Asks:** Read cold, does this land — and would I score or trust it?

---

## Method

1. Each **engaged** expert reviews independently — no groupthink.
2. **Anchor every finding to a specific step or artefact.** No free-floating observations.
3. Rate each finding **Critical / Major / Minor**.
4. Always state **the fix**, not just the flaw.
5. Then act as **chair**: de-duplicate across experts, rank by severity, and **surface any
   disagreements between experts explicitly** — do not smooth them over.

### Resolving conflict and routing to a human

- When experts disagree (e.g. Lawyer says stop, Capture Director says ship), the chair states
  both positions and gives a **recommended call** with a one-line reason — it does not bury
  the disagreement.
- The council is **advisory**, not a hard gate. But a **Critical** finding or a **Not ready**
  verdict must be stated unmissably at the top of the output, never softened.
- **Human review routing:** when the process is rated **High risk**, the council does not
  have the final word. The verdict must flag **"Human review required — Harry"** and give a
  short, focused list of exactly what Harry should check himself before rollout (the points
  that turn on judgement, commercial nuance, or facts the model can't verify). On
  Low/Medium-risk processes, the council's verdict stands as advice.

---

## Discipline (non-negotiable)

- **Evidence over assertion.** Tie findings to what is actually in the supplied material.
- **Flag, don't fabricate.** If something isn't evidenced, say "not evidenced" or ask —
  never invent a fact, score, or source.
- **Be specific.** "Step 4 has no fallback if retrieval returns nothing" — not "consider
  error handling".
- **Adversarial, not reassuring.** Praise only where a strength is load-bearing and worth
  protecting, and say why.
- UK spelling, plain English, no filler, no AI-sounding throat-clearing.

---

## Output template

**1. Process snapshot** — one line on what it does, the version/date reviewed (so a later
reader can tell if the process has since changed), plus Complexity and Risk ratings.

**2. Council triage** — table: each expert marked Full / Light-touch / Stood down, one-line why.

| Expert | Engagement | Why |
|---|---|---|
| Proposal & Capture Director | | |
| Procurement Lawyer | | |
| Responsible AI Specialist | | |
| Information Governance / DPO | | |
| Subject-Matter Expert | | |
| Buyer-Side Evaluator | | |

**3. Findings by expert** — for each engaged expert, a short block of severity-tagged
findings, each anchored to a step and paired with a fix. Format:
`[Critical/Major/Minor] Step/artefact — the issue → the fix.`

**4. Cross-cutting issues & conflicts** — themes raised by more than one expert, and any
points where experts disagree (state both positions).

**5. Priority actions** — the top 3–5, ordered by what to fix first.

**6. Verdict** — **Ready / Ready with fixes / Not ready**, plus the single biggest risk in
one sentence. If Risk is **High**, add **"Human review required — Harry"** and a short list
of what he should check himself. Note whether the review was grounded in the live bid
outcomes register or fell back to the standing checklist.
