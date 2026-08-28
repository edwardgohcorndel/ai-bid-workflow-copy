---
name: "corndel-bid-content-sources"
description: "The single source of truth for where Corndel's bid content lives on SharePoint — the Tender Response Library, the Successful Tender Responses folder, and the wider tender archive. Read this whenever a bid task needs real Corndel evidence: boilerplate, past winning responses, proof points, credentials, curriculum content, case studies or employer testimonials. Trigger on \"where is the tender response library\", \"find our past bids\", \"what have we said before about\", \"get me the boilerplate\", \"find a previous response on\", or whenever another bid skill needs grounding content and the location is unclear. Also read before writing anything back to the library, to avoid writing to a stale copy."
---

# Corndel bid content sources

The authoritative locations for Corndel's bid content. Any skill that needs real evidence —
boilerplate, proof points, credentials, curriculum detail, case studies, testimonials — retrieves
it from here.

Access everything with the **Microsoft 365 connector**: `sharepoint_search`,
`sharepoint_folder_search`, then `read_resource` on the returned URI. To write, use
`sharepoint_update_file` or `sharepoint_upload_file`.

**Do not use local snapshot files.** Older versions of the bid skills referenced weekly-refreshed
local markdown snapshots under a session-specific `outputs` path. Those paths change between
sessions and the files go stale. Always retrieve live from SharePoint.

---

## 1. Tender Response Library

Approved boilerplate and reusable content. The starting point for most drafting.

**Link:**
`https://corndel.sharepoint.com/:w:/r/Marketing%20and%20Sales/_layouts/15/Doc.aspx?sourcedoc=%7BA529D225-6194-4BFF-BCD0-D3531A86E836%7D&file=Tender%20Response%20Library.docx&nav=eyJjIjoxOTg4MDk4NzQ4fQ&action=default&mobileredirect=true`

**Resolved path:**
`Marketing and Sales > Shared Documents > 05. Tenders > 05. Tender Response Library > Tender Response Library.docx`

**Retrieve:**
```
sharepoint_search(query="Tender Response Library", fileType="docx")
```
Take the result whose `webUrl` contains `05. Tenders/05. Tender Response Library/`.

### ⚠️ Decoy warning

This title returns many stale copies. Reading from one produces out-of-date content; **writing to
one silently loses the update.** Known decoys:

- Per-bid snapshots: `05. Tenders/NHS Tenders/<client>/Tender Response Library.docx`,
  `05. Tenders/Ministry of Defence/<bid>/Supporting Info/Tender Response Library.docx`
- Personal OneDrive copies: `corndel-my.sharepoint.com/personal/<user>/Documents/...`, including
  `Microsoft Copilot Chat Files/Tender Response Library.docx` and numbered duplicates
  `Tender Response Library (1).docx`, `(2)` and so on
- A separate `Tender Response Library - Emails to reviewers.docx`, which is correspondence, not
  content

Always confirm the `05. Tender Response Library` path **and** check `lastModifiedDateTime` before
using or writing. State which file you are using.

### Known structure

Use these headings to target retrieval rather than reading the whole document:

- Common bid questions
- Executive summary / company overview
- Proposed solution
- Awards
- Curriculum content by standard — Leadership and Management, Data, AI
- Added value and innovation — value-added services, use of technology in tenders

---

## 2. Successful tender responses

Confirmed wins. **This is the style benchmark** — content that has already scored well with a real
evaluator outranks untested boilerplate.

**Link:**
`https://corndel.sharepoint.com/Marketing%20and%20Sales/Shared%20Documents/Forms/AllItems.aspx?id=%2FMarketing%20and%20Sales%2FShared%20Documents%2F05%2E%20Tenders%2F11%2E%20Successful%20tender%20responses&viewid=b311671f%2D62cf%2D490c%2Dbf2c%2De30a3e389590`

**Resolved path:**
`Marketing and Sales > Shared Documents > 05. Tenders > 11. Successful tender responses`

**Retrieve:**
```
sharepoint_folder_search(name="Successful tender responses")
```
Then `read_resource` on the folder URI to list contents.

**Prefer the `Markdown versions` subfolder.** It holds
`Successful tender responses in markdown.zip`, which parses faster and searches more reliably
than .docx.

Everything here is treated as a confirmed win by the bid skills. Only genuine wins should be
filed here.

---

## 3. Wider tender archive

`Marketing and Sales > Shared Documents > 05. Tenders` holds per-client and per-sector folders,
including an `NHS Tenders` subfolder. Valuable for close-match precedent: same apprenticeship
standard, same sector, same buyer type.

**Outcomes here are mixed** — wins, losses and abandoned drafts sit side by side, and some
documents are explicitly marked as internal drafts not for submission. Treat as a content source
only, never as a style benchmark, and check for draft markings before reusing anything.

**Search by subject:**
```
sharepoint_search(query="<client name> <subject>", fileType="docx")
```

---

## Retrieval order

1. **Successful tender responses** — confirmed wins, closest match first
2. **Tender Response Library** — approved boilerplate for anything the wins don't cover
3. **Wider archive** — sector or standard-specific precedent
4. **Ask the user** — only if the connector is unavailable

---

## Rules

- **Never invent Corndel facts.** Percentages, achievement rates, award names, client names,
  contract values, accreditations, named individuals and dates must come from retrieved content or
  be marked `[PLACEHOLDER: description]`.
- **Log provenance.** Record the source filename, SharePoint location, section and win status for
  every chunk used, and surface it in any output summary.
- **Check the vintage.** Achievement rates, award years and headcounts age. Flag anything that
  looks more than a year old and recommend verification. A stale figure recycled into a bid
  becomes a false contractual claim when the response document forms a contract schedule.
- **Surface contradictions.** If two retrieved documents give different figures for the same
  thing, tell the user and use a placeholder until they confirm. Do not quietly pick one.
- **Confirm before writing.** State the full path of the file you are about to update, and that
  you have verified it is the master, before writing.
- **If the connector is unavailable**, say so plainly and ask for uploads. Do not substitute
  invented content, and do not report a retrieval or write as successful when it was not.

---

## UK GDPR

Bid content routinely contains personal data. Before reusing or storing it:

- **Anonymise learner case studies.** Apprentice details are personal data, and in health or
  care settings may be special category data.
- **Named client referees** — contact names, job titles, email addresses and phone numbers need
  consent and a lawful basis before being shared with a buyer, and should not sit in reusable
  boilerplate.
- **Staff CVs and qualification certificates** requested by buyers are personal data belonging to
  employees, not the company.

Check the Corndel GDPR and Data Security policy before handling any of the above:
`https://corndel.sharepoint.com/sites/Intranet/SitePages/GDPR-&-Data-Security.aspx`

