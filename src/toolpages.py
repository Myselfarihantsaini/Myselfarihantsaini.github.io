# The free tools that were already on shambhavaa.com, set in the new design.
# Each tool's own logic (its script) is kept as it was; the page shell, colours, type and layout are rebuilt.
import os, re, shutil
from core import *
import core

LEG = os.path.join(ROOT, 'legacy', 'tools')
TOOL_CSP = ("default-src 'self'; img-src 'self' data: blob:; style-src 'self' 'unsafe-inline'; script-src 'self'; font-src 'self' data:; "
            "connect-src https://nominatim.openstreetmap.org https://geocoding-api.open-meteo.com; object-src 'none'; base-uri 'self'; form-action 'none'")
GREEN, AMBER, RED, GOLD = '#2E5E3A', '#7A5E2E', '#8A1F1F', '#7A5E2E'
T = {
 'five-minute-kundli': dict(name='5-minute kundli', title='5-minute kundli: a free Vedic birth chart and dasha snapshot', h1='5-minute kundli',
   desc='Cast a quick sidereal birth chart from your date, time and place of birth: rising sign, planets by house, your running dasha and notes on each life area. Free, and nothing is stored.',
   lede='Enter your birth details for a quick sidereal chart, your running period and notes on each area of life.', short='A quick birth chart, your running period and notes on each life area.',
   vars={'--bg': 'var(--page)', '--bg2': 'var(--page)', '--panel': 'var(--wash)', '--ink': '#2B2120', '--ink-soft': 'var(--soft)', '--ink-faint': 'var(--soft)', '--saffron': 'var(--key)', '--saffron-deep': '#3f1f21',
         '--kumkum': 'var(--key)', '--kumkum-soft': '#7a4a4c', '--gold': GOLD, '--line': 'var(--line)', '--line-soft': '#E4DACD', '--teal': '#2B2120', '--shadow': 'none', '--radius': '0'}),
 'janma-finder': dict(name='Janma finder', title='Janma finder: narrow an uncertain birth time from life events', h1='Janma finder',
   desc='A free birth time rectification tool. Enter dated life events and what you know about the birth, and it ranks the birth times, or dates, that fit them best. Nothing is stored.',
   lede='For a birth time you are not sure of, or a lost birth date. It ranks the candidates against your dated life events and panchang clues.', short='Narrows an uncertain birth time, or a lost birth date, from dated life events.',
   vars={'--ink': '#2B2120', '--ink-soft': 'var(--soft)', '--paper': 'var(--page)', '--paper-deep': 'var(--wash)', '--gold': GOLD, '--gold-bright': 'var(--btn)', '--vermilion': 'var(--key)', '--indigo': 'var(--deep)', '--sage': GREEN,
         '--line': 'var(--line)', '--line-strong': '#9C8D80', '--shadow': 'none'}),
 'namakshara': dict(name='Namakshara', title='Namakshara: check a name against the birth star', h1='Namakshara',
   desc='A free Vedic name tool. It finds the Moon’s nakshatra at birth and checks a name against it: the traditional syllables, tara bala, rashi and name numbers. Nothing is stored.',
   lede='Checks a name against the birth star: the traditional syllables, tara bala, the Moon sign and the name’s numbers.', short='Checks a name against the birth star: syllables, tara bala and name numbers.',
   vars={'--bg': 'var(--page)', '--surface': 'var(--wash)', '--surface2': 'var(--band)', '--line': 'var(--line)', '--ivory': '#2B2120', '--ivory-dim': 'var(--soft)', '--gold': 'var(--key)', '--sindoor': 'var(--key)',
         '--friend': GREEN, '--neutral': AMBER, '--enemy': RED, '--radius': '0'}),
 'vivah-jyotish': dict(name='Vivah jyotish', title='Vivah jyotish: what your kundli says about marriage', h1='Vivah jyotish',
   desc='A free marriage astrology tool. From one birth chart it reads the marriage indicators: the kind of match, how you may meet, delays, and timing by dasha and transit. Nothing is stored.',
   lede='What one birth chart says about marriage: the kind of match, how you may meet, delays, and timing by dasha and transit.', short='What one birth chart says about marriage, with timing by dasha and transit.',
   vars={'--ink': 'var(--page)', '--ink-2': 'var(--wash)', '--paper': 'var(--wash)', '--paper-2': 'var(--band)', '--paper-line': 'var(--line)', '--sindoor': 'var(--key)', '--sindoor-deep': '#3f1f21', '--turmeric': GOLD,
         '--maroon': 'var(--key)', '--text-ink': '#2B2120', '--text-mute': 'var(--soft)', '--cream': '#2B2120', '--cream-mute': 'var(--soft)', '--display': 'var(--tx)', '--body': 'var(--tx)'}),
}
LINKS = {'../../': '../../', '../../index.html': '../../', '../../consultation-process.html': '../../book/', '../../remedies-consultation.html': '../../vedic-kundli-reading.html', '../../nakshatra-reading.html': '../../vedic-kundli-reading.html',
         '../../rahu-ketu-kaal-sarpa-consultation.html': '../../vedic-kundli-reading.html', '../../vastu-consultation.html': '../../combined/', '../../tarot-reading-consultation.html': '../../astrology/', '../../astrology/': '../../astrology/'}
ORDER = ['five-minute-kundli', 'janma-finder', 'namakshara', 'vivah-jyotish']

def split_sel(sel):
    out, depth, cur = [], 0, ''
    for ch in sel:
        if ch in '([': depth += 1
        if ch in ')]': depth -= 1
        if ch == ',' and depth == 0: out.append(cur); cur = ''
        else: cur += ch
    return out + [cur]

def scope(css, pre='.tk'):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S); out = []; i = 0
    while True:
        j = css.find('{', i)
        if j < 0: break
        sel = css[i:j].strip(); depth = 1; k = j + 1
        while depth and k < len(css):
            depth += css[k] == '{'; depth -= css[k] == '}'; k += 1
        block = css[j + 1:k - 1]; i = k
        if sel.startswith(('@media', '@supports')): out.append(sel + '{' + scope(block, pre) + '}')
        elif sel.startswith(('@keyframes', '@-webkit-keyframes', '@page')): out.append(sel + '{' + block + '}')
        elif sel.startswith('@'): continue
        else:
            sels = []
            for s in split_sel(sel):
                s = s.strip()
                if not s: continue
                if re.fullmatch(r'(html|body|:root)', s): sels.append(pre)
                else: sels.append(pre + ' ' + re.sub(r'^(html|body|:root)\s+', '', s))
            out.append(','.join(sels) + '{' + block.strip() + '}')
    return '\n'.join(out)

def _lum(c):
    c = c.strip().lower()
    if c in ('white', '#fff', '#ffffff'): return 1.0
    if c in ('black', '#000', '#000000'): return 0.0
    m = re.fullmatch(r'#([0-9a-f]{3}|[0-9a-f]{6})', c)
    if m:
        h = m.group(1); h = ''.join(x * 2 for x in h) if len(h) == 3 else h; r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    else:
        m = re.match(r'rgba?\(\s*(\d+)[,\s]+(\d+)[,\s]+(\d+)(?:[,/\s]+([\d.]+))?', c)
        if not m: return None
        if m.group(4) is not None and float(m.group(4)) < 0.5: return None
        r, g, b = [int(m.group(i)) / 255 for i in (1, 2, 3)]
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)
COL = r'(#[0-9a-fA-F]{3,6}\b|rgba?\([^)]*\)|\bwhite\b|\bblack\b|var\(--[\w-]+\))'
DARKV = {'var(--key)', 'var(--deep)', '#3f1f21', '#2B2120', '#7a4a4c', GREEN, AMBER, RED, 'var(--soft)'}
def recolour(css, vars_, dark_theme):
    dv = {k for k, v in vars_.items() if v in DARKV}; lv = {k for k, v in vars_.items() if v not in DARKV and v not in ('none', '0')}
    def kind(tok):
        m = re.fullmatch(r'var\((--[\w-]+)\)', tok)
        if m: return 'dark' if m.group(1) in dv else 'light' if m.group(1) in lv else None
        l = _lum(tok)
        return None if l is None else 'dark' if l < 0.3 else 'light' if l > 0.55 else 'mid'
    def rule(m):
        sel, block = m.group(1), m.group(2)
        if sel.strip().startswith('@') or '--' in block[:4]: return m.group(0)
        decls = [d for d in block.split(';') if d.strip()]; bg = None
        for i, d in enumerate(decls):
            prop, _, val = d.partition(':'); prop = prop.strip().lower()
            if prop in ('background', 'background-color'):
                toks = re.findall(COL, val); ks = [kind(t) for t in toks]
                if ks and ks[0] == 'dark' and dark_theme and not toks[0].startswith('var('):
                    decls[i] = prop + ':var(--wash)'; bg = 'light'       # a panel shade of the old dark theme
                elif ks: bg = ks[0]
        for i, d in enumerate(decls):
            prop, _, val = d.partition(':'); prop = prop.strip().lower()
            if prop == 'color':
                k = kind(val.replace('!important', '').strip())
                if bg == 'dark' and k == 'dark': decls[i] = 'color:#F8F2E9'
                elif bg != 'dark' and k == 'light': decls[i] = 'color:var(--soft)'
        return sel + '{' + ';'.join(decls) + '}'
    return re.sub(r'([^{}]+)\{([^{}]*)\}', rule, css)

def restyle(css):
    css = re.sub(r'font-family\s*:\s*[^;}]*(JetBrains|monospace)[^;}]*', 'font-family:ui-monospace,Menlo,Consolas,monospace', css)
    css = re.sub(r'font-family\s*:\s*(?!ui-monospace|inherit)[^;}]+', 'font-family:var(--tx)', css)
    css = re.sub(r'border-radius\s*:\s*(?!50%)[^;}]+', 'border-radius:0', css)
    css = re.sub(r'box-shadow\s*:\s*(?!none|inset)[^;}]+', 'box-shadow:none', css)
    css = re.sub(r'letter-spacing\s*:\s*\.?(0?\.[2-9]\d*|[1-9])\w*em', 'letter-spacing:.08em', css)
    css = re.sub(r'font-style\s*:\s*italic', 'font-style:normal', css)
    return css

BASE = '''
.tk{background:none;color:var(--ink);font-family:var(--tx);font-size:17px;line-height:1.55;padding:var(--gap) 0;min-height:0}
.tk .wrap{max-width:1240px;margin:0 auto;padding:0 var(--pad)}
.tk h1,.tk h2,.tk h3,.tk h4{font-family:var(--tx);letter-spacing:0}
.tk input,.tk select,.tk textarea,.tk button{font-family:var(--tx);font-size:17px}
.tk input,.tk select,.tk textarea{min-height:48px;background:#fff!important;color:#2B2120!important;border:1.5px solid #9C8D80!important;border-radius:0}
.tk input[type=checkbox],.tk input[type=radio]{min-height:0;width:20px;height:20px}
.tk button{border-radius:0;min-height:44px;cursor:pointer}
.tk :focus-visible{outline:3px solid #2B2120;outline-offset:2px}
.tk a{color:var(--key)}
.tk svg text{font-family:var(--tx)}
'''

def build_tool(t):
    d = T[t]; s = open(os.path.join(LEG, t, 'index.html'), encoding='utf-8').read()
    css = re.search(r'<style[^>]*>(.*?)</style>', s, re.S).group(1)
    scripts = re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>', s, re.S); app = max(scripts, key=len)
    body = s[s.index('<body'):]; body = body[body.index('>') + 1:]
    body = re.sub(r'<script.*?</script>', '', body, flags=re.S)
    body = re.sub(r'<nav class="tool-nav".*?</nav>', '', body, count=1, flags=re.S)
    body = re.sub(r'<header\b.*?</header>', '', body, count=1, flags=re.S)
    body = re.sub(r'<footer\b.*?</footer>', '', body, flags=re.S)
    body = body.replace('</body>', '').replace('</html>', '').strip()
    fixl = lambda m: m.group(1) + LINKS.get(m.group(2).split('#')[0].split('?')[0], m.group(2)) + m.group(3)
    body = re.sub(r'(href=")(\.\./\.\./[^"]*)(")', fixl, body); app = re.sub(r'(href=\\?["\'])(\.\./\.\./[^"\'\\]*)(\\?["\'])', fixl, app)
    over = '.tk{' + ';'.join('%s:%s' % kv for kv in d['vars'].items()) + '}'
    extra = open(os.path.join(ROOT, 'src', 'tool-%s.css' % t), encoding='utf-8').read() if os.path.exists(os.path.join(ROOT, 'src', 'tool-%s.css' % t)) else ''
    d['css'] = '/* %s: the tool\'s own layout, re-coloured and re-set for the new site. */\n' % d['name'] + recolour(restyle(scope(css)), d['vars'], t in ('namakshara', 'vivah-jyotish')) + '\n' + over + BASE + extra
    for a, b in d.get('jsfix', []): app = app.replace(a, b)
    d['js'] = app; d['body'] = body; d['pdf'] = 'pdf-lib' in s
for t in ORDER: build_tool(t)

def tool_page(t):
    d = T[t]
    def fn():
        others = ''.join('<div class="row"><div><h3><a href="%s">%s</a></h3><p>%s</p></div></div>' % (href('tools/%s/' % o), T[o]['name'], T[o]['short']) for o in ORDER if o != t)
        others += '<div class="row"><div><h3><a href="%s">Astro-vastu directions</a></h3><p>Where each planet of your chart falls in your home.</p></div></div>' % href('tools/astro-vastu/')
        return (phead(d['h1'], d['lede'], crumbs=[('Free tools', 'tools/')], extra='<p class="small" style="color:var(--hot)">Free. Worked out in your own browser. Nothing you type is stored.</p>')
          + '<div class="tk tk-%s">%s</div>' % (t, d['body'])
          + ('<script src="pdf-lib.min.js" defer></script>' if d['pdf'] else '') + '<script src="app.js" defer></script>'
          + sec('<h2 style="color:var(--ink)">A tool shows where things are. It cannot weigh them.</h2><p class="lede" style="margin-top:14px">In a reading I check your question five ways in your chart and name a month only when all five agree.</p><p style="margin-top:20px">%s</p>' % btn('See the readings', 'astrology/', 'dark'), 'band')
          + sec('<h2>Other free tools</h2><div class="rows" style="margin-top:28px">%s</div>' % others))
    PAGES.append(dict(path='tools/%s/index.html' % t, title=d['title'], desc=d['desc'], fn=fn, csp=TOOL_CSP,
        ld=lambda: ['<link rel="stylesheet" href="tool.css">', ld({'@context': 'https://schema.org', '@type': 'WebApplication', 'name': d['name'], 'url': canon('tools/%s/index.html' % t), 'description': d['desc'],
            'applicationCategory': 'LifestyleApplication', 'operatingSystem': 'Any', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'INR'}}), crumbs_ld('tools/%s/index.html' % t, [('Free tools', 'tools/')], d['name'])]))
for t in ORDER: tool_page(t)

def files():
    """Extra files to write: each tool's stylesheet and script."""
    out = {}
    for t in ORDER:
        out['tools/%s/tool.css' % t] = T[t]['css']; out['tools/%s/app.js' % t] = T[t]['js']
    return out
def copy_binaries(OUT):
    shutil.copy(os.path.join(ROOT, 'node_modules', 'pdf-lib', 'dist', 'pdf-lib.min.js'), os.path.join(OUT, 'tools', 'janma-finder', 'pdf-lib.min.js'))

# ---------------------------------------------------------------- Astro-vastu directions (new)
_k = open(os.path.join(LEG, 'five-minute-kundli', 'index.html'), encoding='utf-8').read()
_js = max(re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>', _k, re.S), key=len)
ENGINE = '/* Astronomy engine shared with the 5-minute kundli: sidereal positions (Lahiri), mean node and rising sign. */\n' + _js[:_js.index('VEDIC REFERENCE DATA')].rsplit('/*', 1)[0]
AV_DESC = 'A free astro-vastu tool. Enter your birth details to see which part of your home each planet of your chart falls in, by direction, and where to start. Nothing is stored.'
@page('tools/astro-vastu/index.html', 'Astro-vastu directions: your birth chart on your floor plan', AV_DESC, csp=TOOL_CSP,
      ld=lambda: [ld({'@context': 'https://schema.org', '@type': 'WebApplication', 'name': 'Astro-vastu directions', 'url': canon('tools/astro-vastu/index.html'), 'description': AV_DESC, 'applicationCategory': 'LifestyleApplication',
                      'operatingSystem': 'Any', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'INR'}}), crumbs_ld('tools/astro-vastu/index.html', [('Free tools', 'tools/')], 'Astro-vastu directions')])
def astro_vastu_tool():
    f = lambda i, l, t='text', x='': '<div class="field"><label for="%s">%s</label><input id="%s" type="%s" autocomplete="off"%s></div>' % (i, l, i, t, x)
    others = ''.join('<div class="row"><div><h3><a href="%s">%s</a></h3><p>%s</p></div></div>' % (href('tools/%s/' % o), T[o]['name'], T[o]['short']) for o in ORDER)
    return (phead('Astro-vastu directions', 'See which part of your home each planet of your birth chart falls in, and where to start.', crumbs=[('Free tools', 'tools/')], extra='<p class="small" style="color:var(--hot)">Free. Worked out in your own browser. Nothing you type is stored.</p>')
      + sec('<form id="av-form" novalidate style="max-width:820px"><h2 style="font-size:24px;font-family:var(--tx);font-weight:700;color:var(--ink);margin-bottom:14px">Your birth details</h2><div class="fields">%s%s</div>'
            '<div class="field"><label for="av-place">Town or city of birth</label><div style="display:flex;gap:10px"><input id="av-place" type="text" autocomplete="off" style="flex:1"><button type="button" class="btn line" id="av-find">Find</button></div>'
            '<p class="small" id="av-found" style="margin-top:8px" role="status"></p><div id="av-list" class="dots" style="margin-top:8px"></div></div>'
            '<details style="margin-bottom:24px"><summary>Enter the position yourself</summary><div class="fields" style="margin-top:14px">%s%s%s</div><p class="small">North and east are positive. India is 5.5 hours ahead of UTC.</p></details>'
            '<p class="err" id="av-err" role="alert"></p><button class="btn dark" type="submit" id="av-go">Show my directions</button></form>' % (
                f('av-date', 'Date of birth', 'date'), f('av-time', 'Time of birth', 'time'), f('av-lat', 'Latitude', 'text', ' inputmode="decimal"'), f('av-lon', 'Longitude', 'text', ' inputmode="decimal"'), f('av-tz', 'Hours ahead of UTC', 'text', ' inputmode="decimal"')))
      + '<section class="sec wash" id="av-out" hidden tabindex="-1" style="scroll-margin-top:10px"><div class="wrap"></div></section>'
      + '<script src="engine.js" defer></script><script src="app.js" defer></script>'
      + sec('<div class="grid2"><div class="stack"><h2>How the directions are read</h2><p>In astro-vastu the twelve houses of your chart are laid over your home. The 1st house falls in the east, the 4th in the north-east, the 7th in the south-west and the 10th in the west, with the 9th at the centre.</p>'
            '<p>A planet in a house then points to a part of your home. That is where its matters tend to show: a blocked or cluttered corner, a leak, or a room that is never used.</p></div>'
            '<div class="stack"><h2>What this tool leaves out</h2><p>It places your planets. It does not weigh them. Whether a planet helps or strains you depends on its sign, its lordship and the period you are running, and that is read in a consultation.</p><p>%s</p></div></div>' % btn('About astro-vastu readings', 'combined/', 'dark'), 'band')
      + sec('<h2>Other free tools</h2><div class="rows" style="margin-top:28px">%s</div>' % others)).replace('<section class="sec wash" id="av-out" hidden tabindex="-1" style="scroll-margin-top:10px"><div class="wrap"></div></section>', '<section class="sec wash"  hidden id="av-wrap"></section>').replace('<section class="sec wash"  hidden id="av-wrap"></section>', '<div class="wash"><div class="wrap"><div id="av-out" hidden style="padding:var(--gap) 0;scroll-margin-top:10px"></div></div></div>')

_files0 = files
def files():
    out = _files0(); out['tools/astro-vastu/engine.js'] = ENGINE
    out['tools/astro-vastu/app.js'] = open(os.path.join(ROOT, 'src', 'vastu-tool.js'), encoding='utf-8').read()
    return out
