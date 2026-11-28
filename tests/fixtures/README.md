Liquipedia API responses (`action=parse`, `formatversion=2`) for the FURIA, Legacy
and MIBR team pages, captured 2026-10-15. `text` is trimmed to a team-infobox
marker plus the Upcoming Matches section, with images removed. Title and page ID
are unchanged. No cookies, scripts or credentials.

FURIA and Legacy both list their derby (Thunderpick World Championship 2026,
Group B winners match); MIBR lists MIBR vs BC.Game (Stake Pulse Beat III).

`liquipedia-blast-rivals-2026-fall.json` is the BLAST Rivals Fall 2026 tournament
page, captured 2026-10-23 and trimmed to its upcoming-match carousel. It lists
Legacy vs FURIA (Group A opening match) at 1794366000 (2026-11-11 03:00Z), while
the cached FURIA team page still showed 1794362400 (02:00Z).

`liquipedia-mibr-ticker.json` and `liquipedia-pgl-singapore-2026-stage-2.json` were
captured 2026-11-28, after Liquipedia replaced `.match-info` cards with
`.match-ticker-card` (names split into short/bracket/full, stage in the card header
as "Round 1 - Bo1", tournament link text without the stage). Trimmed the same way:
team page to infobox marker plus Upcoming Matches, tournament page to its first
match-ticker carousel, images removed. MIBR lists MIBR vs 100 Thieves at 1795849200.
