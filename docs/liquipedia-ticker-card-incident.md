# Liquipedia match-ticker-card layout: production failure

## What happened

- A scheduled run failed with `Unrecognized upcoming section for MIBR` (2026-11-29).
- The MIBR team page still had `h2#Upcoming_Matches` and a carousel with one item
  (MIBR vs Team Liquid, PGL Major Singapore 2026, Stage 2 Round 4,
  2026-11-30 06:00Z). The item was no longer a `.match-info` card, so the parser
  found no cards and stopped safely before any Calendar access.

## Root cause

Liquipedia now renders some team-page carousels with a new `match-ticker-card`
layout:

| Field      | classic `.match-info`                       | new `.match-ticker-card`                                  |
|------------|---------------------------------------------|-----------------------------------------------------------|
| Time       | `.match-info-countdown .timer-object`       | same                                                      |
| Tournament | `.match-info-tournament-name a`             | `.match-ticker-card-tournament-name a`                    |
| Stage      | `.match-info-stage`                         | first `div` in `.match-ticker-card__header`, e.g. `Round 4 - Bo3` |
| Teams      | `.match-info-opponent-row .name` (one label) | `.match-ticker-card__opponent .name` with `.team-shortname`, `.team-bracketname` and `.team-name` |

Reading `.name` text on the new card would join all three names
(`LiquidTeam LiquidTeam Liquid`).

## Fix

- `parseTeamPage` and `resolveFromTournament` read cards in both layouts, because
  FURIA, Legacy and the tournament pages may still use the classic one.
- Ticker cards use `.team-shortname`, which is the label the classic card showed
  (`Liquid`, `Vitality`), so opponent names and calendar titles do not change.
  Placeholders without nested names keep their plain text.
- The `- Bo3` format suffix is removed from the stage, so the stage matches the
  classic card's stage-only value.
- A page whose layout changes mid-schedule can still produce a new fixture key
  (the tournament text no longer carries the group). `planCalendarSync` already
  adopts the one event with the same teams within six hours, so this updates the
  event and does not create a duplicate.
- Fixture `tests/fixtures/liquipedia-mibr-ticker.json` holds the live page captured
  on 2026-11-29, trimmed like the other fixtures.
