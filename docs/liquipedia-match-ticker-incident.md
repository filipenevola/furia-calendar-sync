# 2026-11-28 — Liquipedia match-ticker layout broke MIBR parsing

## Symptom

The calendar job failed with `Unrecognized upcoming section for MIBR`. No team synced.
MIBR vs 100 Thieves (PGL Major Singapore 2026, 2026-11-28 07:00Z) was not in Calendar.

## Root cause

Liquipedia now renders the Upcoming Matches section as `.match-ticker-card` items
instead of `.match-info`. `parseTeamPage` found the heading but no `.match-info`
items, so it failed closed. In the new card:

- the stage moved into the card header (`Round 1 - Bo1`), with no `.match-info-stage`
- the tournament link is `.match-ticker-card-tournament-name a`
- each opponent's `.name` holds short, bracket and full names (`100T`, `100 Thieves`,
  `100 Thieves`), so its plain text concatenates them

The PGL tournament page uses the same cards, so `resolveFromTournament` matched nothing.
FURIA and Legacy had no upcoming matches when this was checked, so their layout is unknown.

## Fix

Both parsers accept either layout. The opponent is the `.team-name` text when present.
That is the full name the old layout showed, so Calendar adoption by team names keeps
working. The `- BoN` suffix is removed from the stage.

## Proof

- `bun test`: 38 pass. Both new tests fail against the old parser.
- Live `bun run src/job.js --dry-run` (2026-11-28): success, 1 fixture, MIBR vs 100 Thieves
  at 2026-11-28T07:00:00Z.
