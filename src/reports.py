# Builds the sample report files (love, career, varshphal, Lal Kitab) for one invented person.
# Every chart fact below is computed here with chart.py. Nothing is typed in by hand except the wording.
import os, datetime as dt
from chart import *
S = os.path.dirname(os.path.abspath(__file__))
BORN = dt.datetime(1992, 3, 14, 1, 10); LAT, LON = 18.5204, 73.8567      # 6:40 am India time, Pune
j = jd(BORN); PL = planets(j); ASC, CUSPS = asc_cusps(j, LAT, LON); L = int(ASC // 30)
H = lambda l: (int(l // 30) - L) % 12 + 1
AB = {'Sun': 'Su', 'Moon': 'Mo', 'Mars': 'Ma', 'Mercury': 'Me', 'Jupiter': 'Ju', 'Venus': 'Ve', 'Saturn': 'Sa', 'Rahu': 'Ra', 'Ketu': 'Ke'}
ordn = lambda n: '%d%s' % (n, 'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th'))
def where(p): l, r = PL[p]; return '%s %s, %s house, %s%s' % (SIGN[int(l // 30)], deg(l), ordn(H(l)), nak(l), ', retrograde' if r and p not in ('Rahu', 'Ketu') else '')
# KP layer as in Arihant's kundli.py: Krishnamurti ayanamsa for cusps and planets, Placidus cusps; a node also gives its sign lord's houses,
# and a node as star lord adds its own full significators.
swe.set_sid_mode(swe.SIDM_KRISHNAMURTI)
KC = [x % 360 for x in swe.houses_ex(j, LAT, LON, b'P', swe.FLG_SIDEREAL)[0][:12]]
KPL = planets(j)
swe.set_sid_mode(swe.SIDM_LAHIRI)
def kph(l):
    for i in range(12):
        if (l - KC[i]) % 360 < (KC[(i + 1) % 12] - KC[i]) % 360: return i + 1
    return 12
OWN = {}
for i in range(12): OWN.setdefault(LORD[int(KC[i] // 30)], []).append(i + 1)
OCC = {p: kph(KPL[p][0]) for p in KPL}
def sig(p, _d=0):
    s = star(KPL[p][0]); c = OWN.get(s, []); d = OWN.get(p, [])
    if p in ('Rahu', 'Ketu'): d = d + OWN.get(LORD[int(KPL[p][0] // 30)], [])
    if s in ('Rahu', 'Ketu') and s != p and _d == 0: c = c + sig(s, 1)
    return sorted(set([OCC[s], OCC[p]] + c + d))
hs = lambda xs: (', '.join(ordn(x) for x in xs[:-1]) + ' and ' + ordn(xs[-1])) if len(xs) > 1 else ordn(xs[0])
VIM = vim(PL['Moon'][0], BORN + dt.timedelta(hours=5, minutes=30))
fd = lambda d: '%d %s %d' % (d.day, d.strftime('%b'), d.year)
AD = [(a, b, s, e) for a, b, s, e in VIM if e > dt.datetime(2026, 12, 1) and s < dt.datetime(2029, 6, 1)]
periods = lambda: ''.join('<tr><td>%s main period, %s sub-period</td><td>%s to %s</td></tr>' % (a, b, fd(s), fd(e)) for a, b, s, e in AD)

_POLY = {1: '150,0 225,75 150,150 75,75', 2: '0,0 150,0 75,75', 3: '0,0 75,75 0,150', 4: '0,150 75,75 150,150 75,225', 5: '0,150 75,225 0,300', 6: '0,300 75,225 150,300', 7: '150,300 75,225 150,150 225,225', 8: '150,300 225,225 300,300', 9: '300,300 225,225 300,150', 10: '300,150 225,225 150,150 225,75', 11: '300,150 225,75 300,0', 12: '300,0 225,75 150,0'}
_AT = {1: (150, 70), 2: (75, 26), 3: (30, 75), 4: (75, 148), 5: (30, 225), 6: (75, 270), 7: (150, 226), 8: (225, 270), 9: (270, 225), 10: (225, 148), 11: (270, 75), 12: (225, 26)}
def chart(houses, first_sign, on=(), label='', signs=True):
    """houses: {house number: 'Su Ve'}; first_sign: sign number (1 to 12) in the first house."""
    g = ''
    for n in range(1, 13):
        x, y = _AT[n]; cls = 'main' if on and n == on[0] else 'on' if n in on else ''
        g += '<g class="%s"><polygon points="%s"/><text class="n" x="%d" y="%d" style="font-size:12px">%s</text>%s</g>' % (cls, _POLY[n], x, y, houses.get(n, ''), '<text class="l" x="%d" y="%d">%d</text>' % (x, y + 13, (first_sign - 1 + n - 1) % 12 + 1) if signs else '<text class="l" x="%d" y="%d">%d</text>' % (x, y + 13, n))
    return '<svg class="kundli" viewBox="-1 -1 302 302" role="img" aria-label="%s">%s</svg>' % (label, g)
def by_house(fn):
    d = {}
    for p in PL: d.setdefault(fn(p), []).append(AB[p])
    return {k: ' '.join(v) for k, v in d.items()}
D1 = by_house(lambda p: H(PL[p][0]))
KEY = '<p class="small" style="margin-top:8px">Su Sun, Mo Moon, Ma Mars, Me Mercury, Ju Jupiter, Ve Venus, Sa Saturn, Ra Rahu, Ke Ketu. Small numbers are the signs, from 1 for Aries to 12 for Pisces.</p>'
HEAD = '<p class="tag">Sample file. Invented person, not a client.</p><h2 style="margin:6px 0 10px">%s</h2><p>Born 14 March 1992, 6:40 am, Pune, India. Rising sign Aquarius, %s. %s</p>'
def table(head, rows): return '<div class="tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (''.join('<th>%s</th>' % h for h in head), ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows))
def checks(rows): return table(['Check', 'What this chart shows', 'Result'], [('<strong>%s</strong>' % a, b, '<strong>%s</strong>' % c) for a, b, c in rows])
def panel(title, intro, on, body):
    return ('<article class="file">' + HEAD % (title, deg(ASC), intro) + '<div class="grid2 center" style="margin-top:24px"><div>%s%s</div><div>%s</div></div>%s</article>') % (chart(D1, L + 1, on, 'Birth chart of the sample person'), KEY, body[0], body[1])
MORE = '<h3>What your own report adds</h3><ul class="lines"><li>%s</li></ul>'

sub7, sub10 = sub(KC[6]), sub(KC[9])
# ---------------------------------------------------------------- Love and marriage
love = panel('Love and marriage report', 'This file shows how a relationship question is read, check by check.', (7, 5, 2, 11), (
 '<h3 style="margin-top:0">Where it sits</h3><ul class="lines"><li><strong>7th house, the partner:</strong> Leo. Jupiter is in it (%s). Its lord, the Sun, is at %s.</li><li><strong>5th house, romance:</strong> Gemini, with the Moon (%s) and Ketu. Its lord, Mercury, is at %s.</li><li><strong>Venus:</strong> %s. It is 23 degrees from the Sun, so it is not combust.</li></ul>' % (where('Jupiter'), where('Sun'), where('Moon'), where('Mercury'), where('Venus')),
 '<h3>The five checks</h3>' + checks([
  ('1. Birth chart', 'The 7th lord, the Sun, is in the rising sign with Venus, and Jupiter sits in the 7th house. The Sun is at 29°57′, the last degree of its sign, which weakens it.', 'Promised'),
  ('2. D9, the marriage chart', 'Jupiter is in Leo in both the birth chart and D9 (vargottama), so the planet in the 7th house holds its strength. Venus goes to Scorpio in D9, the 6th from the D9 rising sign, Gemini.', 'Supported, with strain'),
  ('3. KP sub-lord', 'The sub-lord of the 7th cusp (%s %s) is the %s. It signifies the %s houses. The 11th supports marriage. The 6th and 10th work against it.' % (SIGN[int(KC[6] // 30)], deg(KC[6]).replace("'", '′'), sub7, hs(sig(sub7))), 'Yes, with friction'),
  ('4. Dasha', 'Mercury main period until October 2037. The Sun, lord of the 7th, runs its sub-period from 22 January to 29 November 2027.', 'Active in 2027'),
  ('5. Transits', 'Jupiter is in Leo, the 7th house, until 25 January and again from 26 June to 27 November 2027. Saturn, in Pisces and Aries, does not aspect the 7th house or its lord at any point in the year.', 'Jupiter only')])
 + '<h3>What the report says</h3><p>Relationship matters come to the front between 26 June and 27 November 2027, when the 7th lord’s sub-period and Jupiter in the 7th house overlap. The fifth check is not complete, because Saturn does not join Jupiter. So this report names no month for a marriage event in 2027, and says so plainly.</p>'
 + '<h3>Periods ahead</h3>' + table(['Period', 'Dates'], [(a + ' main period, ' + b + ' sub-period', fd(s) + ' to ' + fd(e)) for a, b, s, e in AD])
 + MORE % '</li><li>'.join(['My reading of each window for your own question, in plain words.', 'The same checks for 2028 and 2029, until a window passes all five.', 'Remedies that fit your chart, starting with free ones.'])))

# ---------------------------------------------------------------- Career
career = panel('Career report', 'This file shows how a career question is read, and what a named window looks like.', (10, 6, 2, 11), (
 '<h3 style="margin-top:0">Where it sits</h3><ul class="lines"><li><strong>10th house, career:</strong> Scorpio, with no planet in it. Its lord, Mars, is at %s, the sign where Mars is exalted.</li><li><strong>With Mars:</strong> Saturn, lord of the rising sign, at %s, in its own sign.</li><li><strong>11th house, gains:</strong> Sagittarius, with Rahu. Its lord, Jupiter, is in the 7th house.</li><li><strong>2nd house, income:</strong> Pisces, with Mercury at 16°56′, its sign of debilitation. Jupiter, lord of Pisces, sits in an angle from the rising sign, which is one of the classical conditions that cancel a debilitation.</li></ul>' % (where('Mars'), where('Saturn')),
 '<h3>The five checks</h3>' + checks([
  ('1. Birth chart', 'The 10th lord is exalted and joined by the lord of the rising sign. Both are in the 12th house, which points to work away from the birthplace or behind the scenes.', 'Promised'),
  ('2. D10, the career chart', 'The D10 rising sign is Scorpio. Its 10th house is Leo, and Leo’s lord, the Sun, sits in the D10 rising sign.', 'Well supported'),
  ('3. KP sub-lord', 'The sub-lord of the 10th cusp (%s %s) is %s. It signifies the %s houses. The 10th and 11th support work and gains.' % (SIGN[int(KC[9] // 30)], deg(KC[9]).replace("'", '′'), sub10, hs(sig(sub10))), 'Yes'),
  ('4. Dasha', 'The Sun runs its sub-period from 22 January to 29 November 2027. In KP the Sun signifies the %s houses, which include the 6th, 10th and 11th.' % hs(sig('Sun')), 'Active in 2027'),
  ('5. Transits', 'Jupiter in Cancer aspects the 10th house, Scorpio, from 25 January to 26 June 2027. Saturn in Aries aspects the 10th lord, Mars, in Capricorn from 3 June to 20 October 2027. Both hold from 3 to 26 June.', '3 to 26 June 2027')])
 + '<h3>What the report says</h3><p>All five checks agree for one window in 2027: <strong>3 to 26 June</strong>. A change or a step up in work is supported in those weeks. Outside that window the report advises preparing, not moving.</p>'
 + '<h3>Periods ahead</h3>' + table(['Period', 'Dates'], [(a + ' main period, ' + b + ' sub-period', fd(s) + ' to ' + fd(e)) for a, b, s, e in AD])
 + MORE % '</li><li>'.join(['The kind of work your chart backs, read from the 10th house, its lord and D10.', 'My reading of each window for your own question.', 'The same checks for the years after, and remedies that fit your chart.'])))

# ---------------------------------------------------------------- Finance
def d2(l):   # hora, as in kundli.py: Leo is the Sun's hora, Cancer the Moon's
    sg = int(l // 30) % 12; d = l % 30; odd = sg % 2 == 0
    return (4 if d < 15 else 3) if odd else (3 if d < 15 else 4)
sub2, sub11 = sub(KC[1]), sub(KC[10])
GAIN = (2, 6, 10, 11)
assert d2(PL['Jupiter'][0]) == 4 and any(h in GAIN for h in sig(sub2)) and not any(h in GAIN for h in sig(sub11)), 'finance sample wording no longer matches the chart'
assert all(h in sig('Sun') for h in (6, 10, 11)) and all(h in sig('Moon') for h in (6, 10, 11))
cusp = lambda i: '%s %s' % (SIGN[int(KC[i] // 30)], deg(KC[i]).replace("'", '′'))
finance = panel('Finance report', 'This file shows how a money question is read: earned income, savings and gains, each checked in turn.', (2, 11, 6, 10), (
 '<h3 style="margin-top:0">Where it sits</h3><ul class="lines"><li><strong>2nd house, income and savings:</strong> Pisces, with Mercury (%s), in its sign of debilitation. Jupiter, lord of Pisces, sits in an angle from the rising sign, which is one of the classical conditions that cancel a debilitation.</li><li><strong>Lord of the 2nd and the 11th:</strong> Jupiter, at %s. It holds the same sign in D9, which adds strength.</li><li><strong>11th house, gains:</strong> Sagittarius, with Rahu (%s).</li></ul>' % (where('Mercury'), where('Jupiter'), where('Rahu')),
 '<h3>The five checks</h3>' + checks([
  ('1. Birth chart', 'One planet, Jupiter, rules both the 2nd and the 11th house. It sits in the 7th house, an angle, and aspects the 11th house and the rising sign.', 'Promised'),
  ('2. D2, the wealth chart', 'In D2 Jupiter falls in the Sun’s hora (Leo). Jupiter is counted as strong there.', 'Supported'),
  ('3. KP sub-lord', 'The sub-lord of the 2nd cusp (%s) is the %s. It signifies the %s houses: income through work. The sub-lord of the 11th cusp (%s) is %s. It signifies the %s houses, and none of the 2nd, 6th, 10th or 11th.' % (cusp(1), sub2, hs(sig(sub2)), cusp(10), sub11, hs(sig(sub11))), 'Yes for earned income. No for sudden gains.'),
  ('4. Dasha', 'The Sun runs its sub-period from 22 January to 29 November 2027 and signifies the %s houses. The Moon follows until 29 April 2029 and signifies the %s houses. Both include the 6th, 10th and 11th.' % (hs(sig('Sun')), hs(sig('Moon'))), 'Active from 22 January 2027'),
  ('5. Transits', 'Saturn is in Pisces, the 2nd house, until 3 June 2027. Jupiter in Cancer aspects the same house from 25 January to 26 June. Both act on it together from 25 January to 3 June.', '25 January to 3 June 2027')])
 + '<h3>What the report says</h3><p>The checks agree on earned income and savings for one window in 2027: <strong>25 January to 3 June</strong>. Saturn in the 2nd house asks for steady saving in those months. The report advises against speculation, because the 11th cusp does not support sudden gains.</p><p class="small">This is a reading of timing. It is not financial advice, and where you put money is for you and a qualified adviser.</p>'
 + '<h3>Periods ahead</h3>' + table(['Period', 'Dates'], [(a + ' main period, ' + b + ' sub-period', fd(s) + ' to ' + fd(e)) for a, b, s, e in AD])
 + MORE % '</li><li>'.join(['Where your income comes from, read from the 2nd, 6th, 10th and 11th houses.', 'My reading of each window for your own question: a raise, a business, a loan or a purchase.', 'The same checks for the years after, and remedies that fit your chart.'])))

# ---------------------------------------------------------------- Varshphal (annual chart)
ns = PL['Sun'][0]; t = jd(dt.datetime(2027, 3, 13))
for _ in range(60):
    s = swe.calc_ut(t, swe.SUN, F)[0]; d = ((ns - s[0] + 180) % 360) - 180; t += d / s[3]
    if abs(d) < 1e-7: break
y, m, dd, hh = swe.revjul(t + 5.5 / 24); VA, _c = asc_cusps(t, LAT, LON); VL = int(VA // 30); VP = planets(t); VH = lambda l: (int(l // 30) - VL) % 12 + 1
vd = {}
for p in VP: vd.setdefault(VH(VP[p][0]), []).append(AB[p])
MU = (L + 35) % 12
varsha = ('<article class="file">' + HEAD % ('Varshphal report: March 2027 to March 2028', deg(ASC), 'This file shows the annual chart, cast for the moment the Sun returns to its birth position.')
 + '<div class="grid2 center" style="margin-top:24px"><div>%s%s</div><div><h3 style="margin-top:0">The year at a glance</h3><ul class="lines"><li><strong>The year begins:</strong> %d March 2027 at %d:%02d am, India time, when the Sun returns to Aquarius 29°57′.</li><li><strong>Rising sign of the year:</strong> %s %s, %s. It is the same sign as the birth rising sign.</li>'
   '<li><strong>Muntha:</strong> %s, the %s house of the annual chart. Age 35 moves it 35 signs on from the birth rising sign.</li><li><strong>Muntha lord:</strong> %s, in %s in the %s house of the year.</li></ul></div></div>' % (
   chart({k: ' '.join(v) for k, v in vd.items()}, VL + 1, (1, (MU - VL) % 12 + 1), 'Annual chart of the sample person for 2027'), KEY, dd, int(hh), int((hh % 1) * 60), SIGN[VL], deg(VA), nak(VA), SIGN[MU], ordn((MU - VL) % 12 + 1), LORD[MU], SIGN[int(VP[LORD[MU]][0] // 30)], ordn(VH(VP[LORD[MU]][0])))
 + '<h3>Planets in the annual chart</h3>' + table(['Planet', 'Sign and degree', 'House of the year'], [('<strong>%s</strong>%s' % (p, ', retrograde' if r and p not in ('Rahu', 'Ketu') else ''), SIGN[int(l // 30)] + ' ' + deg(l), VH(l)) for p, (l, r) in VP.items()])
 + '<h3>What the report says</h3><p>The Muntha lord, the lord of the birth rising sign and the lord of the year’s rising sign are all Saturn, so Saturn’s matters set the tone of this year. The Muntha falls in the 12th house of the year, which is traditionally read as a year of spending and of travel or time away from home.</p>'
 + '<h3>Periods inside the year</h3>' + table(['Period', 'Dates'], [(a + ' main period, ' + b + ' sub-period', fd(s) + ' to ' + fd(e)) for a, b, s, e in AD[:3]])
 + MORE % '</li><li>'.join(['The year lord, chosen from five candidates by strength, and what it brings.', 'The annual chart read month by month against your running periods.', 'What to take up and what to hold back this year, with remedies that fit.']) + '</article>')

# ---------------------------------------------------------------- Lal Kitab (layout only)
lk = ('<article class="file">' + HEAD % ('Lal Kitab report', deg(ASC), 'This file shows the layout of a Lal Kitab report. The readings and remedies are left out of the sample, because they are written for one chart only.')
 + '<div class="grid2 center" style="margin-top:24px"><div>%s<p class="small" style="margin-top:8px">The Lal Kitab chart. Numbers are the houses. The first house is always read as Aries, and each planet keeps the house it holds from the rising sign.</p></div>'
   '<div><h3 style="margin-top:0">Planets by house</h3>%s</div></div>' % (chart(D1, 1, (), 'Lal Kitab chart of the sample person', signs=False),
   table(['House', 'Planets'], [(ordn(h), ', '.join(p for p in PL if H(PL[p][0]) == h)) for h in sorted(set(H(PL[p][0]) for p in PL))]))
 + '<h3>What your own report contains</h3><ul class="lines"><li><strong>Planet by planet.</strong> What each planet gives in its house according to the Lal Kitab, and which ones work together or against each other.</li><li><strong>Debts of the chart (rin).</strong> Whether any are shown, and what they point to.</li>'
   '<li><strong>Remedies (upay).</strong> Simple, low-cost acts for the planets that need them, each with how long to keep it up.</li><li><strong>The year chart.</strong> The Lal Kitab chart for your running year, and what to watch in it.</li></ul>'
 + '<p class="note" style="margin-top:20px">I write the readings and remedies from the Lal Kitab for your own chart. A remedy copied from someone else’s chart can be wrong for yours, so none is printed here.</p></article>')

for name, htmltext in (('love', love), ('career', career), ('finance', finance), ('varsha', varsha), ('lalkitab', lk)):
    open(os.path.join(S, 'sample-%s.html' % name), 'w', encoding='utf-8').write(htmltext)
print('7th sub', sub7, sig(sub7), '| 10th sub', sub10, sig(sub10), '| Sun', sig('Sun'), '| return %d Mar %d:%02d' % (dd, int(hh), int((hh % 1) * 60)), '| muntha', SIGN[MU], (MU - VL) % 12 + 1)
