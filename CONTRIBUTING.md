# Contributing — how we work in this lab

This lab repo runs under the same rules as the real repo. Practice here
until the loop feels boring — then it will feel boring in the real repo
too, which is the goal. The plain-English walkthrough of everything below
is `docs/Team-Workflow-Guide.pdf` in the real repo; this file is the
condensed lab copy.

## The five rules

1. **`main` always works.** Nobody pushes to `main` directly — changes
   arrive only by pull request. Branch protection physically blocks
   direct pushes, for everyone, including the owner.
2. **Every change starts as a GitHub Issue.** Describe it, then **assign
   yourself** so nobody else starts the same work.
3. **One issue = one branch = one pull request.** Branch off a fresh
   `main`, named `<issue-number>-<short-summary>`, e.g.
   `1-fix-strap-elevation`.
4. **Tests must pass.** `python -m pytest tests -q` locally before you
   push; the robot runs the same suite plus the data-hygiene check on
   every PR and must be green before merge.
5. **Someone else reviews every change.** You never merge your own
   unreviewed work.

## Life of a change

1. Claim an issue (assign yourself). Skim open PRs for overlap.
2. Get current, then branch:
   `git switch main` → `git pull` → `git switch -c 1-fix-strap-elevation`
3. Work; commit small save-points with clear one-line messages that
   reference the issue: `Correct full-advancement strap elevation (#1)`.
4. `python -m pytest tests -q` — green before every push.
5. `git push -u origin 1-fix-strap-elevation`, then open a pull request
   whose body says `Fixes #1`, and fill in the template.
6. The robot runs; a teammate reviews. Respond to feedback with more
   commits on the same branch — the PR updates itself.
7. **Squash and merge** — the whole branch lands as one clean history
   entry, the branch is auto-deleted, and the issue closes itself.
8. Everyone re-syncs before starting anything new:
   `git switch main` → `git pull`.

## Patient data (same hard rule as the real repo)

No scan-like files, ever: `.stl`, `.ply`, `.obj`, `.zip`, `cases/`,
`work/`, `learning/`, `*.local.json`. `.gitignore` refuses them and the
robot's data-hygiene check fails any PR that tracks one. In this lab the
"scans" are fakes — the rule and the robot are real.
