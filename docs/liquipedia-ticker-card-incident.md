# Liquipedia match-ticker-card layout — production failure

## What happened

- A scheduled run failed with `Unrecognized upcoming section for MIBR` (2026-11-28).
- The live MIBR team page still has `h2#Upcoming_Matches` and a `.carousel`, but each
  `.carousel-item` now holds a `.match-ticker-card` instead of the `.match-info` card
  the parser looked for. Zero cards matched, so `parseTeamPage` failed closed.
- FURIA and Legacy had no upcoming section at the time, so they parsed as empty
  schedules and did not show the change. The PGL Singapore Stage 2 tournament page
  has no match carousel.

## New layout differences

- Tournament link: `.match-ticker-card-tournament-name a`. Its text is the event
  name only (`PGL Major Singapore 2026`); the href still has the section fragment
  (`/counterstrike/PGL/2026/Singapore/Stage_2#Round_1`).
- Stage: the first `div` in `.match-ticker-card__header`, with the format appended
  (`Round 1 - Bo1`). The `- BoN` suffix is removed so the fixture key stays stable if
  the format changes.
- Teams: `.match-ticker-card__opponent .name` holds three variants
  (`.team-shortname`, `.team-bracketname`, `.team-name`). Reading the whole `.name`
  text gave `MIBRMIBRMIBR`, so the parser reads `.team-name` when it exists.
- Timestamp: unchanged (`.match-info-countdown .timer-object[data-timestamp]`, UTC seconds).

## Fix

`readCard` reads either layout. `parseTeamPage` and `resolveFromTournament` both use
it, so the existing checks still apply to the new cards: valid UTC timestamp,
`/counterstrike/` tournament path, exactly two named teams including the tracked one.

Fixture keys for cards in the new layout differ from keys for the same match in the
old layout, because the stage text changed. `planCalendarSync` already adopts the
one unowned event for the same teams within six hours, so the calendar does not
get a duplicate.

## Evidence

- `tests/fixtures/liquipedia-mibr-ticker-card.json`: the live MIBR response from
  2026-11-28, trimmed the same way as the other fixtures. It holds MIBR vs 100 Thieves,
  PGL Major Singapore 2026 Round 1, 1795849800 (2026-11-28T07:10Z).
- The full live response now parses to that one match. Before the fix it threw the
  reported error.
