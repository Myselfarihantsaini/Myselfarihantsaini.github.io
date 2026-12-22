# Shambhavaa static-site generator: shared layout and helpers.
# Run:  python3 src/build.py            -> out/   (the real site)
#       PREVIEW=1 python3 src/build.py  -> out/   (same pages, links written with index.html for a file preview)
import os, json, html, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get('OUTDIR') or os.path.join(ROOT, 'out')
PREVIEW = os.environ.get('PREVIEW') == '1'
SITE = 'https://shambhavaa.com/'
WA_NUM = '919057918251'
WA = 'https://wa.me/' + WA_NUM
ADSENSE = 'ca-pub-9194178610009666'
UPI_ID = os.environ.get('UPI_ID', '')   # the UPI step on the booking page stays off until Arihant confirms the ID; build with UPI_ID=<id> to switch it on
UPI_NAME = 'Arihant Saini'
# Address of the reviews web app (src/reviews-api.gs, inside the "Shambhavaa reviews" Google Sheet). Empty = reviews go by WhatsApp as before.
REVIEWS_API = os.environ.get('REVIEWS_API', 'https://script.google.com/macros/s/AKfycby7qbySQcUBwLIp_Czgd-H_IINvOyrT4GRHR6yfBa6NptA14DXxqprtPO8QLGkydeL6RQ/exec')
LIVE = SITE  # pages that already exist on the live site and are kept as they are

# Fees. India figures and the rupee anchors for other countries are Arihant's (rules, section 7).
FEES = {
 'IN': dict(s='₹', name='India', money='rupees', one='499', topic='', full='1,499', match='3,100', manifest='1,100', blueprint='', classes='5,551', rep='799', repv='899', replk='999'),
 'US': dict(s='$', name='the United States', money='US dollars', one='21', topic='59', full='119', match='229', manifest='55', blueprint='351', classes='59', rep='29', repv='33', replk='35'),
 'GB': dict(s='£', name='the United Kingdom', money='pounds', one='17', topic='47', full='95', match='179', manifest='45', blueprint='279', classes='45', rep='23', repv='25', replk='27'),
 'EU': dict(s='€', name='Europe', money='euros', one='19', topic='55', full='109', match='215', manifest='49', blueprint='329', classes='55', rep='27', repv='31', replk='33'),
 'AU': dict(s='A$', name='Australia', money='Australian dollars', one='35', topic='89', full='185', match='355', manifest='85', blueprint='549', classes='89', rep='45', repv='49', replk='55'),
 'CA': dict(s='C$', name='Canada', money='Canadian dollars', one='29', topic='85', full='169', match='329', manifest='79', blueprint='499', classes='85', rep='39', repv='47', replk='49'),
}
# rep = written reports (transit, love, career, finance); repv = varshphal; replk = Lal Kitab. 'year' and 'reports' show the same fee as rep.
for _f in FEES.values(): _f['year'] = _f['reports'] = _f['rep']
for _f in FEES.values(): _f['vastu'] = _f['full']   # the astro-vastu reading costs the same as the full reading
for _k, _v in (('IN', '999'), ('US', '49'), ('GB', '39'), ('EU', '45'), ('AU', '75'), ('CA', '69')): FEES[_k]['num'] = _v   # numerology reading
for _k, _r in (('IN', 1), ('US', 93), ('GB', 119), ('EU', 100), ('AU', 60), ('CA', 65)): FEES[_k]['inr'] = _r   # rupees per unit, for 'about' figures only
COURSE_INR = '3,500'   # Learn Astrology course: the same rupee fee in every country
FEES['XX'] = dict(FEES['US'], name='your country')

CUR = ''   # path of the page being written, e.g. 'book/index.html'
PAGES = []

def page(path, title, desc, **kw):
    def deco(fn):
        PAGES.append(dict(path=path, title=title, desc=desc, fn=fn, **kw)); return fn
    return deco

def e(s): return html.escape(str(s), quote=True)

def href(target):
    """Link from the current page to another page of this site, by its path from the site root."""
    if target.startswith(('http', 'mailto:', 'tel:', '#')): return target
    path, _, frag = target.partition('#')
    q = ''
    if '?' in path: path, q = path.split('?', 1); q = '?' + q
    full = path + ('index.html' if (path == '' or path.endswith('/')) else '')
    r = os.path.relpath(full, os.path.dirname(CUR) or '.')
    if not PREVIEW and r.endswith('index.html'): r = r[:-10] or './'
    return r + q + ('#' + frag if frag else '')

def canon(path):
    return SITE + (path[:-10] if path.endswith('index.html') else path)

def fee(key, ask='Ask on WhatsApp'):
    """A fee that the script swaps for the visitor's country. US dollars show until then."""
    has = bool(FEES['US'].get(key))
    return '<span data-fee="%s" data-ask="%s"%s>%s</span>' % (key, e(ask), '' if has else ' class="ask"', ('$' + FEES['US'][key]) if has else ask)

def wa(text):
    from urllib.parse import quote
    return WA + '?text=' + quote(text)

def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

# ---------- building blocks
def sec(inner, cls='', id=''):
    return '<section class="sec %s"%s><div class="wrap">%s</div></section>' % (cls, ' id="%s"' % id if id else '', inner)
def lines(items): return '<ul class="lines">' + ''.join('<li>%s</li>' % x for x in items) + '</ul>'
def cards(items): return '<div class="grid2 cards">' + ''.join('<div><h3>%s</h3><p>%s</p></div>' % x for x in items) + '</div>'
def faq(items):
    return ''.join('<details%s><summary>%s</summary><p>%s</p></details>' % (' open' if i == 0 else '', q, a) for i, (q, a) in enumerate(items))
def faq_ld(items):
    return ld({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in items]})
def quote(text, who, what):
    return '<section class="sec wash"><div class="wrap"><figure class="quote"><blockquote>“%s”</blockquote><figcaption><strong>%s</strong>. %s</figcaption></figure></div></section>' % (text, who, what)
def row(name, url, key, desc, ask='Ask on WhatsApp'):
    only = ' data-only="XX"' if key in ('topic', 'blueprint') else ''   # offered outside India only
    return '<div class="row"%s><div><h3><a href="%s">%s</a></h3><p>%s</p></div><div class="price">%s</div></div>' % (only, href(url), name, desc, fee(key, ask))
def btn(label, url, cls=''): return '<a class="btn %s" href="%s">%s</a>' % (cls, href(url), label)
def img(name, alt, w, h, lazy=True, small=True):
    src = href('img/%s.webp' % name)
    ss = ' srcset="%s 800w, %s %dw" sizes="(max-width: 900px) 100vw, 50vw"' % (href('img/%s-800.webp' % name), src, w) if small else ''
    return '<img src="%s"%s alt="%s" width="%d" height="%d"%s decoding="async">' % (src, ss, e(alt), w, h, ' loading="lazy"' if lazy else ' fetchpriority="high"')

HOUSE = {1: 'Self', 2: 'Family', 3: 'Effort', 4: 'Home', 5: 'Children', 6: 'Service', 7: 'Partner', 8: 'Change', 9: 'Fortune', 10: 'Career', 11: 'Gains', 12: 'Abroad'}
_POLY = {1: '150,0 225,75 150,150 75,75', 2: '0,0 150,0 75,75', 3: '0,0 75,75 0,150', 4: '0,150 75,75 150,150 75,225', 5: '0,150 75,225 0,300', 6: '0,300 75,225 150,300',
         7: '150,300 75,225 150,150 225,225', 8: '150,300 225,225 300,300', 9: '300,300 225,225 300,150', 10: '300,150 225,225 150,150 225,75', 11: '300,150 225,75 300,0', 12: '300,0 225,75 150,0'}
_AT = {1: (150, 72), 2: (75, 28), 3: (28, 75), 4: (75, 150), 5: (28, 225), 6: (75, 272), 7: (150, 228), 8: (225, 272), 9: (272, 225), 10: (225, 150), 11: (272, 75), 12: (225, 28)}
def kundli(on=(), label=''):
    """North Indian chart. The first house in `on` is drawn dark, the others in sand."""
    g = ''
    for n in range(1, 13):
        cls = 'main' if on and n == on[0] else 'on' if n in on else ''
        x, y = _AT[n]
        g += '<g data-h="%d" class="%s"><polygon points="%s"/><text class="n" x="%d" y="%d">%d</text><text class="l" x="%d" y="%d">%s</text></g>' % (n, cls, _POLY[n], x, y, n, x, y + 13, HOUSE[n])
    return '<svg class="kundli" viewBox="-1 -1 302 302" role="img" aria-label="%s">%s</svg>' % (e(label or 'North Indian birth chart with twelve houses'), g)

def phead(h1, lede, crumbs=(), extra='', deep=True):
    c = ''
    if crumbs:
        c = '<p class="crumb"><a href="%s">Home</a>' % href('') + ''.join(' › <a href="%s">%s</a>' % (href(u), n) for n, u in crumbs) + '</p>'
    return '<section class="%s"><div class="wrap phead" style="padding-bottom:clamp(40px,5vw,72px)"><div class="stack">%s<h1>%s</h1><p class="lede">%s</p>%s</div></div></section>' % ('deep' if deep else '', c, h1, lede, extra)

def crumbs_ld(path, crumbs, title):
    items = [('Home', SITE)] + [(n, canon(u + ('index.html' if u.endswith('/') else ''))) for n, u in crumbs] + [(title, canon(path))]
    return ld({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(items)]})

def service_ld(name, desc, path, key):
    offers = [{'@type': 'Offer', 'price': FEES[c][key].replace(',', ''), 'priceCurrency': cur, 'url': canon(path)} for c, cur in (('IN', 'INR'), ('US', 'USD')) if FEES[c].get(key)]
    return ld({'@context': 'https://schema.org', '@type': 'Service', 'name': name, 'description': desc, 'url': canon(path), 'serviceType': 'Vedic astrology consultation',
               'provider': {'@type': 'Person', 'name': 'Arihant Saini', 'url': SITE + 'about.html'}, 'areaServed': 'Worldwide', 'offers': offers})

# Yantras: placed where Arihant's note says (top left, top centre, top right) and not visible.
YANTRA = {'home': ('ganpati', 'kuber', 'shri'), 'book': (None, 'kuber-72', None)}
def yantras(kind):
    slots = YANTRA.get(kind)
    if not slots: return ''
    out = ''
    for cls, name in zip(('y-nw', 'y-n', 'y-ne'), slots):
        if name: out += '<img class="%s" src="%s" alt="" width="110" height="110" loading="lazy">' % (cls, href('img/yantra-%s.svg' % name))
    return '<div class="yantras" aria-hidden="true">%s</div>' % out

NAV = [('Readings', 'astrology/'), ('Learn astrology', 'classes/'), ('Tools', 'tools/'), ('Samples', 'samples/'), ('Reviews', 'reviews/'), ('Articles', 'articles.html'), ('About', 'about.html')]
FOOT = [
 ('Readings', [('One question', 'one-question/'), ('Full reading', 'vedic-kundli-reading.html'), ('Marriage matching', 'kundli-matching-consultation.html'), ('Manifest with your chart', 'manifest/'), ('Birth time rectification', 'birth-time-rectification/'), ('Year ahead 2027', 'dasha-transit-reading.html')]),
 ('Questions', [('When will I marry?', 'marriage-astrology-consultation.html'), ('Should I change jobs?', 'career-astrology-consultation.html'), ('When does money get easier?', 'money/'), ('Will I move abroad?', 'moving-abroad/'), ('When will we have a child?', 'children/'), ('Is it time to buy a home?', 'property/')]),
 ('Shambhavaa', [('About Arihant Saini', 'about.html'), ('Reviews', 'reviews/'), ('Sample files', 'samples/'), ('Written reports', 'reports/'), ('Free tools', 'tools/'), ('Articles and guides', 'articles.html'), ('Learn astrology', 'classes/'), ('Astro-vastu', 'combined/'), ('Numerology', 'numerology/'), ('Gemstones', 'gems/'), ('Rudraksha', 'rudraksha/'), ('Questions and answers', 'faq.html'), ('Contact', 'contact.html')]),
 ('Policies', [('Privacy', 'privacy-policy.html'), ('Terms', 'terms-and-conditions.html'), ('Refunds and cancellation', 'refund-cancellation-policy.html'), ('Disclaimer', 'disclaimer.html'), ('Editorial policy', 'editorial-policy.html')]),
]
MENU_TOOLS = []   # (name, address, note) for every free tool; build.py fills this in
def menu():
    """The main menu: five heads, each with its own links under it."""
    return [('Readings', 'astrology/', [('One question', 'one-question/'), ('Full reading', 'vedic-kundli-reading.html'), ('Marriage matching', 'kundli-matching-consultation.html'), ('Manifest with your chart', 'manifest/'),
                                        ('One-topic session', 'one-topic-session/', 'XX'), ('Life Blueprint', 'life-blueprint/', 'XX'), ('Readings from outside India', 'consultation-from-abroad/', 'XX'),
                                        ('Astro-vastu reading', 'combined/'), ('Numerology reading', 'numerology/'), ('Written reports', 'reports/'), ('Birth time rectification', 'birth-time-rectification/'), ('All readings and fees', 'astrology/')]),
            ('Your question', '#picker', dict(FOOT)['Questions']),
            ('Free tools', 'tools/', [(n, u) for n, u, _ in MENU_TOOLS] + [('All free tools', 'tools/')]),
            ('Learn', 'classes/', [('Learn astrology course', 'classes/'), ('2027 by Moon sign', 'horoscope-2027/'), ('Articles and guides', 'articles.html'), ('Sample reports', 'samples/'), ('The journal', 'https://shambhavaa.blog/')]),
            ('About', 'about.html', [('About me', 'about.html'), ('Reviews', 'reviews/'), ('Gemstones', 'gems/'), ('Rudraksha', 'rudraksha/'), ('Questions and answers', 'faq.html'), ('Contact', 'contact.html')])]
CSP = "default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self'; font-src 'self'; connect-src 'none'; object-src 'none'; base-uri 'self'; form-action 'none'"

HOT = open(os.path.join(ROOT, 'src', 'preview-hot.html'), encoding='utf-8').read() if PREVIEW else ''

def render(p):
    global CUR
    CUR = p['path']
    body = p['fn']()
    title, desc = p['title'], p['desc']
    # Search results cut titles at about 60 characters and descriptions at about 160.
    title = p.get('seo') or title
    _cut = re.split(r'\s*[:—–]\s*|\s+-\s+', title)[0]
    if len(title) > 65 and 28 <= len(_cut) < len(title): title = _cut
    full_title = title if ('Shambhavaa' in title or len(title) + 13 > 62) else title + ' | Shambhavaa'
    if len(desc) > 160:
        cut = desc[:158]; stop = max(cut.rfind('. '), cut.rfind('? '))
        desc = cut[:stop + 1] if stop > 90 else cut[:cut.rfind(' ')].rstrip(',;:') + '.'
    if 'ld' not in p and not p.get('noindex'): p = dict(p, ld=lambda: [crumbs_ld(p['path'], [], p['title'])])   # every page says where it sits in the site
    head = ['<meta charset="utf-8">', '<meta name="viewport" content="width=device-width, initial-scale=1">',
            '<title>%s</title>' % e(full_title), '<meta name="description" content="%s">' % e(desc)]
    if PREVIEW: head.insert(3, '<meta name="claude:search" content="A preview of the rebuilt Shambhavaa website: Vedic astrology readings with fees by country, a booking form that opens WhatsApp, reviews, sample files and topic pages. Wine and sandalwood colours with photographs and a kundli chart.">')
    if p.get('noindex'): head.append('<meta name="robots" content="noindex">')
    else: head.append('<link rel="canonical" href="%s">' % canon(p['path']))
    head += ['<link rel="alternate" hreflang="%s" href="%s">' % (lg, canon(u)) for lg, u in sorted(p.get('alt', {}).items())]   # alt = {'en': path, 'hi': path}: the same page in each language, on both pages of the pair
    csp = p.get('csp', CSP)
    if not PREVIEW and csp: head.append('<meta http-equiv="Content-Security-Policy" content="%s">' % csp)
    head += ['<meta name="referrer" content="strict-origin-when-cross-origin">', '<meta name="google-adsense-account" content="%s">' % ADSENSE,
             '<meta property="og:type" content="%s">' % p.get('ogtype', 'website'), '<meta property="og:site_name" content="Shambhavaa">', '<meta property="og:title" content="%s">' % e(title),
             '<meta property="og:description" content="%s">' % e(desc), '<meta property="og:url" content="%s">' % canon(p['path']), '<meta property="og:image" content="%simg/share.jpg">' % SITE, '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">', '<meta property="og:image:alt" content="Shambhavaa: Vedic astrology readings with Arihant Saini">', '<meta name="twitter:image" content="%simg/share.jpg">' % SITE,
             '<meta name="twitter:card" content="summary_large_image">', '<meta name="theme-color" content="#532B2D">',
             '<link rel="icon" href="%s" sizes="any">' % href('favicon.ico'), '<link rel="apple-touch-icon" href="%s">' % href('img/icon-180.png'),
             '<link rel="preload" href="%s" as="font" type="font/woff2" crossorigin>' % href('fonts/rozha-one-latin-400-normal.woff2'),
             '<link rel="stylesheet" href="%s">' % href('css/site.css')] + list(p.get('ld', lambda: [])())
    here = p['path'].replace('index.html', '')
    def link(n, u, cls='', only=''):   # only='XX': shown to visitors outside India
        ext = u.startswith('http'); u2 = (href('') + u) if u.startswith('#') else href(u)
        return '<a%s href="%s"%s%s%s>%s</a>' % (cls, u2, ' rel="noopener"' if ext else '', ' aria-current="page"' if u == here else '', ' data-only="%s"' % only if only else '', n)
    nav = '<button class="nav-x" type="button">Close</button>' + ''.join('<div class="grp">%s<div class="sub">%s</div></div>' % (link(n, u, ' class="top"'), ''.join(link(*x[:2], only=(x[2] if len(x) > 2 else '')) for x in subs)) for n, u, subs in menu())
    foot = ''.join('<div><h3>%s</h3><ul>%s</ul></div>' % (h, ''.join('<li><a href="%s">%s</a></li>' % (href(u), n) for n, u in items)) for h, items in FOOT)
    cta = '' if p.get('nocta') else ('<section class="sec band cta" id="ask"><div class="wrap"><div class="askbox"><h2>What do you want to know?</h2>'
          '<p class="lede">Type your question. It opens in WhatsApp, ready to send. I will tell you which reading answers it and what it costs. You pay only if you book.</p>'
          '<div class="field"><label for="ask-q">Your question</label><textarea id="ask-q" rows="3" maxlength="400" placeholder="For example: When will I get married?"></textarea></div>'
          '<div class="acts"><button class="btn dark" type="button" id="ask-btn">Ask on WhatsApp</button><a href="%s">Or book a reading</a></div>'
          '<p class="small" id="ask-done" hidden style="margin-top:14px">If WhatsApp did not open, <a id="ask-go" href="%s" rel="noopener">open it here</a>.</p></div>'
          '<img src="%s" alt="" width="150" height="136" loading="lazy"></div></section>') % (href('book/'), WA, href('img/mark-dark.png'))
    html = ('<!doctype html>\n<html lang="en">\n<head>\n' + '\n'.join(head) + '\n</head>\n<body>\n<a class="skip" href="#main">Skip to content</a>\n'
      '<header class="hdr"><div class="wrap"><a class="brand" href="%s"><img src="%s" alt="" width="40" height="36">Shambhavaa</a>'
      '<nav class="nav" id="nav" aria-label="Main">%s</nav><button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>%s</div></header>\n'
      % (href(''), href('img/mark-light.png'), nav, btn('Book<span class="x"> a reading</span>', 'book/'))
      + yantras(p.get('yantra')) + '\n<main id="main"%s>\n' % (' lang="%s"' % p['lang'] if p.get('lang') else '') + body + '\n</main>\n' + cta +
      '\n<footer class="ftr"><div class="wrap">%s<p class="legal dots"><a href="%s">WhatsApp +91 90579 18251</a><a href="https://www.threads.com/@myself_arihant" rel="noopener">Threads @myself_arihant</a><a href="https://www.threads.com/@shambhavaa._" rel="noopener">Threads @shambhavaa._</a><a href="https://www.instagram.com/shambhavaa._/" rel="noopener">Instagram</a><a href="https://www.youtube.com/@shambhavaa" rel="noopener">YouTube</a><a href="https://whatsapp.com/channel/0029VbC4J9rJENy0bajwXS1I" rel="noopener">WhatsApp channel</a><a href="https://astroseeker.substack.com" rel="noopener">Substack</a><a href="https://shambhavaa.blog" rel="noopener">Blog</a></p><p class="legal" style="border:0;padding-top:0;margin-top:12px">'
      '© 2026 Shambhavaa by Arihant Saini. For adults. Guidance only, not medical, legal or financial advice. नमः शम्भवाय च</p></div></footer>\n'
      '<script src="%s" defer></script>\n%s</body>\n</html>\n' % (foot, WA, href('js/site.js'), HOT if (PREVIEW and '<form' in body) else ''))
    if p.get('lang', 'en') != 'en':   # a page written in another language: the page says so, and the English header, ask box and footer are marked as English
        html = (html.replace('<html lang="en">', '<html lang="%s">' % p['lang'], 1).replace('<a class="skip" ', '<a class="skip" lang="en" ', 1).replace('<header class="hdr">', '<header class="hdr" lang="en">', 1)
                .replace('<section class="sec band cta" id="ask">', '<section class="sec band cta" id="ask" lang="en">', 1).replace('<footer class="ftr">', '<footer class="ftr" lang="en">', 1))
    return html

def stamp_assets():
    """Adds ?v=<hash of the file> to every local script and stylesheet address, in every page.
    Browsers keep these files for a while, so without this a returning visitor can get a new page with an old script."""
    import hashlib
    seen = {}
    def ver(page, m):
        url = m.group(2)
        if url.startswith(('http:', 'https:', '//', 'data:')) or '?' in url: return m.group(0)
        f = os.path.normpath(os.path.join(os.path.dirname(page), url)) if not url.startswith('/') else os.path.join(OUT, url.lstrip('/'))
        if not os.path.isfile(f): return m.group(0)
        if f not in seen: seen[f] = hashlib.md5(open(f, 'rb').read()).hexdigest()[:8]
        return '%s"%s?v=%s"' % (m.group(1), url, seen[f])
    n = 0
    for root, _, files in os.walk(OUT):
        if os.sep + 'worklanceo' in root: continue
        for name in files:
            if not name.endswith('.html'): continue
            page = os.path.join(root, name); s = open(page, encoding='utf-8').read()
            t = re.sub(r'(<script[^>]*\ssrc=|<link[^>]*rel="stylesheet"[^>]*\shref=|<link[^>]*\shref=(?="[^"]*\.css"))"([^"]+\.(?:js|css))"', lambda m: ver(page, m), s)
            if t != s: open(page, 'w', encoding='utf-8').write(t); n += 1
    return n

def write_all(extra_files):
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    for sub in ('css', 'js', 'fonts', 'img'): os.makedirs(os.path.join(OUT, sub))
    A = os.path.join(ROOT, 'assets')
    for f in os.listdir(os.path.join(A, 'fonts')): shutil.copy(os.path.join(A, 'fonts', f), os.path.join(OUT, 'fonts', f))
    for f in os.listdir(os.path.join(A, 'img')): shutil.copy(os.path.join(A, 'img', f), os.path.join(OUT, 'img', f))
    shutil.copy(os.path.join(A, 'favicon.ico'), os.path.join(OUT, 'favicon.ico'))
    if os.path.isdir(os.path.join(A, 'pdf')):
        os.makedirs(os.path.join(OUT, 'samples'), exist_ok=True)
        for f in os.listdir(os.path.join(A, 'pdf')): shutil.copy(os.path.join(A, 'pdf', f), os.path.join(OUT, 'samples', f))
    shutil.copy(os.path.join(ROOT, 'src', 'site.css'), os.path.join(OUT, 'css', 'site.css'))
    js = open(os.path.join(ROOT, 'src', 'site.js'), encoding='utf-8').read().replace('/*FEES*/{}', json.dumps(FEES, ensure_ascii=False)).replace('/*PAY*/{}', json.dumps(dict(upi=UPI_ID, name=UPI_NAME, course=COURSE_INR, reviews=REVIEWS_API)))
    if UPI_ID:
        import segno
        from urllib.parse import quote as q
        for k, label in (('one', 'One question'), ('full', 'Full reading'), ('match', 'Marriage matching'), ('manifest', 'Manifest')):
            uri = 'upi://pay?pa=%s&pn=%s&am=%s&cu=INR&tn=%s' % (UPI_ID, q(UPI_NAME), FEES['IN'][k].replace(',', ''), q('Shambhavaa ' + label))
            segno.make(uri, error='m').save(os.path.join(OUT, 'img', 'upi-%s.svg' % k), scale=6, border=2, dark='#2B2120', light='#ffffff')
    open(os.path.join(OUT, 'js', 'site.js'), 'w', encoding='utf-8').write(js)
    for p in PAGES:
        dst = os.path.join(OUT, p['path']); os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, 'w', encoding='utf-8').write(render(p))
    for name, text in extra_files.items():
        dst = os.path.join(OUT, name); os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, 'w', encoding='utf-8').write(text)
