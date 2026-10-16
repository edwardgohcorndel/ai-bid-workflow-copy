---
name: "bid-repo-pr"
description: "Commit changes to the Corndel ai-bid-workflow skills repo on a new branch and open a pull request on GitHub. Use when the user says \"commit this\", \"open a PR\", \"push my changes\", \"update the bid skills repo\", \"raise a pull request\", \"get this into the repo\", or has edited skill files and wants them version-controlled."
---

# Bid Repo PR

Take changes in the Corndel bid-skills repo, put them on a branch, and open a pull request on GitHub.

## Repo facts

- Local clone (host path): `C:\Users\HarryHopla\Downloads\corndel-bid-skills`
- Bash mount path: whatever the mount reports, typically `/sessions/<session>/mnt/corndel-bid-skills`
- Remote: `https://github.com/corndel-harryhopla/ai-bid-workflow.git`
- Default branch: `main`
- Visibility: **private**
- Contents: a Claude Code plugin marketplace (`corndel-bid-skills`) containing one plugin (`corndel-bid-management`) with the bid skill folders under `plugins/corndel-bid-management/skills/`

## Hard constraints — read before promising anything

**No credentials.** The bash sandbox is a separate Linux machine. It has git and network access to github.com, but no GitHub credentials and no access to the user's Windows credential store. It cannot push and cannot fetch from this private repo. Its home directory is wiped between sessions. All git writing happens on the user's machine, via a PowerShell block you hand them. Never claim the PR has been opened until the user confirms it. Never ask for a token, PAT, or password.

**Sandbox git is READ-ONLY. This rule is absolute.**

The sandbox cannot write to the mounted `.git` directory, and — critically — it cannot clean up after itself either. Any git command that takes the index lock will create `.git/index.lock`, fail to remove it, and leave a stale lock that breaks the user's very next `git add` with `fatal: Unable to create ... index.lock: File exists`. The sandbox cannot delete the lock afterwards; only the user can.

Never run these in the sandbox:

- `git add` — including `--dry-run`, which still takes the lock
- `git commit`, `git checkout`, `git switch`, `git restore`, `git stash`, `git reset`, `git rm`, `git mv`
- anything else that writes to the index or working tree

Safe to run in the sandbox:

- `git --no-optional-locks status --short` / `-sb`
- `git --no-optional-locks diff` and `git diff --stat`
- `git log`, `git branch`, `git rev-parse`, `git show`, `git check-ignore`

Prefix status and diff with `--no-optional-locks` so git never attempts an opportunistic index refresh.

If a stale lock does appear, tell the user to run `Remove-Item .git\index.lock` in PowerShell before continuing. Own the mistake plainly rather than describing it as a git quirk.

## Step 1 — Get access to the repo

Check whether the folder is already mounted. If not, call `mcp__cowork__request_cowork_directory` with path `C:\Users\HarryHopla\Downloads\corndel-bid-skills`.

Then establish state:

```bash
cd <mount>/corndel-bid-skills
git --no-optional-locks status -sb
git branch --show-current
git log --oneline -3
```

If the current branch is not `main`, tell the user and ask whether to continue on the existing branch or start fresh from `main`.

If there is nothing changed and nothing unpushed, say so plainly and stop. Do not invent work.

`git fetch` will fail from the sandbox with `could not read Username for 'https://github.com'`. Expected on a private repo. Do not report it as a problem; rely on local refs.

## Step 2 — Understand and summarise the change

Read the actual diff, do not guess:

```bash
git --no-optional-locks diff --stat
git --no-optional-locks diff
git --no-optional-locks status --short   # catches untracked files the diff misses
```

Read any untracked files directly.

Then tell the user in two or three sentences what changed, in plain English — "you added a new skill called X and tweaked the trigger wording on Y" — not a file listing. If anything looks unintended (stray temp files, an editor backup, a folder they may not have meant to add), flag it before going further.

If any JSON or YAML changed, validate it:

```bash
python3 -m json.tool <file> > /dev/null && echo "OK"
```

A malformed `marketplace.json` or `plugin.json` breaks installation for everyone. Never let one through unvalidated.

## Step 3 — Safety scan (hard gate)

This repo holds reusable skill logic only: prompts, criteria, templates, structure. Never live bid content, client material, or credentials.

```bash
# Credentials and tokens, added lines only
git --no-optional-locks diff -U0 | grep -E "^\+" | grep -Ei "(ghp_|github_pat_|gho_|sk-|AKIA[0-9A-Z]{16}|PRIVATE KEY|password[[:space:]]*[:=]|api[_-]?key[[:space:]]*[:=]|secret[[:space:]]*[:=]|token[[:space:]]*[:=])"

# Bid output artefacts that do not belong in a logic repo
find . -path ./.git -prune -o \( -name "*.docx" -o -name "*.xlsx" -o -name "*.pdf" \) -print
find . -path ./.git -prune -o -name "*.pptx" -print
```

Also read the changed text yourself and look for:

- Named buyers, commissioners, NHS trusts, councils, awarding bodies, or any client organisation
- Real tender reference numbers, contract values, or submission dates
- Named individuals other than the repo owner — colleagues, evaluators, client contacts
- Anything reading like drafted bid answer content rather than instructions for producing one

If you find anything in these categories, **stop**. List each finding with file and line, and ask the user to confirm removal or explicitly override. Do not generate the PowerShell block while an unresolved finding stands.

Known-good exception: `plugins/corndel-bid-management/skills/corndel-pptx/assets/corndel_template.pptx` is the Corndel branded slide template and is legitimate. Any other binary office file is suspect.

UK GDPR note. Names and contact details of colleagues or client contacts become visible to everyone in Corndel's central GitHub org if the repo moves there, and git history preserves them even after deletion. Flag personal data before it is committed and point the user to Corndel's GDPR & Data Security guidance: https://corndel.sharepoint.com/sites/Intranet/SitePages/GDPR-&-Data-Security.aspx

## Step 4 — Agree the branch name and PR title

Propose, do not impose. Branch naming:

- `skill/<slug>` — adding or substantially changing a skill
- `fix/<slug>` — correcting an error in an existing skill
- `chore/<slug>` — metadata, README, licence, .gitignore, version bumps
- `docs/<slug>` — documentation only

Slug is lowercase, hyphenated, short. Example: `skill/tender-proofread-triggers`.

PR title: one line, imperative, no trailing full stop, plain ASCII only. Avoid apostrophes and quotation marks — they are fine in the body file but the title is passed on the command line.

Show the proposed branch and title and let the user adjust before writing anything.

## Step 5 — Write the message files

Write both files into `.bidpr/` at the repo root, using the host Write tool. That folder is in `.gitignore`, so the scratch files never get committed.

If `.gitignore` does not yet contain a `.bidpr/` line, add one:

```
# Scratch files used by the bid-repo-pr skill to hold commit and PR text
.bidpr/
```

Do **not** try to write into `.git/` — it is a protected path and the write will be refused.

`C:\Users\HarryHopla\Downloads\corndel-bid-skills\.bidpr\COMMIT_MSG.txt`:

```
<type>: <short imperative summary, under 72 chars>

<one paragraph on what changed and why>

<bullet list of specific changes, if more than one>
```

Conventional-commit types: `feat`, `fix`, `docs`, `chore`, `refactor`.

`C:\Users\HarryHopla\Downloads\corndel-bid-skills\.bidpr\PR_BODY.md`:

```markdown
## What changed

<plain English, two or three sentences>

## Why

<the reason — a bug hit in real use, a new bid need, tidying metadata>

## Files touched

- `path/to/file` — what changed in it

## Checks

- [x] JSON and YAML validated
- [x] No client names, tender references, or bid content
- [x] No credentials, tokens, or keys
- [x] Skill folders still contain a valid SKILL.md with name and description frontmatter
```

Tick honestly. Leave a box unticked with a line explaining why, rather than ticking something you did not verify.

Writing to files rather than inlining text into the command is deliberate: it removes all PowerShell quote-escaping, the usual cause of these commands failing intermittently.

Then confirm the scratch folder is ignored:

```bash
git check-ignore -v .bidpr/COMMIT_MSG.txt
git --no-optional-locks status --short
```

The status output tells you what will be committed. **Do not** use `git add --dry-run` to check this — it takes the index lock and will break the user's next command.

## Step 6 — Hand over the PowerShell block

Give exactly this, with branch name and title substituted, as one copyable block:

```powershell
cd C:\Users\HarryHopla\Downloads\corndel-bid-skills
git checkout -b BRANCH_NAME
git add -A
git commit -F .bidpr/COMMIT_MSG.txt
git push -u origin BRANCH_NAME
gh pr create --base main --head BRANCH_NAME --title "PR_TITLE" --body-file .bidpr/PR_BODY.md
```

The last command prints the PR URL. Ask the user to paste it back so you can confirm success.

If they want to merge straight away and no review is needed (a solo private repo, so often true):

```powershell
gh pr merge --squash --delete-branch
git checkout main
git pull
```

Mention that merging deletes the branch and pulls main back into sync locally, so the next run starts clean.

## Step 7 — Confirm

Once the user pastes the PR URL, confirm what landed and note anything outstanding. Do not treat producing the commands as completing the job.

## Troubleshooting

**`fatal: Unable to create ... .git/index.lock: File exists`** — a stale lock, almost always left by a sandbox git command that should never have run. `Remove-Item .git\index.lock`, then re-run from `git add -A`. Acknowledge the cause rather than blaming git.

**`gh : The term 'gh' is not recognized`** — winget installed it but the open PowerShell window has a stale PATH. Close the window and open a new one. To fix in place:
```powershell
$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")
```
If a fresh window still fails, gh is usually at `C:\Program Files\GitHub CLI\gh.exe`.

**`gh auth status` says not logged in** — run `gh auth login`, choose GitHub.com, HTTPS, "Login with a web browser". One-off; the token persists in Windows Credential Manager.

**`could not read Username for 'https://github.com'`** — git ran without credentials. Expected from the sandbox. In PowerShell it means gh auth has not completed: run `gh auth setup-git` so gh acts as git's credential helper.

**Branch already exists** — `git checkout BRANCH_NAME` instead of `-b`, or pick a new slug.

**Push rejected, remote has moved ahead** — `git pull --rebase origin main`, then push again.

**Nothing to commit after `git add -A`** — already committed. Check `git log origin/main..HEAD`; if commits exist, skip to the push line.

**`gh pr create` says no commits between main and the branch** — the commit step failed silently. Check `git log --oneline -1`.

## Never do

- Run any index-writing git command in the sandbox (see the read-only rule above)
- Ask for, accept, or store a GitHub token, password, or PAT
- Claim a PR has been opened before the user confirms it
- Write into `.git/`
- Commit `.docx`, `.xlsx`, `.pdf` or unexpected `.pptx` files, or any client-identifying content
- Force-push, or rewrite history on `main`
- Skip the safety scan because the change looks small

