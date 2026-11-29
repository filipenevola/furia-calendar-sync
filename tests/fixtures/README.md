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

`liquipedia-mibr-ticker.json` (MIBR team page) and
`liquipedia-pgl-singapore-2026-stage-2.json` (PGL Major Singapore 2026 Stage 2
tournament page), both captured 2026-11-29, use Liquipedia's newer
`.match-ticker-card` layout. That layout made the sync fail with "Unrecognized
upcoming section for MIBR". MIBR lists MIBR vs Ninjas in Pyjamas (Round 3 - Bo1)
at 1795932000 (2026-11-29 06:00Z). They are trimmed the same way as the files above.
