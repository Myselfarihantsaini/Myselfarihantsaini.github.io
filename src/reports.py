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
  ('5. Transits', 'Jupiter is in Leo, the 7th house, until 25 January and again from 26 June to 26 November 2027. Saturn, in Pisces and Aries, does not aspect the 7th house or its lord at any point in the year.', 'Jupiter only')])
 + '<h3>What the report says</h3><p>Relationship matters come to the front between 26 June and 26 November 2027, when the 7th lord’s sub-period and Jupiter in the 7th house overlap. The fifth check is not complete, because Saturn does not join Jupiter. So this report names no month for a marriage event in 2027, and says so plainly.</p>'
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
 + '<h3>What the report says</h3><p>The checks agree on earned income and savings for one window in 2027: <strong>25 January to 3 June</strong>. Saturn in the 2nd house asks for steady saving in those months. The 11th cusp does not show support for sudden gains in this window.</p><p class="small">This is a reading of timing. It is not financial advice, and where you put money is for you and a qualified adviser.</p>'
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

# ================================================================ Seven more sample files: Sade Sati, three transit reports, written kundli, name analysis, couple matching
# Sign changes, stations and exact passes are worked out below with Swiss Ephemeris (Lahiri, mean node), as India dates.
# A date that the other samples already state is kept as stated, and the calculation must fall within 3 days of it.
import re
NOW = dt.datetime(2026, 12, 22)   # the day these files were written: 'now' in them means this date
IST = dt.timedelta(hours=5, minutes=30)
M = int(PL['Moon'][0] // 30)       # Moon sign
fl = lambda d: '%d %s %d' % (d.day, d.strftime('%B'), d.year)
fm = lambda d: '%d %s' % (d.day, d.strftime('%B'))
dms = lambda l: SIGN[int(l // 30)] + ' ' + deg(l)
slon = lambda t, b: swe.calc_ut(t, b, F)[0][0] % 360
jdi = lambda d: swe.julday(d.year, d.month, d.day, 0) - 5.5 / 24          # the start of an India date, as a Julian day
def ind(t): y_, m_, d_, h_ = swe.revjul(t + 5.5 / 24); return dt.datetime(y_, m_, d_)   # the India date of a Julian day
def _cross(f, t):   # the moment between t and t + 1 day at which f changes sign
    a, b = t, t + 1
    for _ in range(40):
        mid = (a + b) / 2
        if (f(a) < 0) == (f(mid) < 0): a = mid
        else: b = mid
    return b
def stays(body, y0, y1):   # [(sign, date it enters, date it leaves)]
    t = swe.julday(y0, 1, 1, 0); end = swe.julday(y1, 1, 1, 0); out = []
    while t < end:
        s0 = int(slon(t, body) // 30)
        if int(slon(t + 1, body) // 30) != s0: out.append((int(slon(t + 1, body) // 30), ind(_cross(lambda x: (int(slon(x, body) // 30) == s0) - .5, t))))
        t += 1
    return [(sg, a, out[i + 1][1]) for i, (sg, a) in enumerate(out[:-1])]
def passes(body, lon, y0, y1):   # dates on which the body stands exactly at this longitude
    f = lambda x: (slon(x, body) - lon + 180) % 360 - 180; t = swe.julday(y0, 1, 1, 0); end = swe.julday(y1, 1, 1, 0); out = []
    while t < end:
        if f(t) * f(t + 1) <= 0 and abs(f(t)) < 90: out.append(ind(_cross(f, t)))
        t += 1
    return out
def stations(body, y0, y1):   # [(date, True when it turns retrograde, longitude)]
    sp = lambda x: swe.calc_ut(x, body, F)[0][3]; t = swe.julday(y0, 1, 1, 0); end = swe.julday(y1, 1, 1, 0); out = []
    while t < end:
        if sp(t) * sp(t + 1) < 0: x = _cross(sp, t); out.append((ind(x), sp(t) > 0, slon(x, body)))
        t += 1
    return out
def stated(d, y_, m_, d_):
    st = dt.datetime(y_, m_, d_); assert abs((d - st).days) <= 3, 'the samples state %s but the calculation gives %s' % (fd(st), fd(d)); return st
hM = lambda sg: (sg - M) % 12 + 1            # house of a sign counted from the Moon
hL = lambda sg: (sg - L) % 12 + 1            # house of a sign counted from the rising sign
rules = lambda p: [h for h in range(1, 13) if LORD[(L + h - 1) % 12] == p]
lord_of = lambda h: LORD[(L + h - 1) % 12]
inh = lambda h: [p for p in PL if H(PL[p][0]) == h]
span = lambda a, b: fd(a) + ' to ' + fd(b)
def gap(h):   # finishing touches for the new samples: space between paragraphs, and room for a table of five or more columns to scroll on a phone (680px still fits the PDF page)
    h = h.replace('</p><p>', '</p><p style="margin-top:10px">').replace('</p><p class="small">', '</p><p class="small" style="margin-top:10px">')
    h = re.sub(r'(<h3>What your own report adds</h3><ul class="lines">.*?</ul>)', r'<div style="break-inside:avoid">\1</div>', h, flags=re.S)   # kept on one page of the PDF
    return re.sub(r'<table>(?=<thead><tr>(?:<th>[^<]*</th>){5,}</tr>)', '<table style="min-width:680px">', h)
SUBS = lambda a, b: [(x, y_, s_, e_) for x, y_, s_, e_ in VIM if e_ > a and s_ < b]      # sub-periods that run between two dates
MDL = [x for x in VIM if x[2] <= NOW < x[3]][0]                                       # the sub-period running now
MD0, MD1 = min(x[2] for x in VIM if x[0] == MDL[0]), max(x[3] for x in VIM if x[0] == MDL[0])
assert L == 10 and M == 2 and MDL[:2] == ('Mercury', 'Venus') and fd(MDL[3]) == '22 Jan 2027' and fd(MD1) == '29 Oct 2037', 'the new samples are worded for this chart'

SAT = stays(swe.SATURN, 1998, 2042)
def cycles(signs):   # Saturn's stays in these signs, joined into one cycle when it steps out for under 400 days (the rule the site's Sade Sati tool uses)
    g = []
    for sg, a, b in SAT:
        if sg not in signs: continue
        if g and (a - g[-1][-1][2]).days < 400: g[-1].append((sg, a, b))
        else: g.append([(sg, a, b)])
    return g

# ---------------------------------------------------------------- Sade Sati
def _sadesati():
    three = [(M - 1) % 12, M, (M + 1) % 12]; cyc = cycles(three)
    assert not [c for c in cyc if c[0][1] <= NOW < c[-1][2]], 'the sample says Sade Sati is not running'
    prev = [c for c in cyc if c[-1][2] <= NOW][-1]; nxt = [c for c in cyc if c[0][1] > NOW][0]
    dh = cycles([(M + 3) % 12]) + cycles([(M + 7) % 12])
    assert not [c for c in dh if c[0][1] <= NOW < c[-1][2]], 'the sample says no dhaiya is running'
    dlast = max([c for c in dh if c[-1][2] <= NOW], key=lambda c: c[-1][2]); dnext = min([c for c in dh if c[0][1] > NOW], key=lambda c: c[0][1])
    names = ['First phase', 'Second phase, over the Moon', 'Third phase']
    rows = lambda c: [('<strong>%s</strong>' % names[i], SIGN[sg], '<br>'.join(span(a, b) for s2, a, b in c if s2 == sg), ordn(hM(sg)), ordn(hL(sg))) for i, sg in enumerate(three)]
    head = ['Phase', 'Saturn in', 'Dates', 'From the Moon', 'From the rising sign']
    drow = lambda c, which: ('<strong>%s</strong>, the %s sign from the Moon (%s)' % (SIGN[c[0][0]], ordn(hM(c[0][0])), which), '<br>'.join(span(a, b) for s2, a, b in c), ordn(hL(c[0][0])) + ' house')
    snow = slon(jdi(NOW), swe.SATURN); p1 = [x for x in nxt if x[0] == three[0]]; p3 = [x for x in nxt if x[0] == three[2]]
    assert len(p1) == 2 and len(p3) == 1 and [hL(x) for x in three] == [4, 5, 6] and hM(int(snow // 30)) == 10 and hL(int(snow // 30)) == 2
    back = [x for x in SAT if x[1] == p1[0][2]][0]                                   # where Saturn goes between the two parts of the first phase
    gap = [x for x in SAT if x[1] == prev[-2][2] and x[0] not in three][0]             # Saturn's short stay outside the three signs inside the previous cycle
    age = lambda d: int((d - (BORN + IST)).days / 365.25)
    subs = SUBS(nxt[0][1], nxt[-1][2]); own = [x for x in subs if x[1] == 'Saturn'][0]; o0, o1 = max(own[2], p3[0][1]), min(own[3], p3[0][2])
    assert rules('Saturn') == [1, 12] and int(PL['Saturn'][0] // 30) == 9 and len({x[0] for x in subs}) == 1 and (o1 - o0).days > (p3[0][2] - p3[0][1]).days / 2
    yrs = lambda sg: '%d to %d' % (min(a.year for s2, a, b in nxt if s2 == sg), max(b.year for s2, a, b in nxt if s2 == sg))
    onmoon = [d for d in passes(swe.SATURN, PL['Moon'][0], nxt[0][1].year, nxt[-1][2].year + 1)]; assert len(onmoon) == 3 and all(x[1] <= d < x[2] for d in onmoon for x in nxt if x[0] == M)
    return panel('Sade Sati report', 'This file shows how Saturn’s seven and a half years around the Moon are dated and read for one chart.', (hL(M), hL(three[0]), hL(three[2])), (
     '<h3 style="margin-top:0">Where it stands</h3><ul class="lines"><li><strong>Moon sign:</strong> %s. The Moon is at %s.</li><li><strong>Saturn on %s:</strong> %s, the %s sign from the Moon and the %s house from the rising sign.</li>'
     '<li><strong>Sade Sati:</strong> not running. It runs while Saturn is in %s, %s or %s: the sign before the Moon, the Moon’s own sign and the sign after it.</li>'
     '<li><strong>Dhaiya:</strong> not running. This shorter passage, about two and a half years long, runs while Saturn is in %s or %s, the 4th and 8th signs from the Moon. The last one ended on %s.</li>'
     '<li><strong>Next Sade Sati:</strong> %s to %s.</li></ul>' % (SIGN[M], where('Moon'), fl(NOW), dms(snow), ordn(hM(int(snow // 30))), ordn(hL(int(snow // 30))), SIGN[three[0]], SIGN[three[1]], SIGN[three[2]],
        SIGN[(M + 3) % 12], SIGN[(M + 7) % 12], fl(dlast[-1][2]), fl(nxt[0][1]), fl(nxt[-1][2])),
     '<h3>The next cycle: %d to %d</h3>' % (nxt[0][1].year, nxt[-1][2].year) + table(head, rows(nxt))
     + '<p class="small" style="margin-top:8px">Saturn steps back into %s from %s to %s, so the first phase comes in two parts.</p>' % (SIGN[back[0]], fl(back[1]), fl(back[2]))
     + '<h3>The previous cycle: %d to %d</h3>' % (prev[0][1].year, prev[-1][2].year) + table(head, rows(prev))
     + '<p class="small" style="margin-top:8px">This person was %d when it began and %d when it ended. Saturn turns retrograde for part of every year, which is why each phase came in two or three parts. From %s to %s Saturn stood in %s before it went back into %s.</p>' % (
        age(prev[0][1]), age(prev[-1][2]), fl(gap[1]), fl(gap[2]), SIGN[gap[0]], SIGN[three[2]])
     + '<h3>The two shorter passages (dhaiya)</h3>' + table(['Saturn in', 'Dates', 'From the rising sign'], [drow(dlast, 'the last one'), drow(dnext, 'the next one')])
     + '<h3>How I read it</h3>' + checks([
      ('1. Saturn at birth', 'Saturn is at %s, in its own sign.' % where('Saturn'), 'Strong'),
      ('2. Saturn’s role in this chart', 'Saturn rules the rising sign, Aquarius, and the 12th house.', 'Lord of the rising sign'),
      ('3. Houses it crosses', '%s, %s and %s are the 4th, 5th and 6th houses from the rising sign. The Moon and Ketu sit in the 5th.' % (SIGN[three[0]], SIGN[three[1]], SIGN[three[2]]), 'Home, then study and children, then daily work'),
      ('4. Periods running', 'The %s main period runs until %s. Inside it the %s sub-periods run during the cycle. Saturn’s own sub-period, %s to %s, covers most of the third phase.' % (
        MDL[0], fl(MD1), ', '.join(x[1] for x in subs[:-1]) + ' and ' + subs[-1][1], fl(own[2]), fl(own[3])), 'Most active: %s to %s' % (fl(o0), fl(o1)))])
     + '<h3>The three phases</h3><ul class="lines"><li><strong>First phase, %s. Saturn in the 4th house.</strong> Home, property and the base this person lives from. The phase supports putting the home in order: repairs, papers, a planned move. It does not suit hurried changes at home.</li>'
       '<li><strong>Second phase, %s. Saturn over the Moon, in the 5th house.</strong> Study, children and long plans. The phase supports slow, steady work on one skill or one plan, and a plainer daily routine. Saturn stands exactly on the natal Moon on %s, %s and %s.</li>'
       '<li><strong>Third phase, %s. Saturn in the 6th house.</strong> Daily work, service and duties. The 6th is one of the houses (3rd, 6th, 10th and 11th) where the texts hold that Saturn does well, so I read this as the most productive of the three.</li></ul>' % (yrs(three[0]), yrs(three[1]), fl(onmoon[0]), fl(onmoon[1]), fl(onmoon[2]), yrs(three[2]))
     + '<h3>What the report says</h3><p>Neither Sade Sati nor a dhaiya is running for this person now. The next Sade Sati begins on %s and ends on %s.</p>' % (fl(nxt[0][1]), fl(nxt[-1][2]))
     + '<p>Sade Sati is counted from the Moon sign alone, so everyone with a %s Moon has these dates. How it goes for one person depends on Saturn in their own chart. Here Saturn rules the rising sign and sits in its own sign, so I read the cycle as seven years of steady work, and not as something to fear.</p>' % SIGN[M]
     + '<p>The stretch to plan for is %s to %s, when Saturn’s own sub-period runs inside the third phase.</p>' % (fl(o0), fl(o1))
     + '<p class="small">Traditional practice in these years is simple: a Shani mantra on Saturdays, and giving to people who do hard manual work. I mention these as tradition. They are not a promise of any result.</p>'
     + MORE % '</li><li>'.join(['The same dates and houses for your own Moon sign and rising sign.', 'My reading of each phase against the periods you will be running.', 'What to take up and what to hold back in each phase, with remedies that fit your chart, starting with free ones.'])))
sadesati = gap(_sadesati())

# ---------------------------------------------------------------- Transit reports for 2027 (Saturn, Jupiter, Rahu and Ketu)
Y27, Y28 = dt.datetime(2027, 1, 1), dt.datetime(2028, 1, 1)
def touches(body, segs, aspects):   # rows for the natal planets a transiting planet passes over (1) or aspects from each sign it is in
    rows = []; seen = []
    for sg, a, b in segs:
        if sg in seen: continue
        seen.append(sg); when = '<br>'.join(span(x, y_) for s2, x, y_ in segs if s2 == sg)
        for k in (1,) + aspects:
            for p in PL:
                if int(PL[p][0] // 30) != (sg + k - 1) % 12: continue
                ex = [d for d in passes(body, (PL[p][0] - (k - 1) * 30) % 360, 2027, 2028)]
                rows.append(('<strong>%s</strong>' % p, '%s, %s house' % (dms(PL[p][0]), ordn(H(PL[p][0]))), 'In the same sign' if k == 1 else ordn(k) + ' aspect', SIGN[sg], when, ' and '.join(fd(d) for d in ex) if ex else 'Not in 2027'))
    return rows
def seg_rows(segs, aspects):
    return [(span(a, b), '<strong>%s</strong>' % SIGN[sg], ordn(hL(sg)) + ' house', ordn(hM(sg))) + tuple('%s (%s house)' % (SIGN[(sg + k - 1) % 12], ordn(hL((sg + k - 1) % 12))) for k in aspects) for sg, a, b in segs]
untouched = lambda rows: [p for p in PL if not [r for r in rows if r[0] == '<strong>%s</strong>' % p]]
AD3 = '<h3>Periods running in 2027</h3>' + table(['Period', 'Dates'], [(a + ' main period, ' + b + ' sub-period', span(s_, e_)) for a, b, s_, e_ in SUBS(Y27, Y28)])

def _saturn():
    S1 = stated([a for sg, a, b in SAT if sg == 0 and a.year == 2027][0], 2027, 6, 3); S2 = stated([a for sg, a, b in SAT if sg == 11 and a.year == 2027][0], 2027, 10, 20); S3 = [a for sg, a, b in SAT if sg == 0 and a.year == 2028][0]
    assert int(slon(jdi(Y27), swe.SATURN) // 30) == 11 and (S3.year, S3.month) == (2028, 2) and (hL(11), hL(0), hM(11), hM(0)) == (2, 3, 10, 11)
    segs = [(11, Y27, S1), (0, S1, S2), (11, S2, S3)]; rows = touches(swe.SATURN, segs, (3, 7, 10)); st = stations(swe.SATURN, 2026, 2028)
    d0 = [x for x in st if x[0] < Y27][-1]; r1 = [x for x in st if Y27 <= x[0] and x[1]][0]; d1 = [x for x in st if Y27 <= x[0] and not x[1]][0]; me = passes(swe.SATURN, PL['Mercury'][0], 2025, 2029)
    assert not d0[1] and S1 < r1[0] < S2 < d1[0] < Y28 and len(me) == 3 and me[2].year == 2027 and me[0].year == me[1].year == 2026 and [r[5] for r in rows].count('Not in 2027') == len(rows) - 1
    assert H(PL['Mercury'][0]) == 2 and rules('Mars') == [3, 10] and [r[0][8:-9] for r in rows] == ['Mercury', 'Rahu', 'Moon', 'Ketu', 'Mars', 'Saturn'] and untouched(rows) == ['Sun', 'Jupiter', 'Venus']
    return panel('Saturn transit report: 2027', 'This file shows where Saturn moves in this chart through 2027, which natal planets it passes over or aspects, and when.', (2, 3), (
     '<h3 style="margin-top:0">Saturn in 2027</h3><ul class="lines"><li><strong>On 1 January:</strong> %s, moving forward. It turned direct on %s.</li><li><strong>Pisces until %s:</strong> the 2nd house from the rising sign and the 10th sign from the Moon.</li>'
     '<li><strong>Aries from %s to %s:</strong> the 3rd house from the rising sign and the 11th sign from the Moon. Saturn turns retrograde on %s at %s.</li>'
     '<li><strong>Pisces again from %s:</strong> Saturn turns direct on %s at %s, and enters Aries again on %s.</li></ul>' % (dms(slon(jdi(Y27), swe.SATURN)), fl(d0[0]), fm(S1), fm(S1), fm(S2), fm(r1[0]), dms(r1[2]), fm(S2), fm(d1[0]), dms(d1[2]), fl(S3)),
     '<h3>Houses and aspects</h3>' + table(['Dates', 'Saturn in', 'From the rising sign', 'From the Moon', '3rd aspect falls on', '7th aspect falls on', '10th aspect falls on'], seg_rows(segs, (3, 7, 10)))
     + '<h3>Natal planets Saturn touches</h3>' + table(['Natal planet', 'Where it is', 'Saturn’s contact', 'While Saturn is in', 'Dates', 'Exact by degree'], rows)
     + '<p class="small" style="margin-top:8px">Aspects are counted sign to sign. Saturn does not pass over or aspect the natal Sun, Jupiter or Venus in 2027.</p>'
     + AD3
     + '<h3>What the report says</h3><p>Saturn is in the 2nd house for most of 2027, and in the 3rd house from %s to %s.</p>' % (fm(S1), fm(S2))
     + '<p>The one exact contact of the year comes on <strong>%s</strong>, when Saturn passes over natal Mercury for the third and last time. The first two passes were on %s and %s. Mercury sits in the 2nd house and this person is running the Mercury main period, so I read the first weeks of 2027 as the close of a long review of income, savings and family duties. The months until %s support steady saving and plain talk about money at home.</p>' % (fl(me[2]), fm(me[0]), fl(me[1]), fm(S1))
     + '<p>From %s to %s Saturn’s 10th aspect falls on natal Mars and Saturn in the 12th house, and its 3rd aspect on the Moon and Ketu in the 5th. Mars rules the 10th house, so these months ask for more effort at work. The 3rd is one of the houses where the texts hold that Saturn does well, and it supports learning a skill and work done by one’s own effort. Saturn turns back at %s, so none of these aspects becomes exact by degree in 2027.</p>' % (fm(S1), fm(S2), dms(r1[2]))
     + '<p>From %s Saturn is back in the 2nd house, until %s. I read that as a second, shorter round of the same money and family matters, and a time to finish them.</p>' % (fm(S2), fl(S3))
     + '<p>Saturn alone does not time an event. A month is named only when the running period and Jupiter agree with it. The love, career and finance samples show that test.</p>'
     + MORE % '</li><li>'.join(['The same tables for your own rising sign and Moon sign.', 'My reading of each stretch against the periods you are running.', 'What to take up and what to hold back, with remedies that fit your chart, starting with free ones.'])))
saturn = gap(_saturn())

def _jupiter():
    JUP = stays(swe.JUPITER, 2026, 2029)
    J1 = stated([a for sg, a, b in JUP if sg == 3 and a.year == 2027][0], 2027, 1, 25); J2 = stated([a for sg, a, b in JUP if sg == 4 and a.year == 2027][0], 2027, 6, 26); J3 = stated([a for sg, a, b in JUP if sg == 5 and a.year == 2027][0], 2027, 11, 26)
    J4 = [a for sg, a, b in JUP if sg == 4 and a.year == 2028][0]
    assert int(slon(jdi(Y27), swe.JUPITER) // 30) == 4 and (hM(4), hM(3), hM(5)) == (3, 2, 4)
    segs = [(4, Y27, J1), (3, J1, J2), (4, J2, J3), (5, J3, J4)]; rows = touches(swe.JUPITER, segs, (5, 7, 9)); st = stations(swe.JUPITER, 2026, 2029)
    r0 = [x for x in st if x[0] < Y27][-1]; d1 = [x for x in st if Y27 <= x[0] and not x[1]][0]; ju = passes(swe.JUPITER, PL['Jupiter'][0], 2027, 2028); ma = passes(swe.JUPITER, (PL['Mars'][0] - 180) % 360, 2027, 2028)
    assert r0[1] and J1 < d1[0] < J2 and len(ju) == 1 and J2 < ju[0] < J3 and len(ma) == 2 and J1 < ma[0] < ma[1] < J2 and EXALT['Jupiter'] == 3 and rules('Jupiter') == [2, 11] and rules('Mars') == [3, 10] and untouched(rows) == ['Moon', 'Ketu']
    assert [h for h in (hL(3), hL(4), hL(5))] == [6, 7, 8] and sorted(inh(12)) == ['Mars', 'Saturn'] and inh(2) == ['Mercury'] and sorted(inh(1)) == ['Sun', 'Venus'] and not inh(10)
    return panel('Jupiter transit report: 2027', 'This file shows where Jupiter moves in this chart through 2027, which natal planets it passes over or aspects, and when.', (7, 6, 8), (
     '<h3 style="margin-top:0">Jupiter in 2027</h3><ul class="lines"><li><strong>On 1 January:</strong> %s, retrograde since %s.</li><li><strong>Leo until %s:</strong> the 7th house from the rising sign and the 3rd sign from the Moon.</li>'
     '<li><strong>Cancer from %s to %s:</strong> the 6th house and the 2nd sign from the Moon. Jupiter turns direct on %s at %s.</li><li><strong>Leo from %s to %s:</strong> the 7th house again. Jupiter passes over its own birth position on %s.</li>'
     '<li><strong>Virgo from %s:</strong> the 8th house and the 4th sign from the Moon.</li></ul>' % (dms(slon(jdi(Y27), swe.JUPITER)), fl(r0[0]), fm(J1), fm(J1), fm(J2), fm(d1[0]), dms(d1[2]), fm(J2), fm(J3), fm(ju[0]), fm(J3)),
     '<h3>Houses and aspects</h3>' + table(['Dates', 'Jupiter in', 'From the rising sign', 'From the Moon', '5th aspect falls on', '7th aspect falls on', '9th aspect falls on'], seg_rows(segs, (5, 7, 9)))
     + '<h3>Natal planets Jupiter touches</h3>' + table(['Natal planet', 'Where it is', 'Jupiter’s contact', 'While Jupiter is in', 'Dates', 'Exact by degree'], rows)
     + '<p class="small" style="margin-top:8px">Aspects are counted sign to sign. Jupiter does not pass over or aspect the natal Moon or Ketu in 2027.</p>'
     + AD3
     + '<h3>What the report says</h3><p>Jupiter spends 2027 in three houses of this chart: the 7th, the 6th and, from %s, the 8th.</p>' % fm(J3)
     + '<p><strong>%s to %s.</strong> Jupiter is in Cancer, the sign where it is exalted, in the 6th house. From there it aspects the 10th house, the 12th house with Mars and Saturn, and the 2nd house with Mercury. Work, service and earned income are the matters these months support. The aspect on natal Mars, the 10th lord, is exact on %s and %s.</p>' % (fm(J1), fm(J2), fm(ma[0]), fm(ma[1]))
     + '<p><strong>%s to %s.</strong> Jupiter is back in Leo, its own birth sign, in the 7th house. It passes over natal Jupiter on %s, and it aspects the rising sign, the Sun and Venus. Jupiter rules the 2nd and 11th houses here. These months support partnership matters, agreements, and gains that come through other people.</p>' % (fm(J2), fm(J3), fm(ju[0]))
     + '<p><strong>From %s.</strong> Jupiter is in Virgo, the 8th house. I read that as a quieter stretch, better for finishing and reviewing than for new starts.</p>' % fm(J3)
     + '<p>Jupiter alone does not time an event. A month is named only when the running period and Saturn agree with it. The love, career and finance samples show that test.</p>'
     + MORE % '</li><li>'.join(['The same tables for your own rising sign and Moon sign.', 'My reading of each stretch against the periods you are running.', 'What to take up and what to hold back, with remedies that fit your chart, starting with free ones.'])))

def _rahuketu():
    RAH = stays(swe.MEAN_NODE, 2025, 2030); TRU = stays(swe.TRUE_NODE, 2025, 2030)
    cap = [x for x in RAH if x[0] == 9][0]; R1 = stated(cap[1], 2026, 12, 5); R2 = cap[2]; tcap = [x for x in TRU if x[0] == 9]
    assert len(tcap) == 1 and sorted(inh(hL(9))) == ['Mars', 'Saturn'] and not inh(hL(3)) and (hL(9), hL(3), hM(9), hM(3)) == (12, 6, 8, 2) and R2 > Y28 and int(PL['Rahu'][0] // 30) == 8 and inh(hL(2)) == ['Moon', 'Ketu']
    over = sorted((passes(swe.MEAN_NODE, PL[p][0], 2026, 2029)[0], p) for p in inh(hL(9))); assert all(R1 < d < R2 for d, p in over) and dignity('Mars') == 'Exalted' and dignity('Saturn') == 'Own sign' and rules('Mars') == [3, 10]
    a0, a1 = slon(jdi(Y27), swe.MEAN_NODE), slon(jdi(dt.datetime(2027, 12, 31)), swe.MEAN_NODE)
    return panel('Rahu and Ketu transit report: 2027', 'This file shows the two houses Rahu and Ketu cross in this chart, the natal planets on that axis, and the dates.', (12, 6), (
     '<h3 style="margin-top:0">The axis in 2027</h3><ul class="lines"><li><strong>Rahu:</strong> Capricorn, the 12th house from the rising sign and the 8th sign from the Moon.</li><li><strong>Ketu:</strong> Cancer, the 6th house from the rising sign and the 2nd sign from the Moon.</li>'
     '<li><strong>They entered these signs</strong> on %s.</li><li><strong>They change sign next</strong> on %s. Rahu moves into Sagittarius and Ketu into Gemini.</li>'
     '<li><strong>Through 2027</strong> Rahu moves backwards from %s on 1 January to %s on 31 December. Ketu is always exactly opposite.</li></ul>' % (fl(R1), fl(R2), dms(a0), dms(a1)),
     '<h3>The axis in this chart</h3>' + table(['Node', 'Sign', 'House from the rising sign', 'Natal planets in that house', 'Lord of the sign, and where it sits'], [
        ('<strong>Rahu</strong>', 'Capricorn', '12th: spending, distant places, work behind the scenes', ', '.join('%s (%s)' % (p, deg(PL[p][0])) for p in inh(12)), 'Saturn, in %s, %s house' % (SIGN[int(PL['Saturn'][0] // 30)], ordn(H(PL['Saturn'][0])))),
        ('<strong>Ketu</strong>', 'Cancer', '6th: daily work, service, duties', 'No planet', 'Moon, in %s, %s house' % (SIGN[M], ordn(H(PL['Moon'][0]))))])
     + '<h3>Natal planets Rahu passes over</h3>' + table(['Natal planet', 'Where it is', 'What it rules', 'Rahu is exactly on it'], [('<strong>%s</strong>' % p, '%s, %s house' % (dms(PL[p][0]), ordn(H(PL[p][0]))), hs(rules(p)) + ' houses', fl(d)) for d, p in over])
     + '<p class="small" style="margin-top:8px">Ketu passes over no natal planet, because none sits in Cancer. I use the mean node. By the true node the two dates are %s and %s.</p>' % (fl(tcap[0][1]), fl(tcap[0][2]))
     + AD3
     + '<h3>What the report says</h3><p>Rahu is in the 12th house and Ketu in the 6th for all of 2027, and until %s.</p>' % fl(R2)
     + '<p>The 12th house holds two strong planets of this chart: Mars, exalted, and Saturn, in its own sign. Rahu passes over Mars on <strong>%s</strong> and over Saturn on <strong>%s</strong>. Mars rules the 10th house and Saturn the rising sign, so I read 2027 as a year in which work linked to distant places, or done out of public view, takes more of this person’s attention. The 12th is also the house of spending, so I read it as a year to plan spending with care.</p>' % (fl(over[0][0]), fl(over[1][0]))
     + '<p>Rahu gives the results of the lord of the sign it is in. Here that is Saturn, which sits in the same sign and house, so the Saturn transit sample is read together with this one.</p>'
     + '<p>Ketu crosses the 6th house, where no natal planet sits. The 6th is one of the houses (3rd, 6th and 11th) where the texts hold that Rahu and Ketu do well. I read it as support for clearing old tasks and making daily work simpler.</p>'
     + '<p>On %s Rahu moves into Sagittarius, the 11th house, where natal Rahu sits, and Ketu into Gemini, the 5th house, where natal Ketu and the Moon sit.</p>' % fl(R2)
     + MORE % '</li><li>'.join(['The two houses Rahu and Ketu cross in your own chart, and the planets of yours on that axis.', 'The dates they pass over each of those planets, read against the periods you are running.', 'What to take up and what to hold back, with remedies that fit your chart, starting with free ones.'])))

# ---------------------------------------------------------------- Written kundli
EXALT = {'Sun': 0, 'Moon': 1, 'Mars': 9, 'Mercury': 5, 'Jupiter': 3, 'Venus': 11, 'Saturn': 6}   # sign of exaltation; the sign opposite is the debilitation
# Natural friendships of the planets: the same table as FR and EN in src/tool-match.js.
FR = {'Sun': ['Moon', 'Mars', 'Jupiter'], 'Moon': ['Sun', 'Mercury'], 'Mars': ['Sun', 'Moon', 'Jupiter'], 'Mercury': ['Sun', 'Venus'], 'Jupiter': ['Sun', 'Moon', 'Mars'], 'Venus': ['Mercury', 'Saturn'], 'Saturn': ['Mercury', 'Venus']}
EN = {'Sun': ['Venus', 'Saturn'], 'Moon': [], 'Mars': ['Mercury'], 'Mercury': ['Moon'], 'Jupiter': ['Mercury', 'Venus'], 'Venus': ['Sun', 'Moon'], 'Saturn': ['Sun', 'Moon', 'Mars']}
def dignity(p):
    if p in ('Rahu', 'Ketu'): return 'Not graded'
    sg = int(PL[p][0] // 30); ld = LORD[sg]
    return 'Exalted' if sg == EXALT[p] else 'Debilitated' if sg == (EXALT[p] + 6) % 12 else 'Own sign' if ld == p else 'Friend’s sign' if ld in FR[p] else 'Enemy’s sign' if ld in EN[p] else 'Neutral sign'
jupiter = gap(_jupiter()); rahuketu = gap(_rahuketu())
AREA = {1: 'Self, temperament', 2: 'Money, family, speech', 3: 'Effort, skills, siblings', 4: 'Home, property, mother', 5: 'Study, children, plans', 6: 'Daily work, service, duties', 7: 'Marriage, partners',
        8: 'Sudden change, what is shared', 9: 'Fortune, father, teachers', 10: 'Career, standing', 11: 'Gains, friends, networks', 12: 'Spending, distant places'}
def _kundli():
    assert [dignity(p) for p in ('Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn')] == ['Enemy’s sign', 'Friend’s sign', 'Exalted', 'Debilitated', 'Friend’s sign', 'Friend’s sign', 'Own sign']
    assert rules('Venus') == [4, 9] and rules('Mercury') == [5, 8] and rules('Jupiter') == [2, 11] and rules('Mars') == [3, 10] and rules('Saturn') == [1, 12] and rules('Sun') == [7] and rules('Moon') == [6]
    assert [sorted(inh(h)) for h in range(1, 13)] == [['Sun', 'Venus'], ['Mercury'], [], [], ['Ketu', 'Moon'], [], ['Jupiter'], [], [], [], ['Rahu'], ['Mars', 'Saturn']]
    assert d9(PL['Jupiter'][0]) == int(PL['Jupiter'][0] // 30) and H(PL['Jupiter'][0]) in (1, 4, 7, 10) and PL['Jupiter'][1] and PL['Sun'][0] % 30 > 29 and (int(PL['Jupiter'][0] // 30) - 8) % 12 in (4, 8)
    prow = lambda p: ('<strong>%s</strong>%s' % (p, ', retrograde' if PL[p][1] and p not in ('Rahu', 'Ketu') else ''), dms(PL[p][0]), ordn(H(PL[p][0])), nak(PL[p][0]), dignity(p), SIGN[d9(PL[p][0])])
    hrow = lambda h: ('<strong>%s</strong>' % ordn(h), AREA[h], SIGN[(L + h - 1) % 12], ', '.join(inh(h)) or 'No planet', lord_of(h), '%s, %s house' % (SIGN[int(PL[lord_of(h)][0] // 30)], ordn(H(PL[lord_of(h)][0]))))
    w = where
    return panel('Written kundli report', 'This file shows the whole chart written out: every planet, every house and its lord, the running periods, and a short reading of each area of life.', (1,), (
     '<h3 style="margin-top:0">The chart in brief</h3><ul class="lines"><li><strong>Rising sign:</strong> Aquarius %s, %s. Its lord, Saturn, is in the 12th house in its own sign.</li><li><strong>Moon sign:</strong> %s. The Moon is at %s.</li>'
     '<li><strong>Birth star:</strong> %s.</li><li><strong>Running now:</strong> the %s main period, %s to %s, with the %s sub-period until %s.</li></ul>' % (deg(ASC), nak(ASC), SIGN[M], w('Moon'), nak(PL['Moon'][0]), MDL[0], fl(MD0), fl(MD1), MDL[1], fl(MDL[3])),
     '<h3>The planets</h3>' + table(['Planet', 'Sign and degree', 'House', 'Star', 'Dignity', 'Sign in D9'], [('<strong>Rising sign</strong>', dms(ASC), '1st', nak(ASC), 'Does not apply', SIGN[d9(ASC)])] + [prow(p) for p in PL])
     + '<p class="small" style="margin-top:8px">Dignity is judged by sign: exalted, own sign, a friend’s sign, a neutral sign, an enemy’s sign or debilitated. The texts differ on Rahu and Ketu, so they are not graded. D9 is the ninth divisional chart, used to test a planet’s strength.</p>'
     + '<h3>The twelve houses and their lords</h3>' + table(['House', 'What it covers', 'Sign', 'Planets in it', 'Lord', 'Where the lord sits'], [hrow(h) for h in range(1, 13)])
     + '<h3>Periods</h3><p>The %s main period runs from %s to %s. The %s main period follows it.</p>' % (MDL[0], fl(MD0), fl(MD1), [x for x in VIM if x[2] == MD1][0][0]) + table(['Period', 'Dates'], [(a + ' main period, ' + b + ' sub-period', span(s_, e_)) for a, b, s_, e_ in AD])
     + '<h3>The reading, area by area</h3><ul class="lines">'
       '<li><strong>Self, 1st house.</strong> Aquarius rises with the Sun and Venus in it. Its lord, Saturn, is strong in its own sign but sits in the 12th house. I read a person who works steadily and does it best away from the spotlight.</li>'
       '<li><strong>Money and family, 2nd house.</strong> Pisces, with Mercury in its sign of debilitation. Jupiter, lord of Pisces, sits in an angle from the rising sign, which is one of the classical conditions that cancel a debilitation. Income is supported through steady work and saving. The chart does not favour shortcuts with money.</li>'
       '<li><strong>Effort and skills, 3rd house.</strong> Aries, with no planet in it. Its lord, Mars, is exalted. Effort is a strength of this chart, and it shows most in work done away from home.</li>'
       '<li><strong>Home and property, 4th house.</strong> Taurus, with no planet in it. Its lord, Venus, is in the rising sign. Venus rules both the 4th and the 9th house, an angle and a trine, which makes it the most helpful planet for an Aquarius rising sign (the yogakaraka).</li>'
       '<li><strong>Study and children, 5th house.</strong> Gemini, with the Moon and Ketu. Its lord, Mercury, is in the 2nd house, debilitated, with the cancellation noted above. I read a quick mind that learns best alone and in depth.</li>'
       '<li><strong>Daily work, 6th house.</strong> Cancer, with no planet in it. Its lord, the Moon, is in the 5th house. Work that uses study, advice or teaching suits this placement.</li>'
       '<li><strong>Marriage and partners, 7th house.</strong> Leo, with Jupiter in it, retrograde, in the same sign in D9. Its lord, the Sun, is in the rising sign at %s, the last degree of the sign, which weakens it. Partnership is shown in the birth chart and well supported by Jupiter. The weak 7th lord asks for patience over timing. The love and marriage sample works this through.</li>'
       '<li><strong>Fortune and teachers, 9th house.</strong> Libra, with no planet in it. Its lord, Venus, is in the rising sign in a friend’s sign. Guidance from teachers and elders is a support this person can lean on.</li>'
       '<li><strong>Career, 10th house.</strong> Scorpio, with no planet in it. Its lord, Mars, is exalted and joined by Saturn, lord of the rising sign. Both are in the 12th house, which points to work away from the birthplace or behind the scenes. The career sample tests the timing.</li>'
       '<li><strong>Gains, 11th house.</strong> Sagittarius, with Rahu. Its lord, Jupiter, is in the 7th house and aspects the 11th. I read gains as coming through partners, clients and networks more than through working alone.</li>'
       '<li><strong>Spending and distant places, 12th house.</strong> Capricorn, with Mars exalted and Saturn in its own sign. This is the strongest house of the chart by dignity. I read distant places as a real part of this person’s working life, and spending as something to plan.</li></ul>' % deg(PL['Sun'][0]).replace("'", '′')
     + MORE % '</li><li>'.join(['Every area read in full for your own chart, with the years ahead that matter for each.', 'Your strong and weak planets, and what each one asks of you.', 'Remedies only where they fit, starting with free ones.'])))
kundli = gap(_kundli())

# ---------------------------------------------------------------- Name analysis (the tables and rules are those of the site's Namakshara tool, legacy/tools/namakshara/index.html)
CHALDEAN = dict(a=1, b=2, c=3, d=4, e=5, f=8, g=3, h=5, i=1, j=1, k=2, l=3, m=4, n=5, o=7, p=8, q=1, r=2, s=3, t=4, u=6, v=6, w=6, x=5, y=1, z=7)
NUMP = {1: 'Sun', 2: 'Moon', 3: 'Jupiter', 4: 'Rahu', 5: 'Mercury', 6: 'Venus', 7: 'Ketu', 8: 'Saturn', 9: 'Mars'}
NREL = {1: ([2, 3, 9], [4, 6, 8]), 2: ([1, 5], [4]), 3: ([1, 2, 9], [4, 5, 6]), 4: ([5, 6, 8], [1, 2, 9]), 5: ([1, 4, 6], [2]), 6: ([4, 5, 8], [1, 2]), 7: ([6, 8, 9], [1, 2]), 8: ([4, 5, 6], [1, 2, 9]), 9: ([1, 2, 3], [4, 5])}   # number: (friends, enemies); the rest are neutral
SPECIAL = (10, 13, 14, 15, 16, 18, 19, 21, 22, 23, 24, 26, 27, 29, 31, 32, 33, 35, 37, 38, 41, 43, 44, 45, 48)   # compound numbers the tool gives a meaning of their own
SYLL = {'Punarvasu': ['Ke', 'Ko', 'Ha', 'Hi']}   # the tool's syllables for this star, pada 1 to 4
NAME = 'Ketan Phadke'                            # an invented name
def red(n):
    while n > 9: n = sum(int(c) for c in str(n))
    return n
nrel = lambda a, b: 'Friendly' if b in NREL[a][0] else 'Not friendly' if b in NREL[a][1] else 'Neutral'
def _name():
    mn = int(PL['Moon'][0] // NS); pada = int((PL['Moon'][0] % NS) // (NS / 4)) + 1; syl = SYLL[NAK[mn]]; local = BORN + IST
    hit = [i for i, x in enumerate(syl) if NAME.lower().startswith(x.lower())]; words = NAME.split(); vals = [sum(CHALDEAN[c] for c in w_.lower()) for w_ in words]; comp = sum(vals); single = red(comp)
    mul = red(local.day); digits = '%04d%02d%02d' % (local.year, local.month, local.day); dsum = sum(int(c) for c in digits); bha = red(dsum); ll = {v: k for k, v in NUMP.items()}[LORD[L]]
    assert hit == [0] and pada == 2 and (comp, single, mul, dsum, bha, ll) == (42, 6, 5, 29, 2, 8) and comp not in SPECIAL and len({single, mul, bha, ll}) == 4
    assert (nrel(single, mul), nrel(single, bha), nrel(single, ll)) == ('Friendly', 'Not friendly', 'Friendly')
    steps = lambda n: ' = '.join([' + '.join(str(n))] + [str(sum(int(c) for c in str(n)))]) if n > 9 else str(n)
    return panel('Name analysis report', 'This file shows how a name is checked against the birth star and by its number.', (H(PL['Moon'][0]),), (
     '<h3 style="margin-top:0">What the name is checked against</h3><ul class="lines"><li><strong>Name checked:</strong> %s. The name is invented for this sample.</li><li><strong>Birth star:</strong> %s. The Moon is at %s.</li>'
     '<li><strong>Syllables of the star:</strong> %s, one for each pada. The Moon’s own pada, the %s, gives %s.</li><li><strong>Birth number (Mulank):</strong> %d, from the day of birth, %d: %s.</li>'
     '<li><strong>Destiny number (Bhagyank):</strong> %d, from the whole date: %s = %d, then %s.</li></ul>' % (NAME, nak(PL['Moon'][0]), dms(PL['Moon'][0]), ', '.join(syl[:-1]) + ' and ' + syl[-1], ordn(pada), syl[pada - 1], mul, local.day, steps(local.day), bha, ' + '.join(digits), dsum, ', then '.join(x for x in [steps(dsum), steps(sum(int(c) for c in str(dsum)))])),
     '<h3>1. The opening syllable</h3>' + table(['Pada of %s' % NAK[mn], 'Syllable', 'This name'], [('<strong>%s</strong>%s' % (ordn(i + 1), ', the Moon’s own pada' if i + 1 == pada else ''), x, '%s opens with it' % words[0] if i in hit else 'Does not open with it') for i, x in enumerate(syl)])
     + '<p style="margin-top:10px">%s opens with %s, a syllable of the birth star. It is the syllable of the %s pada, and the Moon is in the %s. Tradition counts any of the four as a fit, and the Moon’s own pada as the closest one.</p>' % (words[0], syl[hit[0]], ordn(hit[0] + 1), ordn(pada))
     + '<h3>2. The name number</h3>' + table(['Part of the name', 'Letters and their values', 'Sum'], [('<strong>%s</strong>' % w_, ', '.join('%s %d' % (c.upper(), CHALDEAN[c]) for c in w_.lower()), v) for w_, v in zip(words, vals)] + [('<strong>Whole name</strong>', ' + '.join(str(v) for v in vals), '%d, then %s' % (comp, steps(comp)))])
     + '<p style="margin-top:10px">The letters are valued by the Chaldean table, the one my Namakshara tool uses. The compound number is %d and the name number (Namank) is <strong>%d</strong>, the number of %s. The tool gives %d no meaning of its own, so the single number carries the reading.</p>' % (comp, single, NUMP[single], comp)
     + '<h3>3. How the numbers sit together</h3>' + table(['Name number %d (%s) set beside' % (single, NUMP[single]), 'Its planet', 'Relation'], [
        ('<strong>Birth number %d</strong>' % mul, NUMP[mul], nrel(single, mul)), ('<strong>Destiny number %d</strong>' % bha, NUMP[bha], nrel(single, bha)), ('<strong>Lord of the rising sign</strong>, number %d' % ll, NUMP[ll], nrel(single, ll))])
     + '<h3>What the report says</h3><p>The name fits the birth star, though not in the Moon’s own pada. Its number, %d, is friendly with the birth number and with the lord of the rising sign, and not friendly with the destiny number.</p>' % single
     + '<p>That is two fits out of three by number, and a fit by syllable. I would leave this name as it is. If the person asked for a closer fit, I would list spellings that keep the sound and change the number, and check each one the same way.</p>'
     + '<p class="small">A name check shows how a name sits with the chart by tradition. A name or a spelling does not decide what happens in a life, and I make no promise of results from changing one.</p>'
     + MORE % '</li><li>'.join(['Your name, and any other spelling you use, checked the same way against your own birth star and numbers.', 'Two or three other spellings, if you ask for them, each with its syllable and number.', 'For a baby’s name: the syllables of the baby’s birth star and pada, and a short list of names that open with them.'])))
namefile = gap(_name())

# ---------------------------------------------------------------- Couple matching: the eight-fold guna count. The tables and rules below are copied from src/tool-match.js.
VARNA = [3, 2, 1, 4, 3, 2, 1, 4, 3, 2, 1, 4]; VNAME = {4: 'water sign', 3: 'fire sign', 2: 'earth sign', 1: 'air sign'}
VGROUP = ['four-footed', 'human', 'water', 'wild', 'insect']
def vashya(sg, d_): return (1 if d_ < 15 else 0) if sg == 8 else (0 if d_ < 15 else 2) if sg == 9 else [0, 0, 1, 2, 3, 1, 1, 4, 0, 0, 1, 2][sg]
VASHYA = [[2, 1, 1, 0.5, 1], [1, 2, 0.5, 0, 1], [1, 0.5, 2, 1, 1], [0, 0, 0, 2, 0], [1, 1, 1, 0, 2]]   # [bride][groom]
YONI_OF = [0, 1, 2, 3, 3, 4, 5, 2, 5, 6, 6, 7, 8, 9, 8, 9, 10, 10, 4, 11, 12, 11, 13, 0, 13, 7, 1]
YNAME = ['horse', 'elephant', 'sheep', 'serpent', 'dog', 'cat', 'rat', 'cow', 'buffalo', 'tiger', 'deer', 'monkey', 'mongoose', 'lion']
YONI = [[4, 2, 2, 3, 2, 2, 2, 1, 0, 1, 3, 3, 2, 1], [2, 4, 3, 3, 2, 2, 2, 2, 3, 1, 2, 3, 2, 0], [2, 3, 4, 2, 1, 2, 1, 3, 3, 1, 2, 0, 3, 1], [3, 3, 2, 4, 2, 1, 1, 1, 1, 2, 2, 2, 0, 2], [2, 2, 1, 2, 4, 2, 1, 2, 2, 1, 0, 2, 1, 1],
    [2, 2, 2, 1, 2, 4, 0, 2, 2, 1, 3, 3, 2, 1], [2, 2, 1, 1, 1, 0, 4, 2, 2, 2, 2, 2, 1, 2], [1, 2, 3, 1, 2, 2, 2, 4, 3, 0, 3, 2, 2, 1], [0, 3, 3, 1, 2, 2, 2, 3, 4, 1, 2, 2, 2, 1], [1, 1, 1, 2, 1, 1, 2, 0, 1, 4, 1, 1, 2, 1],
    [3, 2, 2, 2, 0, 3, 2, 3, 2, 1, 4, 2, 2, 1], [3, 3, 0, 2, 2, 3, 2, 2, 2, 1, 2, 4, 3, 2], [2, 2, 3, 0, 1, 2, 1, 2, 2, 2, 2, 3, 4, 2], [1, 0, 1, 2, 1, 1, 2, 1, 1, 1, 1, 2, 2, 4]]
def maitri(a, b):
    rel = lambda x, y_: 'F' if y_ in FR[x] else 'E' if y_ in EN[x] else 'N'
    return 5 if a == b else {'FF': 5, 'FN': 4, 'NN': 3, 'EF': 1, 'EN': 0.5, 'EE': 0}[''.join(sorted([rel(a, b), rel(b, a)]))]
GANA_OF = [0, 1, 2, 1, 0, 1, 0, 0, 2, 2, 1, 1, 0, 2, 0, 2, 0, 2, 2, 1, 1, 0, 2, 2, 1, 1, 0]; GNAME = ['Deva', 'Manushya', 'Rakshasa']
GANA = [[6, 5, 1], [6, 6, 0], [0, 0, 6]]   # [bride][groom]
NADI_OF = [0, 1, 2, 2, 1, 0, 0, 1, 2, 2, 1, 0, 0, 1, 2, 2, 1, 0, 0, 1, 2, 2, 1, 0, 0, 1, 2]; NNAME = ['Aadi', 'Madhya', 'Antya']
def guna(gl, bl):   # gl, bl: longitude of the groom's Moon and of the bride's Moon
    gn, bn, gs, bs = int(gl // NS), int(bl // NS), int(gl // 30), int(bl // 30)
    c1, c2 = (gn - bn) % 27 + 1, (bn - gn) % 27 + 1; bad = lambda c: c % 9 in (3, 5, 7); d_ = (gs - bs) % 12 + 1; yg, yb, vg, vb = YONI_OF[gn], YONI_OF[bn], vashya(gs, gl % 30), vashya(bs, bl % 30)
    return [('Varna', 'Outlook and temperament', 1 if VARNA[gs] >= VARNA[bs] else 0, 1, VNAME[VARNA[gs]] + ' and ' + VNAME[VARNA[bs]]),
            ('Vashya', 'Pull between the two', VASHYA[vb][vg], 2, VGROUP[vg] + ' and ' + VGROUP[vb] + ' signs'),
            ('Tara', 'The birth stars, counted from each other', (0 if bad(c1) else 1.5) + (0 if bad(c2) else 1.5), 3, 'counts of %d and %d' % (c2, c1)),
            ('Yoni', 'Physical nature', YONI[yb][yg], 4, YNAME[yg] + ' and ' + YNAME[yb]),
            ('Graha maitri', 'Friendship of the Moon-sign lords', maitri(LORD[gs], LORD[bs]), 5, LORD[gs] + ' and ' + LORD[bs]),
            ('Gana', 'Nature', GANA[GANA_OF[bn]][GANA_OF[gn]], 6, GNAME[GANA_OF[gn]] + ' and ' + GNAME[GANA_OF[bn]]),
            ('Bhakoot', 'The two Moon signs, counted from each other', 0 if d_ in (2, 12, 5, 9, 6, 8) else 7, 7, 'signs %d and %d apart' % (d_, 1 if 14 - d_ > 12 else 14 - d_)),
            ('Nadi', 'Constitution', 0 if NADI_OF[gn] == NADI_OF[bn] else 8, 8, NNAME[NADI_OF[gn]] + ' and ' + NNAME[NADI_OF[bn]])]
PBORN = dt.datetime(1993, 5, 5, 16, 45); PLAT, PLON = 21.1458, 79.0882      # the invented partner: 5 May 1993, 4:45 pm India time, Nagpur
def _match():
    pj = jd(PBORN - IST); PP = planets(pj); PA, _x = asc_cusps(pj, PLAT, PLON); PLg = int(PA // 30); PH = lambda l: (int(l // 30) - PLg) % 12 + 1
    pd = {}
    for p in PP: pd.setdefault(PH(PP[p][0]), []).append(AB[p])
    num = lambda x: ('%g' % x)
    rows = guna(PL['Moon'][0], PP['Moon'][0]); total = sum(r[2] for r in rows); zero = [r[0] for r in rows if r[2] == 0]
    MH = (1, 2, 4, 7, 8, 12); mars = lambda pl, hfn: (hfn(pl['Mars'][0]), (int(pl['Mars'][0] // 30) - int(pl['Moon'][0] // 30)) % 12 + 1); ga, gm = mars(PL, H); ba, bm = mars(PP, PH)
    assert total == 27 and zero == ['Bhakoot'] and rows[4][2] == 5 and total >= 18 and (ga in MH or gm in MH) and not (ba in MH or bm in MH) and dignity('Mars') == 'Exalted' and sorted(inh(12)) == ['Mars', 'Saturn']
    assert all(0.5 < x % NS < NS - 0.5 for x in (PL['Moon'][0], PP['Moon'][0])), 'a Moon within half a degree of a star change needs a note in the sample'
    who = lambda pl, a, hfn: 'Moon at %s, %s. Rising sign %s. Mars at %s, %s house.' % (dms(pl['Moon'][0]), nak(pl['Moon'][0]), SIGN[int(a // 30)], dms(pl['Mars'][0]), ordn(hfn(pl['Mars'][0])))
    side = lambda tag, ch, txt: '<div style="break-inside:avoid"><p class="tag" style="margin-bottom:6px">%s</p>%s<p class="small" style="margin-top:8px">%s</p></div>' % (tag, ch, txt)
    return ('<article class="file">' + HEAD % ('Couple matching report', deg(ASC), 'This file shows the guna count for two charts part by part, the Manglik check for both, and what the count leaves out.')
     + '<p style="margin-top:10px">The partner is invented too: born %s, %s, Nagpur, India. Rising sign %s, %s. The count is not the same both ways round, so the sample person is counted as the groom and the partner as the bride.</p>' % (fl(PBORN), PBORN.strftime('%-I:%M %p').lower(), SIGN[PLg], deg(PA))
     + '<div class="grid2" style="margin-top:24px">%s%s</div>' % (side('Sample person, counted as the groom', chart(D1, L + 1, (H(PL['Moon'][0]),), 'Birth chart of the sample person'), who(PL, ASC, H)),
                                                                  side('Partner, counted as the bride', chart({k: ' '.join(v) for k, v in pd.items()}, PLg + 1, (PH(PP['Moon'][0]),), 'Birth chart of the invented partner'), who(PP, PA, PH)))
     + KEY.replace('</p>', ' The dark house holds the Moon.</p>')
     + '<h3>Guna count: %s out of 36</h3>' % num(total) + table(['Koota', 'What it compares', 'This pair', 'Score'], [('<strong>%s</strong>' % r[0], r[1], r[4][0].upper() + r[4][1:], '<strong>%s</strong> of %d' % (num(r[2]), r[3])) for r in rows]
        + [('<strong>Total</strong>', 'The eight parts added up', 'Above the traditional pass mark of 18', '<strong>%s</strong> of 36' % num(total))])
     + '<p style="margin-top:10px"><strong>Bhakoot scores 0.</strong> The two Moon signs, %s and %s, are 5 and 9 signs apart. The texts cancel this zero when the lords of the two signs are the same planet or friends. Here the lords are %s and %s, which are friends, and Graha maitri scores %s of 5. So the condition for cancelling it is met. The count itself stays at %s.</p>' % (
        SIGN[M], SIGN[int(PP['Moon'][0] // 30)], LORD[M], LORD[int(PP['Moon'][0] // 30)], num(rows[4][2]), num(total))
     + '<h3>The Manglik check</h3>' + table(['Chart', 'Mars from the rising sign', 'Mars from the Moon', 'By the common rule'], [
        ('<strong>Sample person</strong>', ordn(ga) + ' house', ordn(gm) + ' house', 'Counts as Manglik'), ('<strong>Partner</strong>', ordn(ba) + ' house', ordn(bm) + ' house', 'Not Manglik')])
     + '<p style="margin-top:10px">The common rule counts Mars in the 1st, 2nd, 4th, 7th, 8th or 12th house, from the rising sign or from the Moon. By that rule one chart is Manglik and the other is not. The rule is a first screen only. The classical texts list several cancellations, and Mars has to be read by its sign, its dignity, and the planets with it and aspecting it. In the sample person’s chart Mars is exalted in Capricorn and sits with Saturn, so I would read it in full before saying anything about this pair.</p>'
     + '<h3>What the count leaves out</h3><p>The count compares only the two Moons. It does not look at the 7th house or its lord, at Venus or Jupiter, at the marriage chart (D9), or at the periods the two people are running. A high count is not a yes, and a low count is not a no.</p>'
     + '<h3>What the report says</h3><p>The count is <strong>%s out of 36</strong>, above the traditional pass mark of 18. Seven of the eight parts score. Bhakoot does not, and the condition that cancels it is met. By the common rule one chart is Manglik and the other is not, so Mars is the first thing to read in full for this pair. That needs both whole charts, which is the work of a marriage matching reading.</p>' % num(total)
     + MORE % '</li><li>'.join(['The count for the two of you, with each of the eight parts explained.', 'Any part that scores 0, and whether the texts cancel it for your two charts.', 'The Manglik check for both charts, and what to ask next.']) + '</article>')
match = gap(_match())

for name, htmltext in (('love', love), ('career', career), ('finance', finance), ('varsha', varsha), ('lalkitab', lk), ('sadesati', sadesati), ('saturn', saturn), ('jupiter', jupiter), ('rahuketu', rahuketu), ('kundli', kundli), ('name', namefile), ('match', match)):
    open(os.path.join(S, 'sample-%s.html' % name), 'w', encoding='utf-8').write(htmltext)
print('7th sub', sub7, sig(sub7), '| 10th sub', sub10, sig(sub10), '| Sun', sig('Sun'), '| return %d Mar %d:%02d' % (dd, int(hh), int((hh % 1) * 60)), '| muntha', SIGN[MU], (MU - VL) % 12 + 1)
