# 2026-11-28 — Liquipedia match-ticker layout failed the MIBR sync

## Symptom

The calendar job failed with `Unrecognized upcoming section for MIBR`. Because every
team page has to parse before the job touches Calendar, no team was synced.

## Root cause

Liquipedia changed the team-page "Upcoming Matches" carousel from `.match-info` cards
to `.match-ticker-card` cards. The live MIBR page (`action=parse`, 2026-11-28 11:31Z)
had the `Upcoming_Matches` heading and one `.carousel-item`, but no `.match-info`.
FURIA and Legacy had nothing scheduled, so their pages had no section and still parsed.

In the new card:

| Field | Old `.match-info` | New `.match-ticker-card` |
|---|---|---|
| Time | `.match-info-countdown .timer-object[data-timestamp]` | same |
| Tournament | `.match-info-tournament-name a` | `.match-ticker-card-tournament-name a` |
| Stage | `.match-info-stage` (`Opening Matches`) | `.match-ticker-card__header > div` (`Round 2 - Bo1`) |
| Teams | `.match-info-opponent-row .name` (short name) | `.match-ticker-card__opponent .name` with `.team-shortname`, `.team-bracketname`, `.team-name` |

## Fix

`readCard` reads both layouts into the same fields. For ticker cards it strips the
`- BoN` suffix from the stage, so a best-of change does not change the fixture key,
and it uses `.team-shortname`, the name the old layout showed (`BC.Game`, `Vitality`).
That keeps titles and the calendar adoption match stable. If a name has no variants
(placeholders), its plain text is used. `resolveFromTournament` uses the same reader,
so a tournament page in either layout can still settle a conflict. Unknown layouts
still fail closed with the same error.

## Proof

- `bun test`: 38 pass. The two new ticker tests fail on the previous parser.
- `fetchMatches` on the captured live FURIA, Legacy and MIBR pages: 1 match,
  MIBR vs Imperial, PGL Major Singapore 2026 - Round 2, 2026-11-28T11:30:00Z.
