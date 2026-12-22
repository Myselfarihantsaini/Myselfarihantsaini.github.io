# Makes a PDF of each sample file from the built site (run after build.py, then build again so the PDFs are copied in).
import os, sys, subprocess, time
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, 'out'); DST = os.path.join(ROOT, 'assets', 'pdf'); PORT = 8790
TABS = sys.argv[1:] or ['year', 'love', 'career', 'finance', 'varsha', 'rect', 'sadesati', 'saturn', 'jupiter', 'rahuketu', 'kundli', 'name', 'match']
os.makedirs(DST, exist_ok=True)
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT), '--bind', '127.0.0.1'], cwd=OUT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
CSS = ('.hdr,.ftr,.cta,.tabs,.getpdf,.phead,.crumb,.skip{display:none!important} body{background:#fff} #main>section:first-child{display:none} .wrap{padding:0!important;max-width:none} '
       '.file{border:0!important;padding:0!important} h3{break-after:avoid} tr,li,.kundli{break-inside:avoid} .brandline{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #532B2D;padding-bottom:8px;margin-bottom:18px;font-size:13px;color:#695A55}')
try:
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': 794, 'height': 1123})
        for t in TABS:
            pg.goto('http://127.0.0.1:%d/samples/#%s' % (PORT, t)); pg.wait_for_timeout(400)
            pg.add_style_tag(content=CSS)
            pg.evaluate("""(t)=>{document.querySelectorAll('[role=tab]').forEach(b=>{const p=document.getElementById(b.dataset.tab); if(p) p.hidden = b.dataset.tab!==t});
              const el=document.getElementById(t); const d=document.createElement('div'); d.className='brandline'; d.innerHTML='<strong style="font-family:var(--rz);font-size:20px;color:#532B2D;font-weight:400">Shambhavaa</strong><span>Sample report · shambhavaa.com</span>'; el.prepend(d);}""", t)
            pg.emulate_media(media='print')
            f = os.path.join(DST, 'sample-%s.pdf' % t)
            pg.pdf(path=f, format='A4', print_background=True, margin={'top': '14mm', 'bottom': '14mm', 'left': '13mm', 'right': '13mm'})
            print(t, os.path.getsize(f) // 1024, 'KB')
        b.close()
finally: srv.terminate()
