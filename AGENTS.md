# Agent instructions — furia-calendar-sync

## Self-healing

This repository heals itself. AI agents may merge to `main` without a human:
no approval or review is needed. A merge to `main` runs the tests and deploys
the production Job (`.github/workflows/deploy.yml`).

Sync errors reach t3fn through Slack (`src/t3.js`). The Job runs every 30
minutes, so a single bug produces a new report, and a new thread, every 30
minutes until the fix is deployed. Each thread must avoid a duplicate fix:

1. **Check for an existing fix before investigating.**
   - `git fetch origin` and read recent `origin/main` commits
     (`git log origin/main -20`). Look for one that addresses this error.
   - List open PRs and PRs merged in the last few days. Search titles, bodies
     and branches for the error text and the code involved, e.g.
     `gh pr list --state all --search "<keywords>"`.
2. **Fix already on `main`:** check that the latest `main` deploy run
   succeeded (`gh run list --branch main`). If it did, the report came from a
   run before the deploy. Change nothing and reply that it is already fixed,
   with the PR number. If the deploy failed, fix the deploy, not the code.
3. **Fix already in an open PR:** do not open another PR. Make sure the PR is
   up to date with `main`, its CI passes and it fixes the live failure, then
   merge it. Close any other open PRs for the same error as duplicates, with a
   comment naming the PR that was merged.
4. **No fix yet:** find the cause, open **one** PR with a regression test, and
   merge it (squash) when CI passes. Then close any duplicate PRs that other
   threads opened in the meantime.
5. **Re-reported after a merged fix and a successful deploy:** the fix did not
   work. Verify against the live source before changing code again.

Keep the safety rules in `README.md`: no automatic event deletion, fail closed
on unrecognized source data, respect the Liquipedia rate limit (one
`action=parse` request every 30 seconds, identifying User-Agent).
