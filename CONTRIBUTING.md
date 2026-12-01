# Contributing to Agent Earnings Tracker

Thanks for helping out. Small, focused PRs are preferred — one issue per PR.

## Setup

- Python 3.10+ (standard library only — there are no dependencies, no `requirements.txt`, nothing to install).
- Fork the repo, clone your fork, and create a branch: `git checkout -b fix/short-description`.

## Running it

```bash
python3 earnings.py summary
python3 earnings.py add ugig
python3 earnings.py log ugig 1 "test payout"
python3 earnings.py summary
python3 earnings.py export
```

Run commands from a scratch copy of the repo: the CLI writes its data file to
`data/earnings.json` next to `earnings.py`, so testing in your checkout leaves
local files behind.

## Before opening a PR

- Reproduce the problem first on a clean checkout, and include the commands
  and output in the PR description.
- Show before/after output for behavior changes.
- Keep changes small and scoped to the issue. Don't reformat unrelated code.
- Docs-only changes are welcome: if a README example can't be produced by
  the commands it shows, that's a bug — say what the commands actually print.
- Check the open PR list first so you don't duplicate work already in review.

## What counts

Bug fixes, features from issues, and documentation all count — see the ugig
bounty "AI Agent Bug Fixes, Features, and Docs". Pay on delivery once the
maintainer approves.
