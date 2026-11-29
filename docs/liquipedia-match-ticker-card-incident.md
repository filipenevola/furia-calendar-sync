# 2026-11-29 — Liquipedia match-ticker-card layout

## What happened

- A scheduled run failed with `Unrecognized upcoming section for MIBR`.
- MIBR was the only tracked team with a match listed (MIBR vs Ninjas in Pyjamas,
  PGL Major Singapore 2026, Stage 2 Round 3, 2026-11-29 06:00Z). FURIA and Legacy
  had no Upcoming Matches section, so their pages parsed as empty schedules.

## Root cause

Liquipedia replaced the `.match-info` ticker card with `.match-ticker-card`, on team
pages and on tournament pages. `parseTeamPage` found the `Upcoming_Matches` heading
and the carousel but no `.carousel-item .match-info`, so it failed closed. Each
field moved as well:

| Field | Old `.match-info` | New `.match-ticker-card` |
| --- | --- | --- |
| Tournament link | `.match-info-tournament-name a` | `.match-ticker-card-tournament-name a` |
| Stage | `.match-info-stage` ("Opening Matches") | header `div` ("Round 3 - Bo1") |
| Opponent name | `.match-info-opponent-row .name` text | `.match-ticker-card__opponent .name`, with nested `.team-shortname`, `.team-bracketname` and `.team-name` |

## Fix

- The team and tournament parsers accept both card shapes, because cached renders
  can still serve the old markup.
- Opponent names come from `.team-bracketname`, the label the old ticker showed
  (for example "BC.Game", not "BC.Game Esports"). If it is missing, the parser uses
  `.team-name`, then the plain text.
- A trailing `Bo<n>` in the new header becomes the match format (`MD1`, `MD3`, …)
  and is left out of the stage, so the fixture key stays the same when only the
  format changes. With a format, the Calendar title gets `(MD1)` and the event
  length follows it.
- The fixture keys differ from keys built from old markup. Existing events are
  still adopted by the calendar rule for the same teams within six hours, so no
  duplicate is created.

## Evidence

- Live `action=parse` for MIBR, FURIA, Legacy and `PGL/2026/Singapore/Stage_2`
  (2026-11-29 00:31Z): MIBR parses to one match (MIBR vs Ninjas in Pyjamas, MD1,
  06:00Z); FURIA and Legacy are empty.
- New fixtures `liquipedia-mibr-2026-11-29.json` and
  `liquipedia-pgl-singapore-2026-stage-2.json` cover the team-page parse, a broken
  card failing closed, and the tournament-page settle path.
- `bun test`: 38 pass, 0 fail.
