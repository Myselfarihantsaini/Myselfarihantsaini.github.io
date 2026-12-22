# 2027 forecast for each Moon sign, built from where Saturn, Jupiter, Rahu and Ketu are in 2027, counted from the Moon sign.
# Dates are sidereal (Lahiri) and match the Sade Sati calculator. Each page says plainly that a Moon-sign forecast is general.
from core import *

SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
HINDI = ['Mesha', 'Vrishabha', 'Mithuna', 'Karka', 'Simha', 'Kanya', 'Tula', 'Vrishchika', 'Dhanu', 'Makara', 'Kumbha', 'Meena']
ORD = ['', '1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th', '10th', '11th', '12th']
SATURN_P = [('1 January', '3 June', 11), ('3 June', '20 October', 0), ('20 October', '31 December', 11)]
JUPITER_P = [('1 January', '25 January', 4), ('25 January', '26 June', 3), ('26 June', '26 November', 4), ('26 November', '31 December', 5)]
RAHU_SIGN, KETU_SIGN = 9, 3   # Capricorn and Cancer for the whole of 2027

SATURN = {1: 'Saturn is over your Moon, the middle phase of Sade Sati. Traditionally read as a time of heavier responsibility, when routine and discipline matter most.',
          2: 'The last phase of Sade Sati. Traditionally linked with family matters and speech. Patience is advised.',
          3: 'One of Saturn’s helpful places in Vedic astrology. Effort, courage and skills are said to pay.',
          4: 'The two-and-a-half-year passage called dhaiya. Traditionally linked with home, mother, property and peace of mind. Patience is advised.',
          5: 'Traditionally a slow stretch for decisions about study and children. Unhurried choices suit it.',
          6: 'One of Saturn’s helpful places. Disputes and obstacles are said to come under control with steady work.',
          7: 'Traditionally a testing time for marriage and partnerships. Commitments are tested, and the solid ones hold.',
          8: 'The 8th-house dhaiya. Traditionally linked with sudden changes. A careful, unhurried approach is advised.',
          9: 'Traditionally, luck feels slow and elders or teachers need your time. Long plans and higher study move with effort.',
          10: 'Career carries more load and more visibility. Results are said to come through patience and seniority.',
          11: 'One of Saturn’s helpful places. Income and long-held wishes are traditionally read as moving slowly and surely.',
          12: 'The first phase of Sade Sati. Traditionally linked with expenses, travel and distance from home.'}
JUPITER = {1: 'Jupiter is over your Moon. Traditionally a time of new starts, with more movement and spending.',
           2: 'A helpful place. Family life and income are traditionally supported, and family events go well.',
           3: 'Results are said to need extra effort. Plans change, and short travel and paperwork increase.',
           4: 'Home and property matters come up, and family needs your time.',
           5: 'A helpful place. Study, children, advice and creative work are traditionally supported.',
           6: 'Work is heavy and results are slow. Staying out of disputes is advised.',
           7: 'A helpful place. Marriage, partnerships and dealings with the public are traditionally supported.',
           8: 'A quieter, inward stretch. It is said to suit research and putting papers in order.',
           9: 'A helpful place. Fortune, teachers, long journeys and higher study are traditionally supported.',
           10: 'Work changes shape and duties shift. Steady conduct keeps your standing.',
           11: 'A helpful place. Gains and wishes are traditionally supported, and your network helps.',
           12: 'Expenses and travel rise. It is said to suit rest, spiritual practice and foreign links.'}
RAHU = {1: 'restlessness and large ambitions about yourself and your image.', 2: 'unusual turns in family conversations, which need care.',
        3: 'courage, communication and short travel, which Rahu is said to favour here.', 4: 'an unsettled home front.',
        5: 'restlessness around study, romance and children.', 6: 'rivals and competition, which Rahu is said to help with here.',
        7: 'unusual situations through partners.', 8: 'sudden turns. A careful approach is advised.',
        9: 'changing beliefs, long travel and foreign links.', 10: 'career ambition and visibility, often through unconventional work. Rahu is favoured here.',
        11: 'gains and networks, including foreign and online ones. Rahu is favoured here.', 12: 'foreign places, expenses and time alone.'}
KETU = {1: 'detachment about yourself and your image.', 2: 'a quieter family life.', 3: 'less push in efforts; siblings need time.',
        4: 'distance from home comforts.', 5: 'second thoughts about study, romance or children.', 6: 'old disputes fading, which is read as helpful.',
        7: 'distance or cooling in partnerships that needs talking through.', 8: 'an interest in the hidden side of things.', 9: 'questions about faith and teachers.',
        10: 'less attachment to status at work.', 11: 'gains mattering less; friendships thin out.', 12: 'a pull toward solitude and spiritual practice, which is read as helpful.'}
GOOD_J, GOOD_S, GOOD_R = (2, 5, 7, 9, 11), (3, 6, 11), (3, 6, 10, 11)
H = lambda sign, m: ((sign - m) % 12) + 1
SLUG = lambda m: 'horoscope-2027/%s/' % SIGNS[m].lower()
HI_SLUG = ['mesh', 'vrishabh', 'mithun', 'kark', 'singh', 'kanya', 'tula', 'vrishchik', 'dhanu', 'makar', 'kumbh', 'meen']
HI = lambda m: 'rashifal-2027/%s/' % HI_SLUG[m]   # the same page in Hindi, built in hindi.py
HI_LINK = lambda u: '<p class="small lang" style="color:var(--hot)"><a href="%s" lang="hi" hreflang="hi">हिंदी में पढ़ें</a></p>' % href(u)

def picks(m):
    """The year for one Moon sign as plain facts, with no words: the Hindi pages are written from the same list.
    good and care hold (planet, house, from, to); Rahu runs all year, so its dates are None. ss holds (from, to, phase 1 to 3)."""
    sat = [(a, b, H(s, m)) for a, b, s in SATURN_P]; jup = [(a, b, H(s, m)) for a, b, s in JUPITER_P]
    good = [('Jupiter', h, a, b) for a, b, h in jup if h in GOOD_J] + [('Saturn', h, a, b) for a, b, h in sat if h in GOOD_S]
    if H(RAHU_SIGN, m) in GOOD_R: good.append(('Rahu', H(RAHU_SIGN, m), None, None))
    care = [('Saturn', h, a, b) for a, b, h in sat if h in (12, 1, 2, 4, 8)] + [('Jupiter', h, a, b) for a, b, h in jup if h in (3, 6, 8, 12)]
    ss = [(a, b, {12: 1, 1: 2, 2: 3}[h]) for a, b, h in sat if h in (12, 1, 2)]
    return sat, jup, good, care, ss

def facts(m):
    sat, jup, good, care, ss = picks(m)
    say = lambda p, h, a, b: '%s in your %s house, %s to %s' % (p, ORD[h], a, b) if a else '%s in your %s house all year' % (p, ORD[h])
    return sat, jup, [say(*g) for g in good], [say(*c) for c in care], [(a, b, ('first', 'second', 'third')[n - 1]) for a, b, n in ss]

def sign_page(m):
    name, hi = SIGNS[m], HINDI[m]; sat, jup, good, care, ss = facts(m); rh, kh = H(RAHU_SIGN, m), H(KETU_SIGN, m)
    path = SLUG(m) + 'index.html'
    title = '%s 2027 horoscope by Moon sign (%s rashifal 2027)' % (name, hi)
    desc = '%s Moon sign in 2027: Saturn in your %s and %s houses, Jupiter in your %s, %s and %s, Rahu in your %s. The dates, what each touches, and the Sade Sati position.' % (
        name, ORD[sat[0][2]], ORD[sat[1][2]], ORD[jup[1][2]], ORD[jup[2][2]], ORD[jup[3][2]], ORD[rh])
    ss_text = ('In 2027 you are in Sade Sati: ' + '; '.join('%s phase from %s to %s' % (p, a, b) for a, b, p in ss) + '.') if ss else 'You are not in Sade Sati in 2027.'
    fq = [('Is 2027 a good year for %s Moon sign?' % name, ('The supportive stretches are: %s. ' % '; '.join(good) if good else 'No single transit stands out as strongly supportive. ') + ('The stretches that ask for care are: %s. ' % '; '.join(care) if care else '') + 'How much of this you feel depends on your own chart and the period you are running.'),
          ('Is %s in Sade Sati in 2027?' % name, ss_text + ' Sade Sati is counted from the Moon sign, not the Sun sign.'),
          ('Is this forecast for my Sun sign or my Moon sign?', 'Your Vedic Moon sign (rashi). If you are not sure of it, the free Moon sign calculator on this site works it out from your birth details.')]
    def fn():
        row = lambda p, a, b, h, txt: '<tr><td><strong>%s</strong></td><td>%s to %s</td><td>%s house</td><td>%s</td></tr>' % (p, a, b, ORD[h], txt)
        table = ('<div class="tw"><table><thead><tr><th>Planet</th><th>Dates in 2027</th><th>From your Moon</th><th>How tradition reads it</th></tr></thead><tbody>%s%s%s%s</tbody></table></div>' % (
            ''.join(row('Saturn', a, b, h, SATURN[h]) for a, b, h in sat), ''.join(row('Jupiter', a, b, h, JUPITER[h]) for a, b, h in jup),
            row('Rahu', '1 January', '31 December', rh, 'Traditionally brings ' + RAHU[rh]), row('Ketu', '1 January', '31 December', kh, 'Traditionally brings ' + KETU[kh])))
        others = ''.join('<a href="%s">%s</a>' % (href(SLUG(i)), SIGNS[i]) for i in range(12) if i != m)
        return (phead('%s in 2027' % name, 'For people whose Moon is in %s (%s rashi). Where Saturn, Jupiter, Rahu and Ketu fall from your Moon in 2027, with the dates, and how Vedic tradition reads each.' % (name, hi), crumbs=[('2027 by Moon sign', 'horoscope-2027/')],
                      extra='<p class="small" style="color:var(--hot)">Not sure of your Moon sign? <a href="%s">Find it free</a>.</p>' % href('tools/moon-sign-nakshatra/') + HI_LINK(HI(m)))
          + sec('<h2>The year at a glance</h2>' + table.replace('<div class="tw">', '<div class="tw" style="margin-top:28px">'))
          + sec('<div class="grid2"><div class="stack"><h2>Stretches that help</h2>%s</div><div class="stack"><h2>Stretches that ask for care</h2>%s</div></div>' % (
              '<ul class="lines">%s</ul>' % ''.join('<li>%s.</li>' % g for g in good) if good else '<p>No transit stands out as strongly supportive this year. Steady work matters more than timing.</p>',
              '<ul class="lines">%s</ul>' % ''.join('<li>%s.</li>' % g for g in care) if care else '<p>No transit stands out as demanding this year.</p>'), 'band')
          + sec('<div class="grid2"><div class="stack"><h2>Saturn</h2><p>Saturn moves from Pisces into Aries on 3 June 2027 and steps back into Pisces on 20 October. %s</p><p>%s</p><p><a href="%s">See every Sade Sati date for your Moon sign</a></p></div>'
                '<div class="stack"><h2>Jupiter</h2><p>Jupiter spends 25 January to 26 June in Cancer, then returns to Leo, and enters Virgo on 26 November. For you that is the %s, %s and %s houses in turn.</p><p>Jupiter is traditionally most helpful in the 2nd, 5th, 7th, 9th and 11th houses from the Moon.</p></div></div>' % (
                    ss_text, 'Saturn is traditionally most helpful in the 3rd, 6th and 11th houses from the Moon.', href('tools/sade-sati/'), ORD[jup[1][2]], ORD[jup[2][2]], ORD[jup[3][2]]))
          + sec('<h2 style="color:var(--ink)">What this cannot tell you</h2><p class="lede" style="margin-top:14px">A forecast by Moon sign is the weather for everyone born under that sign. Your own result depends on your rising sign, where these planets sit in your birth chart, and the dasha period you are running. In a reading I check those before I name a month.</p><div class="acts" style="margin-top:22px">%s<a href="%s">Year ahead 2027 report</a></div>' % (
              btn('Ask one question about 2027', 'book/?r=one', 'dark'), href('dasha-transit-reading.html')), 'wash')
          + sec('<div class="grid2"><h2>Common questions</h2><div>%s</div></div>' % faq(fq))
          + sec('<h2>Other Moon signs in 2027</h2><div class="dots" style="margin-top:20px">%s</div>' % others, 'band'))
    PAGES.append(dict(path=path, title=title, seo='%s 2027 horoscope by Moon sign (%s rashifal)' % (name, hi), desc=desc, fn=fn, alt=dict(en=path, hi=HI(m) + 'index.html'),
                      ld=lambda: [crumbs_ld(path, [('2027 by Moon sign', 'horoscope-2027/')], '%s in 2027' % name), faq_ld(fq)]))

def index_page():
    def fn():
        rows = ''
        for m in range(12):
            sat, jup, good, care, ss = facts(m)
            rows += '<div class="row"><div><h3><a href="%s">%s (%s)</a></h3><p>Saturn in your %s house, then your %s from 3 June. Jupiter in your %s house from 25 January, then your %s from 26 June. %s</p></div><div><a class="btn line" href="%s">Read</a></div></div>' % (
                href(SLUG(m)), SIGNS[m], HINDI[m], ORD[sat[0][2]], ORD[sat[1][2]], ORD[jup[1][2]], ORD[jup[2][2]], ('In Sade Sati all year.' if len(ss) == len(sat) else 'In Sade Sati for part of the year: ' + ' and '.join('%s to %s' % (a, b) for a, b, n in ss) + '.') if ss else 'Not in Sade Sati.', href(SLUG(m)))
        return (phead('2027 by Moon sign', 'The 2027 forecast for each Vedic Moon sign (rashi), from where Saturn, Jupiter, Rahu and Ketu fall that year.', crumbs=[],
                      extra='<p class="small" style="color:var(--hot)">Read your Moon sign, not your Sun sign. <a href="%s">Find your Moon sign free</a>.</p>' % href('tools/moon-sign-nakshatra/') + HI_LINK('rashifal-2027/'))
          + sec('<h2>Choose your Moon sign</h2><div class="rows" style="margin-top:24px">%s</div>' % rows)
          + sec('<div class="grid2"><div class="stack"><h2>The main moves of 2027</h2><ul class="lines"><li><strong>Saturn:</strong> Pisces until 3 June, Aries from 3 June to 20 October, then Pisces again until February 2028.</li>'
                '<li><strong>Jupiter:</strong> Leo until 25 January, Cancer until 26 June, Leo until 26 November, then Virgo.</li><li><strong>Rahu and Ketu:</strong> Capricorn and Cancer all year.</li></ul></div>'
                '<div class="stack"><h2>How to read it</h2><p>These pages count each planet’s house from your Moon sign, the way an Indian rashifal does. It is general by nature. Your rising sign and your running dasha decide what you actually feel.</p><p><a href="%s">Read: Saturn in Aries 2027</a><br><a href="%s">Read: Sade Sati explained</a></p></div></div>' % (
                    href('posts/saturn-in-aries-2027-dates-by-moon-sign.html'), href('posts/sade-sati-phases-dates-meaning.html')), 'band'))
    PAGES.append(dict(path='horoscope-2027/index.html', title='2027 horoscope by Moon sign: all 12 rashis', desc='The 2027 forecast for all 12 Vedic Moon signs: where Saturn, Jupiter, Rahu and Ketu fall from your Moon, the dates they change sign, and which signs are in Sade Sati.', fn=fn, alt=dict(en='horoscope-2027/index.html', hi='rashifal-2027/index.html'),
                      ld=lambda: [crumbs_ld('horoscope-2027/index.html', [], '2027 by Moon sign'), ld({'@context': 'https://schema.org', '@type': 'ItemList', 'itemListElement': [
                          {'@type': 'ListItem', 'position': i + 1, 'url': canon(SLUG(i) + 'index.html'), 'name': '%s 2027 horoscope' % SIGNS[i]} for i in range(12)]})]))

index_page()
for _m in range(12): sign_page(_m)
