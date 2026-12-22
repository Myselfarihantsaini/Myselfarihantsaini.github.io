# Newer free tools (Moon sign and dasha, kundli matching, Sade Sati, scent, gemstone guide) and the live sky panel on the home page.
# They share js/astro-engine.js (the same engine as the 5-minute kundli) and js/tool-common.js.
import os
from core import *
import core, toolpages
from toolpages import TOOL_CSP, ENGINE

SRC = os.path.join(ROOT, 'src')
SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
def fld(i, l, t='text', x=''): return '<div class="field"><label for="%s">%s</label><input id="%s" type="%s" autocomplete="off"%s></div>' % (i, l, i, t, x)
def sign_select(i, label): return '<div class="field"><label for="%s">%s</label><select id="%s"><option value="">Choose</option>%s</select></div>' % (i, label, i, ''.join('<option value="%d">%s</option>' % (k, s) for k, s in enumerate(SIGNS)))
def birth(p, time_label='Time of birth', legend=''):
    return (('<h3 style="margin:8px 0 14px">%s</h3>' % legend if legend else '') + '<div class="fields">%s%s</div>' % (fld(p + '-date', 'Date of birth', 'date'), fld(p + '-time', time_label, 'time'))
      + '<div class="field"><label for="%s-place">Town or city of birth</label><div style="display:flex;gap:10px"><input id="%s-place" type="text" autocomplete="off" style="flex:1;min-width:0"><button type="button" class="btn line" id="%s-find">Find</button></div>'
        '<p class="small" id="%s-found" style="margin-top:8px" role="status"></p><div id="%s-list" class="dots" style="margin-top:8px"></div></div>' % (p, p, p, p, p)
      + '<details style="margin-bottom:24px"><summary>Enter the position yourself</summary><div class="fields" style="margin-top:14px">%s%s%s</div><p class="small">North and east are positive. India is 5.5 hours ahead of UTC.</p></details>' % (
          fld(p + '-lat', 'Latitude', 'text', ' inputmode="decimal"'), fld(p + '-lon', 'Longitude', 'text', ' inputmode="decimal"'), fld(p + '-tz', 'Hours ahead of UTC', 'text', ' inputmode="decimal"')))
H2 = '<h2 style="font-size:24px;font-family:var(--tx);font-weight:700;color:var(--ink);margin-bottom:14px">%s</h2>'

NEW = []   # (slug, name, short)
def tool(slug, name, title, desc, lede, form, about, short, js, btn_label, wide=False, faqs=()):
    NEW.append((slug, name, short))
    path = 'tools/%s/index.html' % slug
    def fn():
        allt = [(toolpages.T[o]['name'], 'tools/%s/' % o, toolpages.T[o]['short']) for o in toolpages.ORDER] + [('Astro-vastu directions', 'tools/astro-vastu/', 'Where each planet of your chart falls in your home.')] + [(n, 'tools/%s/' % s, sh) for s, n, sh in NEW]
        others = ''.join('<div class="row"><div><h3><a href="%s">%s</a></h3><p>%s</p></div></div>' % (href(u), n, d) for n, u, d in allt if u != 'tools/%s/' % slug)
        return (phead(name, lede, crumbs=[('Free tools', 'tools/')], extra='<p class="small" style="color:var(--hot)">Free. Worked out in your own browser. Nothing you type is stored. <a href="https://wa.me/?text=%s" rel="noopener">Share on WhatsApp</a></p>' % __import__('urllib.parse').parse.quote(name + ' (free): ' + canon(path)))
          + sec('<form id="%s-form" novalidate style="max-width:%dpx">%s<p class="err" id="%s-err" role="alert"></p><button class="btn dark" type="submit">%s</button></form>' % (js, 1100 if wide else 820, form, js, btn_label))
          + '<div class="wash"><div class="wrap"><div id="%s-out" hidden style="padding:var(--gap) 0;scroll-margin-top:10px"></div></div></div>' % js
          + '<script src="%s" defer></script><script src="%s" defer></script><script src="app.js" defer></script>' % (href('js/astro-engine.js'), href('js/tool-common.js'))
          + sec(about().replace('ARTICLE', href('posts/kundli-matching-before-marriage-36-gunas-manglik-dosha.html')).replace('NADIPOST', href('posts/nadi-dosha-bhakoot-dosha-cancellation.html')).replace('BTN', btn('Marriage matching reading', 'kundli-matching-consultation.html', 'dark')), 'band') + (sec('<div class="grid2"><h2>Common questions</h2><div>%s</div></div>' % faq(list(faqs))) if faqs else '') + sec('<h2>Other free tools</h2><div class="rows" style="margin-top:28px">%s</div>' % others, 'band' if faqs else ''))
    PAGES.append(dict(path=path, title=title, desc=desc, fn=fn, csp=TOOL_CSP, ld=lambda: [ld({'@context': 'https://schema.org', '@type': 'WebApplication', 'name': name, 'url': canon(path), 'description': desc,
        'applicationCategory': 'LifestyleApplication', 'operatingSystem': 'Any', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'INR'}}), crumbs_ld(path, [('Free tools', 'tools/')], name)] + ([faq_ld(list(faqs))] if faqs else [])))
two_col = lambda a_t, a, b_t, b: '<div class="grid2"><div class="stack"><h2>%s</h2>%s</div><div class="stack"><h2>%s</h2>%s</div></div>' % (a_t, a, b_t, b)

tool('moon-sign-nakshatra', 'Moon sign, nakshatra and dasha', 'Moon sign, nakshatra and dasha calculator (Vedic)', 'Find your Vedic Moon sign (rashi), birth star (nakshatra) and pada, rising sign and your Vimshottari dasha periods from your birth details. Free, and nothing is stored.',
  'Your Vedic Moon sign (rashi), your birth star and its pada, your rising sign, and the planetary periods you are running.', H2 % 'Your birth details' + birth('rs', 'Time of birth (if known)'),
  lambda: two_col('What these are', '<p>Your <strong>Moon sign</strong> is the sign the Moon was in when you were born. Vedic astrology reads your mind and daily life from it, and counts Sade Sati from it.</p><p>Your <strong>nakshatra</strong> is the star group, one of 27, that the Moon was in. It sets the planet whose period you were born in.</p>',
          'Why it can differ from your Western sign', '<p>Vedic astrology uses the actual star positions, which sit about 24 degrees behind the Western zodiac. Most people move back one sign.</p><p><a href="%s">Read: Moon sign vs Sun sign</a></p><p>%s</p>' % (href('posts/moon-sign-vs-sun-sign-vedic-astrology.html'), btn('What a full reading covers', 'vedic-kundli-reading.html', 'dark'))),
  'Your Moon sign, birth star and the dasha periods you are running.', 'rs', 'Show my Moon sign', faqs=[('How do I find my Moon sign (rashi)?', 'Enter your date, time and place of birth. The calculator works out where the Moon was in the Vedic zodiac at that moment. That sign is your rashi.'),
  ('Why is my Vedic sign different from my Western sign?', 'Vedic astrology uses the star-based zodiac, which sits about 24 degrees behind the Western one. Most placements move back one sign.'),
  ('Do I need my exact birth time?', 'For the Moon sign, the time matters only on days when the Moon changes sign. For the rising sign and the dasha dates, the exact time matters.')])

tool('kundli-matching', 'Kundli matching', 'Kundli matching by date of birth: guna milan out of 36', 'Free kundli matching for marriage: the eight-fold guna count out of 36 from both Moon signs and birth stars, with the Manglik check and what the count leaves out. Nothing is stored.',
  'The traditional guna count out of 36 for two people, the Manglik check, and what the count does not show.', '<div class="grid2">' + '<div>' + birth('ma', legend='Groom') + '</div><div>' + birth('mb', legend='Bride') + '</div></div>',
  lambda: two_col('How the count works', '<p>The eight-fold method (Ashtakoot) compares the two Moons on eight points, from temperament to constitution, and adds them up to 36. Eighteen is the traditional pass mark.</p><p>The method gives the two people different roles, so the boxes are labelled groom and bride.</p>',
          'Why 36 points are not enough', '<p>The count looks at the Moons only. The 7th house, Venus, the marriage chart (D9) and the timing in both charts decide far more.</p><p><a href="ARTICLE">Read: why 36 gunas are not enough</a><br><a href="NADIPOST">Read: Nadi and Bhakoot dosha, and when they are cancelled</a></p><p>BTN</p>'),
  'The guna count out of 36 for two people, with the Manglik check.', 'm', 'Match the two charts', wide=True, faqs=[('How many gunas are needed for marriage?', 'Eighteen out of 36 is the traditional pass mark. It is a convention. The count compares only the two Moons, so the full charts should still be read.'),
  ('Is this kundli matching free?', 'Yes. It runs in your browser, and nothing you type is stored or sent.'),
  ('What if Nadi or Bhakoot scores zero?', 'The texts allow exceptions for both. The result tells you when either scores zero and what the usual exception is.')])

tool('sade-sati', 'Sade Sati calculator', 'Sade Sati calculator: your dates by Moon sign', 'Free Sade Sati calculator. Choose your Moon sign to see whether you are in Sade Sati now, the dates of each of its three phases across your life, and the two shorter dhaiya passages.',
  'See whether you are in Sade Sati now, and the dates of each phase across your life.', H2 % 'Your Moon sign' + '<div class="fields">%s%s</div><p class="small" style="margin-bottom:20px">Not sure of your Moon sign? <a href="../moon-sign-nakshatra/">Find it here</a>.</p>' % (sign_select('ss-sign', 'Moon sign (rashi)'), fld('ss-year', 'Year of birth (optional)', 'text', ' inputmode="numeric" maxlength="4"')),
  lambda: two_col('What Sade Sati is', '<p>Saturn takes about two and a half years to cross a sign. Sade Sati is the seven and a half years it spends in the sign before your Moon, in your Moon sign, and in the sign after it.</p><p>It comes round about every 29 years, so most people meet it two or three times.</p>',
          'What it is not', '<p>It is not a sentence. Saturn asks for work, patience and fewer shortcuts, and many people build their careers in these years.</p><p>How it goes depends on Saturn in your own chart, which this page cannot see.</p><p><a href="%s">Read: Sade Sati explained</a></p><p>%s</p>' % (href('posts/sade-sati-phases-dates-meaning.html'), btn('Ask one question about it', 'one-question/', 'dark'))),
  'Whether you are in Sade Sati now, and the dates of each phase.', 'ss', 'Show my Sade Sati', faqs=[('How long does Sade Sati last?', 'About seven and a half years: roughly two and a half years each in the sign before your Moon sign, in your Moon sign and in the sign after it.'),
  ('How do I know if I am in Sade Sati?', 'Choose your Moon sign. The calculator shows whether Saturn is in one of those three signs today, and the dates of each phase.'),
  ('Is Sade Sati always bad?', 'No. It is a demanding period, and many people build their careers in it. How it goes depends on Saturn in your own chart.')])

tool('scent-by-venus', 'Your scent by Venus sign', 'Your scent by Vedic Venus sign: a perfume guide', 'A light-hearted perfume guide from your Vedic Venus sign: the scent family and notes that go with it, and what your Moon sign reaches for at home. Free, and nothing is stored.',
  'The scent family that goes with your Vedic Venus sign, and what your Moon reaches for at home.', H2 % 'Your birth details' + '<div class="fields">%s%s</div>' % (fld('sc-date', 'Date of birth', 'date'), fld('sc-time', 'Time of birth (if known)', 'time')),
  lambda: two_col('Why Venus', '<p>In a birth chart Venus stands for taste: what you find beautiful, what you wear and what you like around you. Its sign colours that taste.</p><p>The notes come from the sign’s ruling planet and its element.</p>',
          'For fun, not a remedy', '<p>This is a guide to taste. It is not a remedy and it does not change anything in your chart.</p><p>%s</p>' % btn('See the readings', 'astrology/', 'dark')),
  'The perfume notes that go with your Vedic Venus sign.', 'sc', 'Show my scent')

tool('gemstone-by-rising-sign', 'Gemstone guide by rising sign', 'Which gemstone for my rising sign? A guide by lagna', 'A free guide to gemstones by rising sign (lagna): which planets rule the helpful houses for you, the stone linked with each, and why a stone still needs your whole chart.',
  'Which planets rule the helpful houses for your rising sign, and the stone traditionally linked with each.', H2 % 'Your rising sign' + '<div class="fields">%s</div><p class="small" style="margin-bottom:20px">Not sure of your rising sign? <a href="../moon-sign-nakshatra/">Find it here</a> with your birth time and place.</p>' % sign_select('gm-sign', 'Rising sign (lagna)'),
  lambda: two_col('The rule this follows', '<p>A stone strengthens the planet it belongs to. So the classical rule considers stones only for planets that rule helpful houses for your rising sign: the 1st, 5th and 9th.</p><p>A planet that rules a difficult house is not strengthened, however popular its stone.</p>',
          'Before you buy anything', '<p>The same planet can be well placed in one chart and badly placed in another. I suggest a stone only after reading the whole chart, and free remedies come first.</p><p><a href="%s">Read: gemstones by rising sign</a></p><p>%s</p>' % (href('posts/gemstones-by-rising-sign-lagna.html'), btn('Gemstones at Shambhavaa', 'gems/', 'dark'))),
  'Which stones the classical rule considers for your rising sign.', 'gm', 'Show the guide')

def fix(html):   # links inside the matching tool's notes
    return html
def files():
    rd = lambda n: open(os.path.join(SRC, n), encoding='utf-8').read()
    out = {'js/astro-engine.js': ENGINE, 'js/tool-common.js': rd('tool-common.js'), 'js/sky.js': rd('sky.js')}
    for slug, f in (('moon-sign-nakshatra', 'tool-rashi.js'), ('kundli-matching', 'tool-match.js'), ('sade-sati', 'tool-sadesati.js'), ('scent-by-venus', 'tool-scent.js'), ('gemstone-by-rising-sign', 'tool-gem.js'), ('janma-finder', 'tool-janma.js')):
        out['tools/%s/app.js' % slug] = rd(f)
    return out

def sky_section():
    """The live sky panel for the home page."""
    g = ''.join('<g data-h="%d"><polygon points="%s"/><text class="n" x="%d" y="%d" style="font-size:12px"></text><text class="l" x="%d" y="%d"></text></g>' % (n, core._POLY[n], core._AT[n][0], core._AT[n][1], core._AT[n][0], core._AT[n][1] + 13) for n in range(1, 13))
    return sec('<div class="grid2 center" id="sky" data-house=\'%s\'><div class="stack"><h2>The sky right now</h2><p class="lede" id="sky-now">The positions of the planets today, worked out in your browser.</p>'
               '<div class="field" style="max-width:320px"><label for="sky-sign">Your rising sign</label><select id="sky-sign"><option value="">Choose</option>%s</select></div><div id="sky-you"></div>'
               '<p class="small">Don’t know your rising sign? <a href="%s">Find it in a minute</a>.</p></div>'
               '<div><svg class="kundli" viewBox="-1 -1 302 302" role="img" aria-label="Today’s sky drawn as a North Indian chart">%s</svg></div></div>'
               '<script src="%s" defer></script><script src="%s" defer></script><script src="%s" defer></script>' % (
                   json.dumps({str(k): v for k, v in HOUSE.items()}), ''.join('<option value="%d">%s</option>' % (k, s) for k, s in enumerate(SIGNS)), href('tools/moon-sign-nakshatra/'), g, href('js/astro-engine.js'), href('js/tool-common.js'), href('js/sky.js')), 'wash')
