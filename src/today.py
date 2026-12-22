# "How will your day be?": a daily reading for each Moon sign, worked out in the visitor's browser from where the Moon is at that moment.
# Nothing is uploaded each day: the page works the day out by itself, and the date changes at midnight in the visitor's own time zone.
# The words below are the single source. The script reads them, and so does the table on the page.
# Rule followed: the Moon's house counted from the Moon sign (Chandra gochar), with the birth star (tara bala) as a second check.
# Wording stays with tradition: no health, money or legal advice, and nothing is promised.
import json
from core import *
import newtools, posts_new

SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
HINDI = ['Mesha', 'Vrishabha', 'Mithuna', 'Karka', 'Simha', 'Kanya', 'Tula', 'Vrishchika', 'Dhanu', 'Makara', 'Kumbha', 'Meena']
ORD = ['', '1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th', '10th', '11th', '12th']
TONE = {'good': 'A supportive day', 'mixed': 'A mixed day', 'quiet': 'A quiet day', 'low': 'A day to keep simple'}
HOUSE = {
 1: ('good', 'In Vedic astrology this is a favourable place. The day is about you, and feelings sit closer to the surface. Traditionally good for personal matters and for starting something of your own.'),
 2: ('mixed', 'This is the house of family and speech, and tradition calls it a mixed day. Family conversations come up, and careful words go further than quick ones.'),
 3: ('good', 'This is the house of courage, effort and short journeys, a favourable place. Traditionally good for messages, meetings, travel nearby and anything that needs initiative.'),
 4: ('quiet', 'This is the house of home and mother, traditionally a quieter day. Matters at home ask for attention, and the day suits rest and family more than big moves.'),
 5: ('mixed', 'This is the house of children, study and ideas, a mixed place in the tradition. It suits learning, creative work and time with children. Decisions are better thought through than rushed.'),
 6: ('good', 'This is the house of work and competition, a favourable place. Traditionally read as a good day for clearing pending work and for steady effort.'),
 7: ('good', 'This is the house of the partner and of other people, a favourable place. Traditionally good for meetings, agreements and time with your spouse or partner.'),
 8: ('low', 'This is Chandrashtama, traditionally the low point of the lunar month for your sign. Tradition reads it as a day for simple plans and rest, and as less suited than usual to an important beginning.'),
 9: ('mixed', 'This is the house of elders, teachers and faith, a mixed place in the tradition. It suits prayer, learning, advice from elders and long-distance matters. Results come slowly.'),
 10: ('good', 'This is the house of work and reputation, a favourable place. Traditionally read as a good day for work that other people will see.'),
 11: ('good', 'This is the house of gains and friends, a favourable place and traditionally the easiest of the twelve. Good for friends, groups, and asking for what you want.'),
 12: ('quiet', 'This is the house of expenses, distance and rest, traditionally a day for winding down. It suits rest, prayer and finishing things more than starting them.')}
TARA = [('Janma', 'mixed', 'today’s star is in your Janma group, the group of your own birth star. Tradition treats it as a sensitive day: fine for routine, less so for big beginnings.'),
        ('Sampat', 'good', 'today’s star is in your Sampat group, the star of gain. Traditionally favourable.'),
        ('Vipat', 'care', 'today’s star is in your Vipat group. Traditionally a day for caution with new starts.'),
        ('Kshema', 'good', 'today’s star is in your Kshema group, the star of well-being. Traditionally favourable.'),
        ('Pratyari', 'care', 'today’s star is in your Pratyari group. Traditionally a day of small obstacles, when patience helps.'),
        ('Sadhana', 'good', 'today’s star is in your Sadhana group, the star of achievement. Traditionally favourable for effort.'),
        ('Naidhana', 'care', 'today’s star is in your Naidhana group. Traditionally the least favourable of the nine, so the day is kept simple.'),
        ('Mitra', 'good', 'today’s star is in your Mitra group, the friendly star. Traditionally favourable.'),
        ('Parama Mitra', 'good', 'today’s star is in your Parama Mitra group, the closest friend. Traditionally very favourable.')]
WEEK = [('the Sun (Surya)', 'Om Hraam Hreem Hraum Sah Suryaya Namah'), ('the Moon (Chandra)', 'Om Shraam Shreem Shraum Sah Chandramase Namah'), ('Mars (Mangal)', 'Om Kraam Kreem Kraum Sah Bhaumaya Namah'),
        ('Mercury (Budh)', 'Om Braam Breem Braum Sah Budhaya Namah'), ('Jupiter (Guru)', 'Om Graam Greem Graum Sah Gurave Namah'), ('Venus (Shukra)', 'Om Draam Dreem Draum Sah Shukraya Namah'),
        ('Saturn (Shani)', 'Om Praam Preem Praum Sah Shanaischaraya Namah')]
TITHI = ['Pratipada', 'Dwitiya', 'Tritiya', 'Chaturthi', 'Panchami', 'Shashthi', 'Saptami', 'Ashtami', 'Navami', 'Dashami', 'Ekadashi', 'Dwadashi', 'Trayodashi', 'Chaturdashi']
NAKS = [n[0] for n in posts_new.NAK]
# Every word the script prints. A {blank} is filled in by the script. A page in another language gives the script the same keys in its own words (see hindi.py).
WORDS = dict(choose='Choose', lsign='Your Moon sign', lstar='Your birth star, if you know it', date='{wd} {d} {mo}',
             clock='{h}:{m}{p}', parts=[[0, ' am'], [12, ' pm']], when=['about {t} today', 'about {t} tomorrow', 'about {t} on {wd}'], until=', until {when}',
             paksha=['Shukla ', 'Krishna '], pn=['Purnima', 'Amavasya'], c1='Moon in', c2='{sign}', aria='The twelve signs in a ring{top}. The Moon is in {sign}.', ariaTop=' with {sign} at the top',
             noneHead='The Moon is in {sign}', none='Choose your Moon sign to see which house that is for you, and how tradition reads the day.', find='Not sure of your Moon sign? <a href="{u}">Find it free</a>.',
             lead='The Moon is in {sign}, your {ord} house.', move='From {when} the Moon moves into {sign}, your {ord} house: {tone}.', star='By your birth star:', tomorrow='Tomorrow', next='the Moon in your {ord} house. {tone}.',
             share='How will your day be? {sign} Moon, {date}: {tone}. {url}', wa='Share on WhatsApp', more='Today’s full reading', ask='Ask about a date that matters', open='Open today’s reading',
             day='Day', dayof='{wd}, the day of {planet}', tithi='Tithi', nak='Star', moon='Moon', mantra='Mantra of the day')
def data(sign, pick, short, slug, nak, tone, house, tara, week, tithi, wd, mo, ord, words):
    """The set of words the script needs, in one language. pick = the names in the sign list, short = the names on the wheel, slug = the name after # in a shared link."""
    return dict(sign=sign, pick=pick, short=short, slug=slug, nak=nak, tone=tone, house={str(k): list(v) for k, v in house.items()}, tara=[list(t) for t in tara], week=[list(w) for w in week], tithi=tithi, wd=wd, mo=mo, ord=ord, t=words)
DATA = data(SIGNS, ['%s (%s)' % x for x in zip(SIGNS, HINDI)], [s[:3] for s in SIGNS], [s.lower() for s in SIGNS], NAKS, TONE, HOUSE, TARA, WEEK, TITHI,
            ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'], ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], ORD, WORDS)
PATH = 'today/index.html'
HI_PATH = 'aaj-ka-rashifal/index.html'   # the same page in Hindi, built in hindi.py
ALT = dict(en=PATH, hi=HI_PATH)
FAQS = [('Is this for my Sun sign or my Moon sign?', 'Your Vedic Moon sign (rashi). In India a daily rashifal is read from the Moon sign. If you do not know yours, the free Moon sign calculator on this site finds it from your birth details.'),
        ('When does it update?', 'By itself. The page works out where the Moon is at the moment you open it, so it always shows the current day. The date changes at midnight in your own time zone, and the Moon changes house about every two and a quarter days.'),
        ('What is Chandrashtama?', 'The two and a quarter days each month when the Moon passes through the 8th sign from your Moon sign. Tradition treats it as the low point of the lunar month and keeps important beginnings for another day.'),
        ('Why is my day here different from other horoscope sites?', 'Many sites write for Sun signs, or write one general paragraph. This page follows one traditional rule: the Moon’s house counted from your Moon sign, with your birth star as a second check.'),
        ('Can I plan an important date from this?', 'Use it as a general guide. For a wedding, a move or a launch, the date is chosen from your full chart and the panchang of that day. That is done in a reading.')]

def files():
    js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'today.js'), encoding='utf-8').read().replace('/*DATA*/null', json.dumps(DATA, ensure_ascii=False))
    return {'js/today.js': js, 'js/today-bundle.js': '/* The astronomy functions and the daily reading in one file, for the journal site. */\n(function(){\n' + newtools.ENGINE + '\n' + js + '\n})();\n'}

def box(mode, path=PATH, nojs='This reading is worked out in your browser, so it needs JavaScript switched on.'):
    return ('<div id="today"%s data-more="%s" data-find="%s" data-ask="%s" data-share="%s"><noscript><p>%s</p></noscript></div>' % (
        ' data-mode="mini"' if mode == 'mini' else '', href(path[:-10]), href('tools/moon-sign-nakshatra/'), href('one-question/'), canon(path), nojs))

def home_section():
    return sec('<div class="stack"><h2>How will your day be?</h2><p class="lede">Pick your Moon sign. The answer comes from where the Moon is today, counted from your sign, and it changes by itself every day.</p></div>'
               '<div style="margin-top:32px">%s</div><script src="%s" defer></script>' % (box('mini'), href('js/today.js')))

def page_():
    def fn():
        T = lambda head, rows: '<div class="tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (''.join('<th>%s</th>' % h for h in head), ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows))
        return (phead('How will your day be?', 'Pick your Moon sign. The reading comes from where the Moon is today, counted from your sign, the way a daily rashifal is worked out. It updates by itself every day.', crumbs=[],
                      extra='<p class="small" style="color:var(--hot)">Not sure of your Moon sign? <a href="%s">Find it free</a>.</p><p class="small lang" style="color:var(--hot)"><a href="%s" lang="hi" hreflang="hi">हिंदी में पढ़ें</a></p>' % (href('tools/moon-sign-nakshatra/'), href(HI_PATH[:-10])))
          + sec(box('full') + '<script src="%s" defer></script><script src="%s" defer></script>' % (href('js/astro-engine.js'), href('js/today.js')))
          + sec('<div class="grid2"><div class="stack"><h2>How the day is worked out</h2><p>The Moon moves through all twelve signs in about 27 days, so it spends roughly two and a quarter days in each. A daily reading in Vedic astrology counts the sign the Moon is in today from your own Moon sign. That count is a house, from the 1st to the 12th, and each house has a traditional reading.</p>'
                '<p>The wheel shows it. Your sign sits at the top, the signs run round in order, and the Moon is drawn where it is right now, with today’s phase.</p></div>'
                '<div class="stack"><h2>What the page works out</h2><ul class="lines"><li><strong>The Moon’s sign</strong> and the time it changes, in your local time.</li><li><strong>Tithi:</strong> the lunar day, from the angle between the Sun and the Moon.</li>'
                '<li><strong>Star:</strong> the nakshatra the Moon is in.</li><li><strong>The day’s planet</strong> and its traditional mantra.</li></ul><p class="small">Times are worked out in your browser and are right to within a few minutes.</p></div></div>', 'band')
          + sec('<h2>The twelve houses from your Moon sign</h2>' + T(['The Moon is in your', 'Tradition reads it as', 'The day'], [(ORD[h] + ' house', TONE[HOUSE[h][0]], HOUSE[h][1]) for h in range(1, 13)]).replace('<div class="tw">', '<div class="tw" style="margin-top:28px">'))
          + sec('<div class="grid2"><div class="stack"><h2>Your birth star adds a second check</h2><p>The 27 stars are counted from your birth star to today’s star, in nine groups called taras. Five of the nine are read as favourable. If you choose your birth star above, the page adds this line to your day.</p>'
                '<p><a href="%s">Find your birth star</a></p></div><div>%s</div></div>' % (href('tools/moon-sign-nakshatra/'),
                    T(['Group', 'Name', 'Read as'], [(str(i + 1), t[0], {'good': 'Favourable', 'care': 'Caution', 'mixed': 'Sensitive'}[t[1]]) for i, t in enumerate(TARA)])), 'band')
          + sec('<h2 style="color:var(--ink)">What a daily reading cannot tell you</h2><p class="lede" style="margin-top:14px">This is the day’s weather for everyone who shares your Moon sign. It does not know your rising sign, the period you are running, or the question on your mind. For a date that matters, I read your own chart.</p><div class="acts" style="margin-top:22px">%s<a href="%s">2027 by Moon sign</a></div>' % (
              btn('Ask one question', 'book/?r=one', 'dark'), href('horoscope-2027/')), 'wash')
          + sec('<div class="grid2"><h2>Common questions</h2><div>%s</div></div>' % faq(FAQS)))
    PAGES.append(dict(path=PATH, title='How will your day be? Today’s reading by Moon sign', seo='Today’s horoscope by Moon sign: how will your day be?',
                      desc='A daily reading for your Moon sign (rashi), worked out live from where the Moon is today: your day’s house, tithi, nakshatra and the next two days. Free.', fn=fn, alt=ALT,
                      ld=lambda: [crumbs_ld(PATH, [], 'How will your day be?'), faq_ld(FAQS)]))
page_()
