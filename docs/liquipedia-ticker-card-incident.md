# Liquipedia ticker-card layout: production failure

## What happened

- A scheduled run failed with `Unrecognized upcoming section for MIBR` (2026-11-28).
- MIBR was the only tracked team with a listed match (PGL Major Singapore 2026,
  Stage 2 Round 3 vs Ninjas in Pyjamas, 2026-11-29 06:00Z). FURIA and Legacy had no
  Upcoming Matches section, which correctly parses as an empty schedule.

## Root cause

Liquipedia changed its match card markup. The team page still has
`h2#Upcoming_Matches` and a `.carousel-item`, but each card is now a
`.match-ticker-card` and no longer a `.match-info`:

| Field      | Old (`.match-info`)              | New (`.match-ticker-card`)                          |
|------------|----------------------------------|-----------------------------------------------------|
| Time       | `.match-info-countdown .timer-object[data-timestamp]` | unchanged                          |
| Tournament | `.match-info-tournament-name a`  | `.match-ticker-card-tournament-name a`              |
| Stage      | `.match-info-stage`              | `.match-ticker-card__header > div` ("Round 3 - Bo1") |
| Teams      | `.match-info-opponent-row .name` (one label) | `.match-ticker-card__opponent .name`, with `.team-shortname`, `.team-bracketname` and `.team-name` |

The parser found no `.match-info` and failed closed before any Calendar access.

## Fix

- One card reader handles both layouts, for team pages and for the tournament page
  that settles conflicting derby times.
- The team label is `.team-bracketname`, which is what the old layout displayed
  ("BC.Game"), so the calendar titles and the adoption of existing events by teams
  stay the same. Plain text is the fallback for placeholders such as TBD.
- The stage drops the trailing format (`- Bo1`), so a format change does not change
  the fixture key.
- Events created under the old layout get a new fixture key (the stage text
  differs). `planCalendarSync` adopts them by teams within six hours, so no
  duplicates are created.
- Fixture `tests/fixtures/liquipedia-mibr-ticker.json` is the live MIBR page from
  2026-11-28, trimmed and with images removed.
