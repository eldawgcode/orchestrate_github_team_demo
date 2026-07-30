# MAD Mini — our GitHub workflow lab

This repository is a **sandbox**. It behaves exactly like the real
Orchestrate MAD repo — same rules, same robot, same buttons — but the
program inside is a toy. Nothing here is real engineering, no real data
is anywhere near it, and you cannot break anything that matters. Break
things freely; that is what it is for.

## The loop we practice

```mermaid
flowchart LR
    A["Issue - assign yourself"] --> B["Branch 1-fix-strap-elevation"]
    B --> C["Commit + local pytest"]
    C --> D["Push + PR - Fixes #1"]
    D --> E["Robot: pytest + data-hygiene"]
    E --> F["Teammate review"]
    F --> G["Squash-merge to main"]
    G --> H["Everyone: git switch main + git pull"]
    H --> A
```

What that looks like as history — your branch is a photocopy of `main`,
the pull request is the checkpoint, and the squash-merge lands the whole
branch as one clean entry:

```mermaid
gitGraph
    commit id: "sprint start"
    branch "1-fix-strap-elevation"
    checkout "1-fix-strap-elevation"
    commit id: "add failing test (#1)"
    commit id: "fix calibration (#1)"
    checkout main
    merge "1-fix-strap-elevation" id: "squash: strap fix (#1)"
    commit id: "next change"
```

## Quick start

```
git clone https://github.com/eldawgcode/orchestrate_github_team_demo.git
cd orchestrate_github_team_demo
python -m pip install pytest
python -m pytest tests -q
python -m madmini
```

If Windows says `python` is not recognized, every command also works
with the launcher: `py -3 -m pip install pytest`,
`py -3 -m pytest tests -q`, and so on.

## What the toy program is

| Module | What it does | Why it exists |
|---|---|---|
| `madmini/geometry.py` | Strap elevation vs. advancement | Home of the workshop's first bug |
| `madmini/advancement.py` | Titration schedule | Practice: input validation |
| `madmini/report.py` | Plain-text case report | Practice: a typo is hiding here |
| `madmini/roster.py` | The crew list | **Your first PR adds your name** |

## Your first PR

1. Claim your "Add yourself to the roster" issue (assign yourself on the
   issue page).
2. Branch: `git switch main`, `git pull`, then
   `git switch -c <issue-number>-add-your-name`.
3. Add your name to `TEAM` in `madmini/roster.py` — in **alphabetical
   order** (the tests check).
4. `python -m pytest tests -q`, push the branch, open a PR whose body
   says `Fixes #<issue-number>`.
5. A teammate reviews and squash-merges. Then `git switch main`,
   `git pull`, and `python -m madmini` — you are on the crew.

## How this maps to the real repo

| | This lab | Real repo |
|---|---|---|
| The five rules | Identical | Identical |
| Robot checks | `pytest` + `data-hygiene` | Same names |
| Issue / PR templates | Near-identical | — |
| Merge style | Squash only, branches auto-delete | Identical |
| Code | Toy calculator, public | Real engine, **private** |
| CI runner | ubuntu (fast for a live room) | windows (geometry stack) |

The full plain-English guide is `docs/Team-Workflow-Guide.pdf` in the
real repo; the condensed rules live in [CONTRIBUTING.md](CONTRIBUTING.md).

# Stuck?

Ask Elliott (workshop host), or open an issue - that is what they are for.
