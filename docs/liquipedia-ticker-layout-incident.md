# Liquipedia match ticker layout — production failure

## What happened

- A scheduled run failed with `Unrecognized upcoming section for MIBR` (2026-11-29).
- MIBR's team page still had an `Upcoming Matches` heading (MIBR vs Ninjas in Pyjamas,
  PGL Major Singapore 2026 Stage 2, Round 3, 2026-11-29 06:00Z), but no
  `.carousel-item .match-info` cards under it. The parser fails closed when a
  heading has no recognisable cards, so the run aborted before any Calendar access.
  FURIA and Legacy had no upcoming section, so only MIBR tripped it.

## Root cause

Liquipedia replaced the upcoming-match carousel with a new ticker on team **and**
tournament pages:

| | old `.match-info` | new `.match-ticker-card` |
|---|---|---|
| time | `.match-info-countdown .timer-object[data-timestamp]` | same |
| tournament | `.match-info-tournament-name a` | `.match-ticker-card-tournament-name a` |
| stage | `.match-info-stage` | `.match-ticker-card__header > div` (`Round 3 - Bo1`) |
| opponents | `.match-info-opponent-row .name` | `.match-ticker-card__opponent`, with `.team-shortname`, `.team-bracketname` and `.team-name` |

The tournament-page check that settles conflicting derby times (`resolveFromTournament`)
looked only for `.match-info`, so it would also have stopped confirming any time.

## Fix

- One `readCard` reader handles both layouts. Team pages and tournament pages use it.
- Opponent label = `.team-bracketname` (what the old carousel showed, e.g. `MIBR`,
  `BC.Game`), with a fallback to the plain `.name` text for placeholders like TBD.
- Stage drops the trailing series format (`- Bo1`), so the fixture key and the
  competition text (`PGL Major Singapore 2026 - Round 3`) don't depend on it.
- Unrecognised cards, missing tournaments and invalid opponents still fail closed.
- Keys for matches already in the Calendar may differ from the old layout's. That is
  safe: `planCalendarSync` adopts the single existing event for the same teams within
  six hours instead of creating a duplicate.
