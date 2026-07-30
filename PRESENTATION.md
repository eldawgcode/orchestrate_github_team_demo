# Workshop run-of-show — teaching the team workflow live

Presenter notes for the ~60-minute session. Every command is meant to be
run (or said to Claude Code) exactly as written. Repo:
`https://github.com/eldawgcode/orchestrate_github_team_demo`

---

## T-30 — Pre-flight checklist

- [ ] `git switch main` + `git pull` — local main matches origin.
- [ ] `python -m pytest tests -q` → green. `python -m madmini` → report
      ends with the absurd `4.1 deg` at 10.0 mm.
- [ ] Repo page open in a browser tab: Issues #1–#12 present, draft PR
      "Add bench scan for reference" standing **red** on data-hygiene.
- [ ] Branches `10-team-name-a` and `10-team-name-b` exist on origin.
- [ ] Branch protection active (Settings → Branches shows the rule for
      `main`; or run the verify command at the bottom of this file).
- [ ] Projector font size cranked up in the terminal.

## 0:00 — Accounts and access (the audience's one-time setup)

Everyone, on their own laptop:

1. Create a free account at github.com (or sign in) and **say your
   username out loud** — presenter adds each person:
   Settings → Collaborators → Add people → **Write** access
   (or: `gh api -X PUT repos/eldawgcode/orchestrate_github_team_demo/collaborators/USERNAME -f permission=push`)
2. Each teammate opens the invite from their email or
   github.com/notifications and **accepts**.
3. While invites go around, everyone: install Git + Claude Code if
   missing, then clone and prove the setup:

   ```
   git clone https://github.com/eldawgcode/orchestrate_github_team_demo.git
   cd orchestrate_github_team_demo
   python -m pip install pytest
   python -m pytest tests -q      <- all green means you are ready
   ```

## 0:10 — The loop (README on screen)

- Scroll the README: the flowchart, then the git-history picture.
- The five rules in one breath (CONTRIBUTING.md): main always works;
  every change starts as an issue; one issue = one branch = one PR;
  tests must be green; someone else reviews.
- Point at the branch menu and the Issues tab on the repo page — same
  screens as the screenshots in the Team Workflow Guide PDF.

## 0:15 — The heart: one change, start to finish (issue #1)

Narrate: "The bench sheet says the strap sits at ~41 degrees at full
advancement. The program says 4.1. Watch the whole life of the fix."

1. **Claim** — open issue #1, Assignees → assign yourself. Nobody else
   will start it now.
2. **Branch** — `git switch main`, `git pull`,
   `git switch -c 1-fix-strap-elevation`
3. **Reproduce** — `python -m madmini` → elevation climbs 21.8 → 33.5,
   then collapses to 4.1. The room spots it.
4. **Failing test first** — add to `tests/test_geometry.py`:

   ```python
   def test_full_advancement_matches_bench_sheet():
       assert strap_elevation_angle(10.0) == 41.0

   def test_elevation_never_decreases_with_advancement():
       angles = [strap_elevation_angle(a) for a in (0.0, 2.5, 5.0, 7.5, 10.0)]
       assert angles == sorted(angles)
   ```

   `python -m pytest tests -q` → **red, on purpose**. "Now the bug can
   never come back unnoticed."
5. **Fix** — in `madmini/geometry.py`, the calibration row
   `(10.0, 4.1)` → `(10.0, 41.0)` (a slipped decimal — a one-character
   transcription error). `python -m pytest tests -q` → green.
6. **Commit & push** —
   `git add -A`
   `git commit -m "Correct full-advancement strap elevation (#1)"`
   `git push -u origin 1-fix-strap-elevation`
7. **Pull request** — open the PR on GitHub (banner appears on the repo
   page). Title: `Correct full-advancement strap elevation`. Body:
   `Fixes #1` + fill the template checkboxes. Show the **Files changed**
   tab: the exact diff a reviewer reads.
8. **The robot** — Checks tab: `pytest` and `data-hygiene` run on a
   fresh machine. Green in under a minute.
9. **Review** — a teammate (pre-arranged volunteer) opens the PR on
   their laptop: Files changed → Review changes → **Approve** with a
   comment. Point out: the merge button was LOCKED until this moment.
10. **Squash and merge** — one clean entry lands on main; the branch
    auto-deletes; issue #1 closes itself. Show `git log --oneline` after
    `git switch main` + `git pull`: history reads like a changelog.
11. **Everyone re-syncs** — the whole room runs
    `git switch main` + `git pull`, then `python -m madmini`: 41.0 deg.

## 0:35 — The robot says no (issue #9, the standing red PR)

Open the draft PR "Add bench scan for reference".

- Story: "someone helpfully committed a scan for reference." The file is
  `case_007_lower.stl` — in real life that is patient data.
- Two safety layers: `.gitignore` refused it (it took `git add -f` to
  even stage this fake), and the robot caught it anyway.
- Open the red `data-hygiene` check, read the message out loud:
  *"These files must never be committed (patient-data policy)"*.
- The merge button is locked. Fix on the branch, live:

  ```
  git switch 9-robot-drill-fake-scan
  git rm -f case_007_lower.stl
  git commit -m "Remove scan-like file - it never belonged here (#9)"
  git push
  ```

- Checks re-run → green. Then **Close pull request without merging**:
  the net change is zero; this PR should never have existed. Issue #9
  gets a closing comment: "drill complete".

## 0:40 — Nobody can push to main (30 seconds, biggest laugh)

```
git switch main
git commit --allow-empty -m "sneaky direct change"
git push
```

GitHub rejects it — protected branch, even for the owner. Clean up:

```
git reset --hard origin/main
```

## 0:42 — Merge conflict, without panic (issue #10)

Story: two people both grabbed "give the crew a real team name" —
**without assigning themselves first**. Both branches already exist.

1. Open a PR from `10-team-name-a` ("The Advancers"), get a quick
   approve, squash-merge. Fine.
2. Open a PR from `10-team-name-b` ("Splint Squad") → GitHub: **This
   branch has conflicts** — both edited the same `TEAM_NAME` line.
3. Resolve with the web editor (Resolve conflicts button): show the
   `<<<<<<<` / `>>>>>>>` markers, keep one deliberate answer (ask the
   room to vote), Mark as resolved, commit. Checks re-run; approve;
   merge.
4. Morals: a conflict is a **question, not an accident**; nothing was
   lost. And if both people had assigned themselves, the second would
   have seen the first. (Local alternative shown in CONTRIBUTING.md.)

## 0:50 — Hands-on: everyone does the loop

- Each teammate claims their own **"Add yourself to the roster"** issue
  (#2–#5), assigns themselves, and runs the full loop — by hand or by
  saying the steps to Claude Code:
  *"Pull the latest main and create a branch for issue #3."* →
  add your name (alphabetical!) → *"Run the test suite."* → commit,
  push, PR with `Fixes #3`.
- **Pair review**: each person reviews someone else's PR. Nobody merges
  their own.
- Expect: after the first roster PR merges, the next one shows
  "This branch is out of date" → press **Update branch** (that button is
  the everyday cure that keeps conflicts small).
- Early finishers: #6 (typo), #7 (friendly error), #8 (README cheat
  sheet), #12 (enforce anonymous case ids).

## 0:58 — Wrap

- `git log --oneline` on main: one reviewed, tested, issue-linked entry
  per change — upgrades you can verify.
- If something bad ever merges: `git revert` via a new PR — history is
  never rewritten, mistakes are undone in the open.
- The real repo works exactly like this, plus one extra hard rule:
  **patient data never goes to GitHub** — and you have now watched the
  robot enforce it.
- Where the rules live: `CONTRIBUTING.md`, `CLAUDE.md`, and the Team
  Workflow Guide PDF.

---

## Contingencies

- **Actions queue is slow** → keep narrating over the standing red PR
  and the merged rehearsal PR (#11) instead of waiting on a spinner.
- **No teammate available to approve** (protection requires 1 review and
  the author cannot approve their own PR) → temporarily lift admin
  enforcement, merge, restore:

  ```
  gh api -X DELETE repos/eldawgcode/orchestrate_github_team_demo/branches/main/protection/enforce_admins
  gh pr merge <PR-NUMBER> --squash --admin
  gh api -X POST repos/eldawgcode/orchestrate_github_team_demo/branches/main/protection/enforce_admins
  ```

- **Wifi dies** → whole loop works locally except push/PR: branch,
  failing test, fix, green, `git log` — narrate the GitHub half over the
  README diagrams.

## Verify protection is active (used at T-30)

```
gh api repos/eldawgcode/orchestrate_github_team_demo/branches/main/protection --jq "{checks: .required_status_checks.checks, reviews: .required_pull_request_reviews.required_approving_review_count, admins: .enforce_admins.enabled}"
```
