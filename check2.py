# Checks the built site in out/: links, every page at two widths, fees by country, forms and the tools.
import os, re, sys, json, subprocess, time, glob
from urllib.parse import unquote
from playwright.sync_api import sync_playwright
from PIL import Image
OUT='/home/claude/newsite/out'; PORT=8770
pages=sorted(p[len(OUT)+1:] for p in glob.glob(OUT+'/**/*.html',recursive=True))
bad=[]
for p in pages:
    s=open(os.path.join(OUT,p),encoding='utf-8').read()
    for u in re.findall(r'(?:href|src)="([^"#?]+)',s)+[x.split()[0] for m in re.findall(r'srcset="([^"]+)"',s) for x in m.split(',')]:
        if u.startswith(('http','mailto:','tel:','data:','upi:')): continue
        t=os.path.normpath(os.path.join(OUT,os.path.dirname(p),u))
        if os.path.isdir(t): t=os.path.join(t,'index.html')
        if not os.path.exists(t): bad.append((p,u))
print('pages',len(pages),'| broken local links:',bad[:12] or 'none')
real=[p for p in pages if 'http-equiv="refresh"' not in open(os.path.join(OUT,p)).read()]
srv=subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'--bind','127.0.0.1'],cwd=OUT,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
U='http://127.0.0.1:%d/'%PORT; errs={}; os.makedirs('/tmp/shots/all',exist_ok=True)
SHEET=['index.html','book/index.html','about.html','combined/index.html','tools/index.html','contact.html','refund-cancellation-policy.html','resources/how-vedic-kundli-reading-works.html','editorial-policy.html','reports/index.html','astrology/index.html','reviews/index.html']
try:
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args=['--no-sandbox'])
        for name,vw,tz in (('d',1280,'America/New_York'),('m',390,'Asia/Kolkata')):
            ctx=b.new_context(viewport={'width':vw,'height':800},timezone_id=tz); pg=ctx.new_page(); cur=['']
            ads=lambda: cur[0].startswith(('posts/','resources/','articles'))
            pg.on('console',lambda m: m.type=='error' and not (ads() and 'ERR_TUNNEL' in m.text) and errs.setdefault(cur[0],[]).append(m.text[:160]))
            pg.on('pageerror',lambda e: errs.setdefault(cur[0],[]).append('JS: '+str(e)[:160]))
            for p in real:
                cur[0]=p; pg.goto(U+p); pg.wait_for_timeout(200)
                ov=pg.evaluate("()=>document.documentElement.scrollWidth-document.documentElement.clientWidth")
                if ov>1: errs.setdefault(p,[]).append('sideways scroll %dpx at %d wide'%(ov,vw))
                if p in SHEET: pg.screenshot(path='/tmp/shots/all/%s_%02d.png'%(name,SHEET.index(p)),full_page=True)
            ctx.close()
        res={}
        for tz in ('Asia/Kolkata','America/New_York','Europe/London','Europe/Paris','Australia/Sydney','America/Toronto','Asia/Tokyo'):
            ctx=b.new_context(timezone_id=tz); pg=ctx.new_page(); pg.goto(U+'index.html')
            res[tz]=pg.evaluate("()=>[...document.querySelectorAll('#fees [data-fee]')].map(e=>e.textContent).join(' ')+' | '+document.querySelector('[data-pay]').textContent")
            ctx.close()
        for k,v in res.items(): print(' fees',k,'->',v)
        ctx=b.new_context(timezone_id='America/New_York'); pg=ctx.new_page(); pg.goto(U+'index.html')
        print(' home daily section drawn:', pg.evaluate("()=>!!document.querySelector('#today .tdy-w')"), '| ask box:', pg.evaluate("()=>!!document.getElementById('ask-btn')"))
        pg.click('.qs button[data-id="abroad"]'); print(' picker:',pg.inner_text('[data-t]'),'|',unquote(pg.get_attribute('#picker a[data-ask]','href')).split('text=')[1][:60])
        pg.goto(U+'reviews/'); pg.evaluate("()=>{window.__o=[];window.open=(u)=>{window.__o.push(u)}}"); pg.fill('#r-name','Test'); pg.fill('#r-country','USA'); pg.fill('#r-text','Good reading, clear and patient throughout.'); pg.check('#r-ok'); pg.click('#review button[type=submit]')
        pg.wait_for_timeout(3000)   # with direct reviews on, the WhatsApp message is the fallback when the reviews address cannot be reached
        print(' review msg:',unquote(pg.evaluate("()=>window.__o[0]||''")).split('text=')[1].replace('\n',' / ')[:230])
        pg.goto(U+'samples/#career'); pg.wait_for_timeout(200); print(' samples tab career visible:',pg.evaluate("()=>!document.getElementById('career').hidden && document.getElementById('year').hidden"))
        pg.goto(U+'tools/janma-finder/'); pg.wait_for_timeout(400); cur=[]
        pg.on('pageerror',lambda e: cur.append(str(e)[:200])); pg.on('dialog',lambda d: (cur.append('dialog: '+d.message[:120]), d.dismiss()))
        links=pg.evaluate("()=>[...document.querySelectorAll('#jf-form button')].map(e=>e.textContent.trim()).filter(t=>/example|Narrow/i.test(t))"); print(' janma buttons:',links)
        n0=pg.evaluate("()=>document.getElementById('jf-out').innerText.length")
        try:
            pg.click('#jf-example'); pg.wait_for_timeout(1500)   # fills in the invented person and runs
        except Exception as e: cur.append('click failed: '+str(e)[:100])
        txt=pg.evaluate("()=>document.getElementById('jf-out').hidden?'':document.getElementById('jf-out').innerText")
        if not txt.startswith('Best fit: '): cur.append('no clear-lead result: '+txt[:60])
        if re.search(r'undefined|NaN|null|\(\s*\)|\[\s*\]',txt): cur.append('bad text in the result')
        if pg.evaluate("()=>document.querySelectorAll('#jf-out svg.jf-bar svg').length")<2: cur.append('time bar not drawn')
        print(' janma before',n0)
        print(' janma run: result text length',len(txt),'| problems:',cur or 'none')
        b.close()
finally: srv.terminate()
print('console/page problems:',json.dumps(errs,indent=0)[:1800] if errs else 'none')
for name,tw in (('d',300),('m',150)):
    fs=sorted(glob.glob('/tmp/shots/all/%s_*.png'%name)); ims=[]
    for f in fs:
        im=Image.open(f).convert('RGB'); im=im.resize((tw,max(1,round(im.height*tw/im.width)))); ims.append(im.crop((0,0,tw,min(im.height,1500))))
    per=6 if name=='d' else 12
    for k in range(0,len(ims),per):
        S=Image.new('RGB',((tw+6)*len(ims[k:k+per]),1500),'#777')
        for i,im in enumerate(ims[k:k+per]): S.paste(im,(i*(tw+6),0))
        S.save('/tmp/shots/all/sheet_%s_%d.jpg'%(name,k//per),quality=72)
