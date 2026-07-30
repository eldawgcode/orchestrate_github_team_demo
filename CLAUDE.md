# Team rules for Claude Code sessions in this repository

This is the team's **workflow practice lab**. It follows the same rules
as the real Orchestrate MAD repo; they are non-negotiable here so that
what the team practices transfers exactly.

## Git workflow (non-negotiable)

- **Never commit to `main`.** Before editing any file, check the current
  branch; if it is `main`, create or switch to a work branch first.
- Branch names: `<issue-number>-<short-kebab-summary>`, e.g.
  `1-fix-strap-elevation`. Ask which issue the work belongs to if
  unclear; suggest opening one if none exists.
- Start new branches only from a freshly pulled `main`.
- One issue = one branch = one pull request. Don't mix unrelated changes.
- Run `python -m pytest tests -q` before every push; don't push red.
- Pull requests: imperative title, body contains `Fixes #<issue>`, PR
  template filled in. Never merge a PR — merging happens after human
  review.
- Never force-push shared branches. Never bypass CI or review.

## Patient data hygiene (hard rule, practiced here with fakes)

- Never commit or stage scan-like files: `*.stl`, `*.ply`, `*.obj`,
  `*.zip`, `cases/`, `work/`, `learning/`, `*.local.json`. If
  `git status` shows such files, leave them untracked and warn the user.
  (The robot-drill exercise stages a fake one on purpose — only on its
  own branch, never merged.)

## Project facts

- Pure-stdlib toy program; the only dependency is pytest:
  `python -m pip install pytest`.
- Tests: `python -m pytest tests -q` (use `py -3 -m ...` if `python` is
  not on PATH). Run from the repo root — the bare `pytest` command will
  not find the package.
- Demo output: `python -m madmini` prints the case-0042 titration report
  and the crew roster.
- Toy modules: `geometry.py` (strap elevation), `advancement.py`
  (titration schedule), `report.py` (case report), `roster.py` (the team
  list everyone edits in their first PR).
