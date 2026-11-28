# 2026-11-28 — Liquipedia match-ticker layout broke MIBR parsing

## Symptom

The run failed with `Unrecognized upcoming section for MIBR`. No team synced,
including MIBR vs Imperial Esports (PGL Major Singapore 2026, 2026-11-28 11:30Z).

## Root cause

Liquipedia re-rendered MIBR's Upcoming Matches section with a new card layout.
`parseTeamPage` only looked for `.carousel-item .match-info`, so it found a heading
with no cards it recognized and failed closed.

| | Legacy cards | Match ticker |
|---|---|---|
| Card | `.match-info` | `.match-ticker-card` |
| Tournament link | `.match-info-tournament-name a` | `.match-ticker-card-tournament-name a` |
| Stage | `.match-info-stage` | header `div`, e.g. `Round 2 - Bo1` |
| Team name | `.name` text | `.name` > `.team-shortname` / `.team-bracketname` / `.team-name` |
| UTC time | `.timer-object[data-timestamp]` | unchanged |

The PGL Singapore Stage 2 tournament page uses the same ticker cards, so
`resolveFromTournament` would also fail to settle a reschedule conflict.
FURIA and Legacy had no upcoming matches at the time, so their layout was unknown.

## Fix

Both parsers accept either layout. Ticker stage drops the `Bo<n>` suffix. A tracked
team keeps its own name if any name variant matches it. Other opponents use the
bracket name. Fixture keys for ticker cards differ from the legacy ones, but the
calendar planner already adopts an existing event with the same tracked team within
six hours, so a key change cannot duplicate an event.

## Proof

- `bun test`: 37 pass. The new ticker test fails without the fix.
- Live `fetchMatches()` (2026-11-28 ~09:40Z): success, FURIA 0, Legacy 0, MIBR 1:
  MIBR vs Imperial Esports, `PGL Major Singapore 2026 - Round 2`, 2026-11-28T11:30:00Z.
