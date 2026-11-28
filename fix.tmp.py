import re
p='src/retrieval/liquipedia.js'
s=open(p).read()
old_start=s.index("export function parseTeamPage")
old_end=s.index("// Team pages are cached renders")
new='''// Liquipedia shipped two upcoming-match layouts: `.match-info` (until 2026-11) and
// `.match-ticker-card` (2026-11-28: MIBR page and tournament pages). Cached pages can
// lag a site-wide change, so both are read into the same shape.
const CARDS = '.match-info, .match-ticker-card';
function teamName($, el) {
  // New cards render short, bracket and full names together; the bracket name is what
  // the old layout showed (BC.Game, not BC.Game Esports). Placeholders keep their text.
  const bracket = $(el).find('.team-bracketname').first();
  return clean((bracket.length ? bracket : $(el)).text());
}
function readCard($, el) {
  const card = $(el);
  const timestamp = card.find('.match-info-countdown .timer-object[data-timestamp]').first().attr('data-timestamp');
  if (card.is('.match-ticker-card')) {
    const tournament = card.find('.match-ticker-card-tournament-name a').first();
    // Header is "Round 3 - Bo1": the stage, then the series format.
    const header = clean(card.find('.match-ticker-card__header > div').first().text());
    const bestOf = header.match(/(?:^|\\s-\\s)Bo(\\d)$/i);
    return {
      timestamp, tournamentPath: tournament.attr('href'), tournamentName: clean(tournament.text()),
      stage: bestOf ? clean(header.slice(0, bestOf.index)) : header, format: bestOf ? `MD${bestOf[1]}` : '',
      teams: card.find('.match-ticker-card__opponent').toArray().map(o => teamName($, $(o).find('.name').first().length ? $(o).find('.name').first() : o)),
    };
  }
  const tournament = card.find('.match-info-tournament-name a').first();
  return {
    timestamp, tournamentPath: tournament.attr('href'), tournamentName: clean(tournament.text()),
    stage: clean(card.find('.match-info-stage').text()), format: '',
    teams: card.find('.match-info-opponent-row .name').toArray().map(n => teamName($, n)),
  };
}

export function parseTeamPage(payload, team) {
  const page = payload?.parse;
  if (!page || page.title !== team.page || typeof page.text !== 'string') {
    throw new Error(`Liquipedia page identity mismatch for ${team.name}`);
  }
  const $ = load(page.text);
  if (!$('.fo-nttax-infobox').length) throw new Error(`Liquipedia team layout mismatch for ${team.name}`);
  // Liquipedia omits the section when a team has nothing scheduled.
  const heading = $('h2#Upcoming_Matches');
  if (!heading.length) return [];
  const items = heading.parent().nextAll().find('.carousel-item').find(CARDS);
  if (!items.length) throw new Error(`Unrecognized upcoming section for ${team.name}`);
  return items.toArray().map(el => {
    const { timestamp, tournamentPath, tournamentName, stage, format, teams } = readCard($, el);
    const date = parseTimestamp(timestamp);
    const competition = [tournamentName, stage].filter(Boolean).join(' - ');
    if (!tournamentPath?.startsWith('/counterstrike/') || !competition) throw new Error(`Missing tournament for ${team.name} at ${date.toISOString()}`);
    // Opponents without a page (TBD, bracket placeholders) keep their exact label.
    if (teams.length !== 2 || teams.some(t => !t) || !teams.includes(team.name)) {
      throw new Error(`Invalid Liquipedia match for ${team.name} at ${date.toISOString()}`);
    }
    return { matchId: fixtureKey({ tournamentPath, stage, teams }), url: ORIGIN + tournamentPath, competition, format, date, teams };
  });
}

'''
s=s[:old_start]+new+s[old_end:]
s=s.replace('''  const listed = new Set($('.match-info').toArray().filter(el => {
    const names = $(el).find('.match-info-opponent-row .name').toArray().map(n => clean($(n).text()).toLowerCase());
    return names.length === 2 && names.sort().join('|') === teams;
  }).map(el => $(el).find('.match-info-countdown .timer-object[data-timestamp]').first().attr('data-timestamp')));''','''  const listed = new Set($(CARDS).toArray().map(el => readCard($, el)).filter(card => {
    const names = card.teams.map(t => t.toLowerCase());
    return names.length === 2 && names.sort().join('|') === teams;
  }).map(card => card.timestamp));''')
s=s.replace("    opponent, opponentId: null, competition: reference.competition,\n    format: '',","    opponent, opponentId: null, competition: reference.competition,\n    format: reference.format || '',")
open(p,'w').write(s)
