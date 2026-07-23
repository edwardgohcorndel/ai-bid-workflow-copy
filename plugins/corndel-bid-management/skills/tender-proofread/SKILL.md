---
name: tender-proofread
description: Run a spelling, grammar, punctuation and internal-consistency check on a tender/bid/ITT response before submission. Use this skill whenever a user wants to proofread, quality-check, error-check, or do a final pass on a tender, bid, proposal or ITT response — even if they only say "check my tender for mistakes", "proofread this bid", "spelling and grammar check", "final check", "QA this response", or "check for consistency". ALWAYS use this skill when a completed or near-complete tender response document is present and the user wants it checked for errors, especially before a submission deadline. Distinct from colour-team-review and rfp-scorer (which judge persuasiveness and score against criteria) — this skill finds mechanical defects such as typos, grammar slips, punctuation, leftover placeholders, garbled or merged text, and facts that contradict each other across answers. Works on .docx, PDF and pasted text. Do not hallucinate corrections — only flag what is actually in the text.
---

# Tender Proofread & Consistency Check

A final-pass quality check for a tender/bid response. It finds the mechanical and consistency defects that lose credibility with an evaluator or, worse, disqualify a bid (a leftover `XXXX`, a wrong figure, a contradiction between two answers). It is **not** a scoring or persuasiveness review — use `rfp-scorer` or `colour-team-review` for that.

## Scope

- **Check only the scored response content** the user points to — normally the technical questions and social value questions. **Discount everything above the first scored question** (invitation text, instructions, contents page, pass/fail tables, terms) unless the user says otherwise.
- If the user names a starting point ("from Question 1 onward"), begin there.
- Report defects; **do not rewrite** unless asked. Never invent a correction — if a fact can't be verified from the text, flag it as "verify", don't guess.

## Workflow

1. **Read the document.** For .docx/PDF, extract the text (see the relevant file-reading/docx skill). Identify each scored question/section and its response cell.
2. **Run the mechanical scan** (`scripts/mechanical_checks.py`) to catch the deterministic stuff fast: placeholders, spacing/hyphenation slips, doubled words, number-format mismatches. This is a first pass, not the whole job.
3. **Read every response in full** for the things a regex can't catch: grammar, agreement, garbled/merged sentences, broken quotes, and — most importantly — **cross-question consistency**.
4. **Build the report** in the structure below.

## What to check

### A. Critical (fix-or-fail)
- **Live placeholders:** `XXXX`, `[X]`, `[X]%`, `Figure X`, `TBC`, `TBD`, `[INSERT]`, "- link", `XX`, "insert…", highlighted brackets. Any of these left in a submitted bid looks unfinished; in a pass/fail field it can disqualify.
- **Garbled / merged text:** sentences where two edits have collided (e.g. a phrase repeated then restated, an orphaned lowercase fragment mid-paragraph, a dangling dash). Common after heavy editing.
- **Broken quotes:** testimonials or learner quotes with missing/extra words, wrong pronouns, or mangled attribution. Read every quotation as a sentence — does it parse?
- **Contradictions between answers** (see Section D) that a reader would notice.

### B. Spelling / typos
- Real-word typos a spellchecker misses ("noy" for "not", "Philips" for "Phillips", "form" for "from", "manger" for "manager").
- Proper nouns, product names, standard codes, acronyms, org names — verify each is spelled and used consistently.

### C. Grammar & punctuation
- Subject–verb agreement ("mobilises and run" → "runs"; "apprentices works" → "work").
- Verb form ("this directly supporting" → "supports"), sentence fragments (no main verb).
- Hyphenation: role-based, single sign-on, two-digit, day-to-day, day one (noun) vs day-one.
- Spacing: space before a comma/full stop, missing space after "&" ("Chelsea &Westminster"), space inside "% ", double spaces, space before a hyphen ("Trust -branded").
- List punctuation: items run together without separators; mismatched colon/dash framing.
- Redundancy: "over 2,000+", stacked hedges, a word repeated in a list.

### D. Internal consistency (the distinctive, highest-value check)
Read across **all** answers and confirm the **same fact has the same value everywhere**. Build a table of every quantified or named claim and compare. Recurring dimensions to check:
- **Counts & reach** — number of learners, number of NHS/customer organisations, cohort numbers, staff/coach numbers.
- **Rates & scores** — QAR, retention, satisfaction/NPS, pass rates, ranking claims.
- **Named people & roles** — is the Account Manager / Delivery Director / sponsor / Operations Lead named consistently, and are role titles identical?
- **Timings & SLAs** — mobilisation weeks, tutor-assignment time, escalation triggers/timescales, review cadence. Flag any two answers that give different values for the same commitment.
- **Dates** — the same survey/award/inspection cited with different dates.
- **Names & terminology** — standard names ("AI and Automation Practitioner" vs "AI & Automation Practitioner"), programme/platform names, spelling of the buyer.
- **Number style** — spelled-out vs numeral for the same thing ("five case studies" vs "5"), "6-monthly" vs "six-monthly", figure formats ("+6.4pp" vs "6.4 pp" vs "6.4 percentage-point"), thousands separators, spacing around "/".
- **Duplication** — the same point/paragraph appearing twice within one answer.

If the pack includes a bid outcomes register or prior-loss feedback, also flag any **recurring weakness** the buyer previously penalised that is still present (e.g. an escalation threshold a past evaluator criticised).

## Output format

Produce a single report, in this order, only including sections that have findings:

1. **🔴 Critical** — placeholders (table: where / placeholder), garbled/merged text, broken quotes, and any contradiction a reader would catch.
2. **Spelling / typos** — bullet per item: the error → the fix, with the location.
3. **Grammar & punctuation** — bullet per item: quote the phrase → the fix, with the location.
4. **🟠 Internal consistency** — a table: *Fact | Conflicting versions (with locations)*. This is the section that most protects the bid; be thorough.
5. **Duplication / redundancy** — where the same content repeats.

Keep each finding specific and locatable (quote the exact phrase and name the question/section). End with a one-line priority note: which items are disqualification-risk (placeholders in pass/fail, contradictions) versus polish.

## Rules
- Only flag what is actually in the text. Never fabricate a correction, figure, name or source.
- Where a fix depends on a fact you can't confirm (which value is the right one), present both versions and mark it "confirm", rather than choosing.
- Don't rewrite unless asked; this skill surfaces defects. (If the user then wants fixes applied, do that as a separate step.)
- British vs American spelling: match whatever the document uses predominantly, and flag inconsistency rather than imposing one.
