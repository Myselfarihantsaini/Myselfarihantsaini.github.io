# Articles and guides that were already on shambhavaa.com, re-set in the new design at the same addresses.
# Input: legacy/ (the pages as they were published). Text is kept; layout, links and images are rebuilt.
import os, re, glob, json, datetime
from html.parser import HTMLParser
from core import *
import core

LEG = os.path.join(ROOT, 'legacy')
GONE = {'consultation-process.html': 'book/', 'remedies-consultation.html': 'vedic-kundli-reading.html', 'nakshatra-reading.html': 'vedic-kundli-reading.html',
        'rahu-ketu-kaal-sarpa-consultation.html': 'vedic-kundli-reading.html', 'vastu-consultation.html': 'combined/', 'vastu/': 'combined/', 'vastu/index.html': 'combined/',
        'tarot-reading-consultation.html': 'astrology/', 'index.html': '', 'fusion-os.html': '', 'astrology/index.html': 'astrology/', 'combined/index.html': 'combined/', 'gems/index.html': 'gems/'}
ADS = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=%s" crossorigin="anonymous"></script>' % ADSENSE
KEEP = {'h2', 'h3', 'h4', 'p', 'ul', 'ol', 'li', 'strong', 'em', 'b', 'i', 'a', 'blockquote', 'table', 'thead', 'tbody', 'tr', 'th', 'td', 'section', 'br', 'sup', 'sub'}
DROP = {'img', 'figure', 'figcaption', 'script', 'style', 'svg', 'ins', 'iframe', 'picture', 'source', 'button', 'form', 'input'}

def fix_link(u, base):
    """An old link, written from the page at `base`, as a path from the site root (or an outside address)."""
    if u.startswith('https://shambhavaa.com/'): u = '/' + u[len('https://shambhavaa.com/'):]
    if u.startswith(('http', 'mailto:', 'tel:', '#')): return u
    path, _, frag = u.partition('#')
    path = path.split('?')[0]
    full = path.lstrip('/') if path.startswith('/') else os.path.normpath(os.path.join(os.path.dirname(base), path)).replace('\\', '/')
    if full in ('.', ''): full = 'index.html'
    if u.endswith('/') and not full.endswith('/'): full += '/'
    if full in GONE:
        full = GONE[full]
        if frag in ('about',): full = 'about.html'
        if frag in ('services', 'consultations'): full = 'astrology/'
        if frag in ('contact',): full = 'contact.html'
        frag = ''
    return full + ('#' + frag if frag else '')

class Clean(HTMLParser):
    def __init__(self, base):
        super().__init__(convert_charrefs=True); self.base = base; self.out = []; self.skip = 0; self.h2 = []; self.cur = None; self.faq = []; self.infaq = False; self.q = None; self.buf = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self.skip or tag in DROP:
            if tag not in ('img', 'br', 'input', 'source'): self.skip += 1
            return
        cls = a.get('class') or ''
        if tag == 'p' and 'post-meta' in cls: self.skip += 1; return
        if tag == 'div' and ('post-footer' in cls or 'post-inline-image' in cls or 'post-hero' in cls): self.skip += 1; return
        if tag not in KEEP: return
        if tag == 'a':
            u = fix_link(a.get('href', '#'), self.base); ext = u.startswith('http')
            self.out.append('<a href="%s"%s>' % (e(u if ext or u.startswith(('#', 'mailto', 'tel')) else href(u)), ' rel="noopener"' if ext else '')); return
        if tag == 'section':
            self.out.append('<section class="%s">' % ('box note' if 'author-note' in cls else 'box')); return
        if tag in ('h2', 'h3'): self.cur = (tag, len(self.out)); self.buf = []
        if tag == 'p' and self.q is not None: self.buf = []
        self.out.append('<%s>' % tag)
    def handle_endtag(self, tag):
        if self.skip:
            if tag not in ('img', 'br', 'input', 'source'): self.skip -= 1
            return
        if tag not in KEEP: return
        if tag in ('h2', 'h3') and self.cur and self.cur[0] == tag:
            text = ''.join(self.buf).strip(); self.buf = None
            if tag == 'h2':
                self.infaq = bool(re.search(r'common questions|frequently asked|faq', text, re.I)); self.q = None
                if not re.search(r'author methodology', text, re.I):
                    hid = re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')[:60]; self.out[self.cur[1]] = '<h2 id="%s">' % hid; self.h2.append((hid, text))
            elif self.infaq: self.q = text
            self.cur = None
        if tag == 'p' and self.q is not None and self.buf is not None:
            self.faq.append((self.q, ''.join(self.buf).strip())); self.q = None; self.buf = None
        if tag == 'section': self.infaq = False
        self.out.append('</%s>' % tag)
    def handle_data(self, d):
        if self.skip: return
        if self.buf is not None: self.buf.append(d)
        self.out.append(e(d).replace('&#x27;', '’').replace('&quot;', '"'))

def clean(html_, base):
    c = Clean(base); c.feed(html_); c.close()
    out = ''.join(c.out)
    out = re.sub(r'<(p|li|h2|h3|section[^>]*)>\s*</(p|li|h2|h3|section)>', '', out)
    out = out.replace('<table>', '<div class="tw"><table>').replace('</table>', '</table></div>')
    return out, c.h2, c.faq

def when(s):
    for f in ('%B %d, %Y', '%Y-%m-%d'):
        try: return datetime.datetime.strptime(s.strip(), f).date()
        except ValueError: pass
def nice(d): return '%d %s %d' % (d.day, d.strftime('%B'), d.year)

FOCUS = {'kundli-matching-before-marriage-36-gunas-manglik-dosha': (7, 2, 8), 'leo-in-all-12-houses-vedic-astrology': (5,), 'aries-in-all-12-houses-vedic-astrology': (1,), 'sun-and-venus-in-1st-house': (1,),
         'sun-in-1st-house-vedic-astrology': (1,), 'venus-and-health-framework': (6,), 'venus-in-10th-house-reputation-career-public-life': (10,), 'venus-in-1st-house': (1,),
         'venus-in-8th-house-love-intimacy-health-transit': (8,), 'venus-in-houses-relationship-style': (7,), 'how-to-judge-mahadasha-results-from-d1-d9-and-transit': (1, 9, 10)}
GROUPS = [('Planets in the houses', ['venus-in-all-12-houses', 'venus-in-1st-house', 'venus-in-8th-house-love-intimacy-health-transit', 'venus-in-10th-house-reputation-career-public-life', 'venus-in-houses-relationship-style', 'venus-and-health-framework',
                                     'sun-in-12-houses-vedic-astrology', 'sun-in-1st-house-vedic-astrology', 'sun-and-venus-in-1st-house']),
          ('Signs through the houses', ['aries-in-all-12-houses-vedic-astrology', 'leo-in-all-12-houses-vedic-astrology']),
          ('Periods and timing', ['ketu-mahadasha-to-venus-mahadasha', 'how-to-judge-mahadasha-results-from-d1-d9-and-transit']),
          ('Saturn, Rahu and the mind', ['why-saturn-creates-emotional-isolation', 'why-rahu-makes-you-obsessive']),
          ('Marriage', ['kundli-matching-before-marriage-36-gunas-manglik-dosha'])]
def fits_for(slug):
    if re.search(r'marriage|matching|relationship|8th|venus-in-1st|venus-in-all|nadi-dosha', slug): return [('When will I marry?', 'marriage-astrology-consultation.html', 'one', 'The marriage question read in your own chart, with the months it supports.'), ('Marriage matching', 'kundli-matching-consultation.html', 'match', 'Two birth charts read side by side, live.')]
    if re.search(r'career|10th|sun-', slug): return [('Should I change jobs?', 'career-astrology-consultation.html', 'one', 'The career question read in your own chart, with its timing.'), ('Full reading', 'vedic-kundli-reading.html', 'full', 'A 30 to 45 minute call: your whole chart and the period you are in.')]
    return [('Full reading', 'vedic-kundli-reading.html', 'full', 'A 30 to 45 minute call: your whole chart, the period you are in, and dates for your questions.'), ('Year ahead 2027', 'dasha-transit-reading.html', 'year', 'Your periods and the transits of 2027, month by month.')]

POSTS, GUIDES = {}, {}
def load():
    for f in sorted(glob.glob(os.path.join(LEG, 'posts', '*.html'))):
        s = open(f, encoding='utf-8').read(); slug = os.path.basename(f)[:-5]
        body = s[s.index('<div class="post-body">'):s.index('</article>')] if '<div class="post-body">' in s else s[s.index('<article'):s.index('</article>')]
        dates = re.findall(r'"date(Published|Modified)"\s*:\s*"(\d{4}-\d\d-\d\d)', s)
        meta = re.search(r'class="post-meta">([^<]+)<', s).group(1)
        pub = dict(dates).get('Published') or str(when(re.search(r'Published on ([A-Z][a-z]+ \d+, \d{4})', meta).group(1)))
        POSTS[slug] = dict(slug=slug, path='posts/%s.html' % slug, raw=body, pub=when(pub), mod=when(dict(dates).get('Modified', pub)),
            title=html.unescape(re.sub(r'\s*[—|-]\s*Shambhavaa.*$', '', re.search(r'<title>(.*?)</title>', s, re.S).group(1).strip())),
            h1=html.unescape(re.sub(r'<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1)).strip()),
            desc=html.unescape(re.search(r'name="description" content="(.*?)"', s).group(1)), badge=html.unescape(re.search(r'category-badge[^>]*>([^<]+)<', s).group(1)).strip(),
            words=len(re.sub(r'<[^>]+>', ' ', body).split()))
    for f in sorted(glob.glob(os.path.join(LEG, 'resources', '*.html'))):
        s = open(f, encoding='utf-8').read(); slug = os.path.basename(f)[:-5]
        body = s[s.index('<div class="post-body">'):s.index('<footer')] if '<div class="post-body">' in s else s[s.index('<section class="section">'):s.index('<footer')]
        m = re.search(r'Updated ([A-Z][a-z]+ \d+, \d{4})', s)
        GUIDES[slug] = dict(slug=slug, path='resources/%s.html' % slug, raw=body, mod=when(m.group(1)) if m else datetime.date(2026, 9, 9),
            title=html.unescape(re.sub(r'\s*[—|-]\s*Shambhavaa.*$', '', re.search(r'<title>(.*?)</title>', s, re.S).group(1).strip())),
            h1=html.unescape(re.sub(r'<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1)).strip()),
            desc=html.unescape(re.search(r'name="description" content="(.*?)"', s).group(1)), words=len(re.sub(r'<[^>]+>', ' ', body).split()))
load()
# Health wording is kept off the site (no medical claims, ever). Older articles had "wellness themes" lines and whole health sections;
# those are cut here when the article is read in, so the source files stay as they were written.
_WELL_P = re.compile(r'<p[^>]*>(?:(?!</p>).)*?Wellness themes(?:(?!</p>).)*?</p>\s*', re.S | re.I)
_WELL_H = re.compile(r'(?:<hr[^>]*>\s*)?<h([23])[^>]*>(?:(?!</h\1>).)*?(?:wellness|health)(?:(?!</h\1>).)*?</h\1>.*?(?=<hr|<h[23]|<section|$)', re.S | re.I)
_SICK = [(re.compile(p, re.I), r) for p, r in [
    (r'If Mars is afflicted, accidents, surgeries, injuries, [^.]*\.', 'If Mars is afflicted, the same drive is traditionally read as haste and conflict.'),
    (r'\s*(?:This is|It is) (?:educational(?: only)?,? )?not medical advice[^.<]*\.', ''), (r'\s*This is educational only[^.<]*\.', '')]]
def scrub(body):
    body = _WELL_P.sub('', body); body = _WELL_H.sub('', body)
    for rx, rep in _SICK: body = rx.sub(rep, body)
    return body
for _g in GUIDES.values(): _g['raw'] = _g['raw'].replace('contact the team</a> with', 'message me on WhatsApp</a> with')
for _p in POSTS.values(): _p['raw'] = scrub(_p['raw']); _p['words'] = len(re.sub(r'<[^>]+>', ' ', _p['raw']).split())
POSTS.pop('venus-and-health-framework', None)
for _g, _sl in GROUPS:
    if 'venus-and-health-framework' in _sl: _sl.remove('venus-and-health-framework')   # a whole article on health readings: taken off the site; its address forwards to the Venus houses article (build.MOVED)
import posts_new
for _n in posts_new.NEW:   # articles written for the new site
    _d = when(_n['date'])
    POSTS[_n['slug']] = dict(slug=_n['slug'], path='posts/%s.html' % _n['slug'], raw=_n['body'], pub=_d, mod=_d, title=_n['title'], seo=_n.get('seo'), h1=_n['title'], desc=_n['desc'], badge=_n['badge'], words=len(re.sub(r'<[^>]+>', ' ', _n['body']).split()))
    if _n.get('focus'): FOCUS[_n['slug']] = _n['focus']
GROUPS[:0] = [('The basics', ['moon-sign-vs-sun-sign-vedic-astrology', '27-nakshatras-list-lords-padas'])]
for _g, _add in (('Periods and timing', ['vimshottari-dasha-how-periods-are-calculated']), ('Saturn, Rahu and the mind', ['sade-sati-phases-dates-meaning', 'saturn-in-aries-2027-dates-by-moon-sign']), ('Marriage', ['nadi-dosha-bhakoot-dosha-cancellation'])):
    [g for g in GROUPS if g[0] == _g][0][1][:0] = _add
GROUPS.append(('Remedies', ['gemstones-by-rising-sign-lagna']))

import boost
for _s, _b in boost.BOOST.items():
    POSTS[_s]['seo'] = _b['seo']
    if _b.get('h1'): POSTS[_s]['h1'] = _b['h1']
    if _b.get('desc'): POSTS[_s]['desc'] = _b['desc']
    if _b.get('html'): POSTS[_s]['mod'] = datetime.date(2026, 12, 22)
for _g, _sl in GROUPS:   # the two articles added from Search Console questions sit beside the ones they grew out of
    if 'ketu-mahadasha-to-venus-mahadasha' in _sl: _sl.append('ketu-venus-dasha-and-venus-ketu-dasha'); _sl.append('venus-mahadasha-to-sun-mahadasha')
    if 'leo-in-all-12-houses-vedic-astrology' in _sl: _sl.append('leo-in-12th-house-vedic-astrology')
def boosted(p, body, h2, fq):
    b = boost.BOOST.get(p['slug'])
    if not b or not b.get('html'): return body, h2, fq
    qa = b['faqs']()
    block = '<h2 id="%s">%s</h2>%s%s' % (b['id'], b['head'], b['html'](), ''.join('<h3>%s</h3><p>%s</p>' % (e(q), a_) for q, a_ in qa))
    cut = [m.start() for m in re.finditer(r'<h2', body)]
    i = cut[2] if len(cut) > 2 else len(body)
    plain = lambda t: html.unescape(re.sub(r'<[^>]+>', '', t))
    return body[:i] + block + body[i:], h2[:2] + [(b['id'], b['head'])] + h2[2:], [(q, plain(a_)) for q, a_ in qa] + fq

def aside(h2, extra=''):
    toc = ''.join('<li><a href="#%s">%s</a></li>' % (i, e(t)) for i, t in h2)
    return ('<aside class="rail">%s<details class="toc" open><summary>On this page</summary><ol>%s</ol></details>'
            '<div class="railbox"><p><strong>Want this read in your own chart?</strong></p><p class="small" style="color:inherit">An article describes a placement in general. A reading checks it against your whole chart and the period you are in.</p><p>%s</p><p style="margin-top:14px"><a data-wa href="%s" rel="noopener">Ask on WhatsApp first</a></p></div></aside>'
            % (extra, toc, btn('Book a reading', 'book/'), WA))

def article_ld(p, kind='BlogPosting'):
    d = {'@context': 'https://schema.org', '@type': kind, 'headline': p['h1'], 'description': p['desc'], 'url': canon(p['path']), 'mainEntityOfPage': canon(p['path']),
         'dateModified': str(p['mod']), 'inLanguage': 'en', 'image': SITE + 'img/share.jpg',
         'author': {'@type': 'Person', 'name': 'Arihant Saini', 'url': SITE + 'about.html'}, 'publisher': {'@type': 'Organization', 'name': 'Shambhavaa', 'url': SITE, 'logo': {'@type': 'ImageObject', 'url': SITE + 'img/icon-180.png'}}}
    if p.get('pub'): d['datePublished'] = str(p['pub'])
    return ld(d)

def post_page(p):
    def fn():
        body, h2, fq = boosted(p, *clean(p['raw'], p['path'])); p['faq'] = fq
        meta = 'By <a href="%s">Arihant Saini</a>, %s%s. %d minute read.' % (href('about.html'), nice(p['pub']), (', updated ' + nice(p['mod'])) if p['mod'] != p['pub'] else '', max(1, round(p['words'] / 220)))
        from urllib.parse import quote
        meta += ' <a href="https://wa.me/?text=%s" rel="noopener">Share on WhatsApp</a>' % quote(p['h1'] + ' ' + canon(p['path']))
        fig = '<figure class="railfig">%s<figcaption class="small">%s</figcaption></figure>' % (kundli(FOCUS[p['slug']], 'Birth chart with the house this article is about marked'),
              'The house this article is about, marked on a North Indian chart.') if p['slug'] in FOCUS else ''
        same = [q for q in POSTS.values() if q is not p and q['slug'].split('-')[0] == p['slug'].split('-')[0]]
        rest = [q for q in sorted(POSTS.values(), key=lambda q: q['pub'], reverse=True) if q is not p and q not in same]
        more = ''.join('<div class="row"><div><h3><a href="%s">%s</a></h3><p>%s</p></div></div>' % (href(q['path']), e(q['h1']), e(q['desc'])) for q in (same + rest)[:5])
        lede = '' if p['desc'][:50] in html.unescape(re.sub(r'<[^>]+>', '', body[:1500])) else e(p['desc'])
        return (phead(e(p['h1']), lede, crumbs=[('Articles', 'articles.html')], extra='<p class="small" style="color:var(--hot)">%s</p>' % meta).replace('<p class="lede"></p>', '').replace('<h1>', '<p class="tag" style="color:var(--btn);margin-bottom:10px">%s</p><h1 class="ah">' % e(p['badge']))
          + '<div class="wrap reading"><article class="prose long">%s</article>%s</div>' % (body, aside(h2, fig))
          + sec('<h2 style="color:var(--ink)">Read this in your own chart</h2><div class="rows" style="margin-top:28px">%s</div>' % ''.join(row(*r) for r in fits_for(p['slug'])), 'band')
          + sec('<h2>Keep reading</h2><div class="rows" style="margin-top:28px">%s</div><p style="margin-top:24px"><a href="%s">All articles</a></p>' % (more, href('articles.html'))))
    def lds():
        _, _, fq = boosted(p, *clean(p['raw'], p['path']))
        return [ADS if not PREVIEW else '', article_ld(p), crumbs_ld(p['path'], [('Articles', 'articles.html')], p['h1'])] + ([faq_ld(fq)] if fq else [])
    PAGES.append(dict(path=p['path'], title=p['title'], seo=p.get('seo'), desc=p['desc'], fn=fn, ld=lds, csp=None, ogtype='article'))

def guide_page(p):
    def fn():
        body, h2, fq = clean(p['raw'], p['path'])
        meta = 'By <a href="%s">Arihant Saini</a>, updated %s. %d minute read. <a href="%s">Editorial policy</a>' % (href('about.html'), nice(p['mod']), max(1, round(p['words'] / 220)), href('editorial-policy.html'))
        others = [q for q in GUIDES.values() if q is not p][:4]
        more = ''.join('<div class="row"><div><h3><a href="%s">%s</a></h3><p>%s</p></div></div>' % (href(q['path']), e(q['h1']), e(q['desc'])) for q in others)
        return (phead(e(p['h1']), e(p['desc']), crumbs=[('Articles', 'articles.html')], extra='<p class="small" style="color:var(--hot)">%s</p>' % meta).replace('<h1>', '<p class="tag" style="color:var(--btn);margin-bottom:10px">Guide</p><h1 class="ah">')
          + '<div class="wrap reading"><article class="prose long">%s</article>%s</div>' % (body, aside(h2))
          + sec('<h2>More guides</h2><div class="rows" style="margin-top:28px">%s</div><p style="margin-top:24px"><a href="%s">All articles and guides</a></p>' % (more, href('articles.html')), 'band'))
    PAGES.append(dict(path=p['path'], title=p['title'], desc=p['desc'], fn=fn, csp=None, ogtype='article',
                      ld=lambda: [ADS if not PREVIEW else '', article_ld(p, 'Article'), crumbs_ld(p['path'], [('Articles', 'articles.html')], p['h1'])]))

for p in POSTS.values(): post_page(p)
for p in GUIDES.values(): guide_page(p)

START = [('how-vedic-kundli-reading-works', 'First reading? What a kundli can and cannot tell you.'), ('how-to-prepare-for-astrology-consultation', 'Booking a reading? What to have ready.'),
         ('how-marriage-timing-is-checked', 'Asking about marriage? What a timing window means.'), ('how-career-is-judged-from-kundli', 'Thinking about work? How career is read from a chart.'),
         ('how-d10-chart-helps-career-prediction', 'What the career chart (D10) adds.'), ('why-navamsa-is-important-for-marriage', 'Why the marriage chart (D9) matters.'),
         ('why-dasha-and-transit-must-be-read-together', 'Why periods and transits are read together.'), ('why-astrology-remedies-need-full-chart-analysis', 'Considering a remedy? What to ask before you pay.'),
         ('vedic-astrology-research-library', 'The books and sources behind these pages.')]
@page('articles.html', 'Vedic astrology articles and guides', 'Articles and guides from Shambhavaa on planets in the houses, signs, dasha periods, marriage and career, written by Arihant Saini.', csp=None,
      ld=lambda: [ADS if not PREVIEW else '', ld({'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Vedic astrology articles and guides', 'url': SITE + 'articles.html',
          'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': canon(p['path']), 'name': p['h1']} for i, p in enumerate(sorted(POSTS.values(), key=lambda q: q['pub'], reverse=True))]}})])
def articles():
    def item(p): return '<div class="row"><div><h3><a href="%s">%s</a></h3><p>%s</p></div><div class="small" style="white-space:nowrap;text-align:right">%s<br>%d min</div></div>' % (href(p['path']), e(p['h1']), e(p['desc']), nice(p['pub']), max(1, round(p['words'] / 220)))
    start = '<ul class="lines">%s</ul>' % ''.join('<li><a href="%s">%s</a></li>' % (href(GUIDES[s]['path']), t) for s, t in START if s in GUIDES)
    groups = ''.join(sec('<h2%s>%s</h2><div class="rows" style="margin-top:28px">%s</div>' % (' style="color:var(--ink)"' if i % 2 else '', name, ''.join(item(POSTS[s]) for s in slugs if s in POSTS)), 'band' if i % 2 else '') for i, (name, slugs) in enumerate(GROUPS))
    jump = ''.join('<a href="#g%d">%s</a>' % (i, n) for i, (n, _) in enumerate(GROUPS))
    groups = re.sub(r'<section class="sec ([a-z]*)">', lambda m, c=iter(range(99)): '<section class="sec %s" id="g%d">' % (m.group(1), next(c)), groups)
    return (phead('Articles and guides', 'Planets, signs, periods and the questions people bring to a reading, explained in plain words.', crumbs=[], extra='<p class="small" style="color:var(--hot)">%d articles and %d guides</p><p class="dots small" style="color:var(--hot)">%s</p>' % (len(POSTS), len(GUIDES), jump))
      + sec('<div class="grid2"><div class="stack"><h2>Start with your question</h2><p>New to kundli reading? These short guides explain how a reading works, what to prepare, and what a chart cannot tell you.</p></div><div>%s</div></div>' % start, 'wash')
      + groups
      + sec('<div class="grid2"><div class="stack"><h2>More on the journal</h2><p>Planet-by-house guides and yearly forecasts by sign are on the Shambhavaa journal, a separate site kept only for reading.</p></div>'
            '<div><p><a class="btn dark" href="https://shambhavaa.blog/" rel="noopener">Open the journal</a></p><p style="margin-top:16px"><a href="%s"><strong>2027 forecast for each Moon sign</strong></a></p></div></div>' % href('horoscope-2027/'), 'wash'))

def editorial():
    s = open(os.path.join(LEG, 'editorial-policy.html'), encoding='utf-8').read()
    raw = s[s.index('<div class="post-body">'):s.index('</article>')]
    raw = raw.replace('The review form prepares an email or WhatsApp message; the visitor must send it to complete submission.', 'A review posted through the form on the reviews page appears there at once. A review that contains a link, an email address or a phone number is held until it has been checked, and a review that is abusive or is not from a client can be hidden.')
    def fn():
        body, _, _ = clean(raw, 'editorial-policy.html')
        return phead('Editorial policy', 'How articles on this site are written, checked and corrected.', crumbs=[], deep=False).replace('<h1>', '<h1 style="color:var(--key)">') + '<div class="wrap" style="padding-bottom:var(--gap)"><div class="prose">%s<p class="small">Last updated: 22 December 2026.</p></div></div>' % body
    PAGES.append(dict(path='editorial-policy.html', title='Editorial policy', desc='How Shambhavaa articles are written, checked and corrected: content standards, sources, corrections and responsible claims.', fn=fn))
editorial()
