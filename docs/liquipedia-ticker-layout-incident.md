# Liquipedia match-ticker layout — production failure

## What happened

- On 2026-11-28 a scheduled run failed with `Unrecognized upcoming section for MIBR`
  and exited 1. No Calendar access happened, since all team pages must parse first.
- The live MIBR page still had `h2#Upcoming_Matches` and one `.carousel-item`, but
  the item now holds a `.match-ticker-card`, not a `.match-info` block. The parser
  only looked for `.carousel-item .match-info`, so it found nothing and failed closed.
- FURIA and Legacy had no Upcoming Matches section at the time, so their (still
  valid) empty schedules did not reveal whether their pages had moved too.

## The new layout

| Field | `match-info` (old) | `match-ticker-card` (new) |
| --- | --- | --- |
| UTC time | `.match-info-countdown .timer-object[data-timestamp]` | same |
| Tournament | `.match-info-tournament-name a` | `.match-ticker-card-tournament-name a` |
| Stage | `.match-info-stage` | `.match-ticker-card__header > div` (`Round 3 - Bo1`) |
| Teams | `.match-info-opponent-row .name` | `.match-ticker-card__opponent .name` |

A ticker name holds three variants (`.team-shortname`, `.team-bracketname` and
`.team-name`, e.g. `NIP` / `Ninjas in Pyjamas`). The old layout displayed the
bracket name (`Vitality`, `G2`, `BC.Game`), so the bracket name is used. That keeps
opponent names, and so title-based adoption of existing events, consistent.

## Fix

- One card reader handles both layouts and feeds the team page parser and the
  tournament-page conflict check. Pages are evidently re-rendered one at a time,
  so both layouts must keep working.
- The ticker's trailing `- Bo<n>` is stripped from the stage. The series format is
  not part of the match identity, and format stays omitted as before.
- An item matching neither layout still fails the run as `Unrecognized`.

## Evidence

- `tests/fixtures/liquipedia-mibr-ticker.json` is the live MIBR response from
  2026-11-28, trimmed the same way as the other fixtures. It parses to MIBR vs
  Ninjas in Pyjamas, PGL Major Singapore 2026 - Round 3, 2026-11-29T06:00Z.
- The full live FURIA, Legacy and MIBR responses parse without error.
