/* Shambhavaa. One script for every page. Nothing here sends data anywhere:
   forms only build a WhatsApp message that the visitor sends themselves. */
(function () {
  'use strict';
  var WA = 'https://wa.me/919057918251?text=';
  // Fees by country. To change a fee, change it here and in build.py (FEES), then rebuild.
  var FEES = {"IN": {"s": "₹", "name": "India", "money": "rupees", "one": "499", "topic": "", "full": "1,499", "map": "1,499", "match": "3,100", "manifest": "1,100", "blueprint": "", "classes": "5,551", "rep": "799", "repv": "899", "replk": "999", "year": "799", "reports": "799", "vastu": "1,499", "num": "999", "inr": 1}, "US": {"s": "$", "name": "the United States", "money": "US dollars", "one": "21", "topic": "59", "full": "119", "map": "119", "match": "229", "manifest": "55", "blueprint": "351", "classes": "59", "rep": "29", "repv": "33", "replk": "35", "year": "29", "reports": "29", "vastu": "119", "num": "49", "inr": 93}, "GB": {"s": "£", "name": "the United Kingdom", "money": "pounds", "one": "17", "topic": "47", "full": "95", "map": "95", "match": "179", "manifest": "45", "blueprint": "279", "classes": "45", "rep": "23", "repv": "25", "replk": "27", "year": "23", "reports": "23", "vastu": "95", "num": "39", "inr": 119}, "EU": {"s": "€", "name": "Europe", "money": "euros", "one": "19", "topic": "55", "full": "109", "map": "109", "match": "215", "manifest": "49", "blueprint": "329", "classes": "55", "rep": "27", "repv": "31", "replk": "33", "year": "27", "reports": "27", "vastu": "109", "num": "45", "inr": 100}, "AU": {"s": "A$", "name": "Australia", "money": "Australian dollars", "one": "35", "topic": "89", "full": "185", "map": "185", "match": "355", "manifest": "85", "blueprint": "549", "classes": "89", "rep": "45", "repv": "49", "replk": "55", "year": "45", "reports": "45", "vastu": "185", "num": "75", "inr": 60}, "CA": {"s": "C$", "name": "Canada", "money": "Canadian dollars", "one": "29", "topic": "85", "full": "169", "map": "169", "match": "329", "manifest": "79", "blueprint": "499", "classes": "85", "rep": "39", "repv": "47", "replk": "49", "year": "39", "reports": "39", "vastu": "169", "num": "69", "inr": 65}, "XX": {"s": "$", "name": "your country", "money": "US dollars", "one": "21", "topic": "59", "full": "119", "map": "119", "match": "229", "manifest": "55", "blueprint": "351", "classes": "59", "rep": "29", "repv": "33", "replk": "35", "year": "29", "reports": "29", "vastu": "119", "num": "49", "inr": 93}};
  var PAY = {"upi": "", "name": "Arihant Saini", "course": "3,500", "reviews": "https://script.google.com/macros/s/AKfycby7qbySQcUBwLIp_Czgd-H_IINvOyrT4GRHR6yfBa6NptA14DXxqprtPO8QLGkydeL6RQ/exec"};
  var EURO = /^Europe\/(Amsterdam|Athens|Berlin|Bratislava|Brussels|Dublin|Helsinki|Lisbon|Ljubljana|Luxembourg|Madrid|Malta|Paris|Riga|Rome|Tallinn|Vienna|Vilnius|Zagreb)$/;
  function where() {
    var z = '';
    try { z = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    if (/^Asia\/(Kolkata|Calcutta)$/.test(z)) return 'IN';
    if (z === 'Europe/London') return 'GB';
    if (EURO.test(z)) return 'EU';
    if (/^Australia\//.test(z)) return 'AU';
    if (/^America\/(Toronto|Vancouver|Edmonton|Winnipeg|Halifax|St_Johns|Regina|Moncton)$/.test(z)) return 'CA';
    if (/^(America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Detroit|Anchorage|Boise|Indiana.*|Kentucky.*)|Pacific\/Honolulu)$/.test(z)) return 'US';
    return 'XX';
  }
  try {
    if (window.top !== window.self && !document.querySelector('meta[name="claude:search"]')) {
      document.documentElement.innerHTML = '<body style="font:18px sans-serif;padding:24px"><a href="' + location.href.replace(/"/g, '') + '" target="_top">Open shambhavaa.com</a></body>'; return;
    }
  } catch (e) {}
  var C = where(), F = FEES[C] || FEES.XX;
  function each(sel, fn, root) { Array.prototype.forEach.call((root || document).querySelectorAll(sel), fn); }
  function fee(key) { return F[key] ? F.s + F[key] : ''; }

  // 1. Fees in the visitor's own currency
  each('[data-fee]', function (el) {
    var v = fee(el.getAttribute('data-fee'));
    if (v) el.textContent = v; else if (el.hasAttribute('data-ask')) { el.textContent = el.getAttribute('data-ask'); el.className = 'ask'; }
  });
  each('[data-feeline]', function (el) { el.textContent = C === 'XX' ? 'Fees in US dollars' : 'Fees for ' + F.name + ', in ' + F.money; });
  each('[data-pay]', function (el) { el.textContent = C === 'IN' ? 'Pay by UPI when you book.' : 'Pay by Wise or Remitly. The payment link comes on WhatsApp.'; });
  each('[data-about]', function (el) { if (C !== 'IN' && F.inr) el.textContent = ' (about ' + F.s + Math.round(+el.getAttribute('data-about') / F.inr) + ')'; });
  each('[data-only]', function (el) { var want = el.getAttribute('data-only'); el.hidden = want === 'IN' ? C !== 'IN' : C === 'IN'; });

  // On a phone the list of headings starts closed
  try { if (window.matchMedia('(max-width:900px)').matches) each('.toc', function (el) { el.removeAttribute('open'); }); } catch (e) {}

  // The Readings menu on pages built before the astrocartography page existed
  each('#nav .sub a[href$="numerology/"]', function (a) {
    if (a.parentNode.querySelector('a[href*="astrocartography/"]')) return;
    var n = document.createElement('a'); n.href = a.getAttribute('href').replace(/numerology\/$/, 'astrocartography/'); n.textContent = 'Astrocartography reading';
    a.parentNode.insertBefore(n, a);
  });

  // 3. Phone menu
  var mb = document.querySelector('.menu-btn'), nav = document.getElementById('nav');
  if (mb && nav) {
    var setMenu = function (open) { nav.classList.toggle('open', open); mb.setAttribute('aria-expanded', open ? 'true' : 'false'); if (!open) mb.focus(); };
    mb.addEventListener('click', function () { var open = !nav.classList.contains('open'); setMenu(open); if (open) { var x = nav.querySelector('.nav-x'); if (x) x.focus(); } });
    var nx = nav.querySelector('.nav-x'); if (nx) nx.addEventListener('click', function () { setMenu(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) setMenu(false); });
    document.addEventListener('click', function (e) { if (nav.classList.contains('open') && !nav.contains(e.target) && e.target !== mb) setMenu(false); });
  }

  // 4. Question picker on the home page
  var pick = document.getElementById('picker');
  if (pick) {
    var Q = JSON.parse(pick.getAttribute('data-q'));
    var show = function (id) {
      var q = Q.filter(function (x) { return x.id === id; })[0]; if (!q) return;
      each('.qs button', function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-id') === id ? 'true' : 'false'); }, pick);
      each('.kundli g', function (g) {
        var n = +g.getAttribute('data-h'), i = q.on.indexOf(n);
        g.setAttribute('class', i === 0 ? 'main' : i > 0 ? 'on' : '');
      }, pick);
      pick.querySelector('[data-t]').textContent = q.title;
      pick.querySelector('[data-w]').textContent = q.why;
      pick.querySelector('[data-v]').textContent = q.varga;
      var more = pick.querySelector('[data-more]'); more.href = q.url; more.textContent = q.link;
      pick.querySelector('[data-ask]').href = WA + encodeURIComponent('Namaste, my question is: ' + q.ask);
    };
    each('.qs button', function (b) { b.addEventListener('click', function () { show(b.getAttribute('data-id')); }); }, pick);
  }

  // 5. Tabs (sample files)
  each('.tabs', function (bar) {
    var btns = bar.querySelectorAll('button');
    // On a phone the bar is one row that scrolls sideways: keep the chosen tab in sight, without moving the page.
    var see = function () {
      var b = bar.querySelector('[aria-selected=true]');
      if (b && bar.scrollWidth > bar.clientWidth) bar.scrollLeft = Math.max(0, b.offsetLeft - bar.offsetLeft - 24);
    };
    var go = function (id) {
      Array.prototype.forEach.call(btns, function (b) {
        var on = b.getAttribute('data-tab') === id; b.setAttribute('aria-selected', on ? 'true' : 'false');
        var p = document.getElementById(b.getAttribute('data-tab')); if (p) p.hidden = !on;
      });
      see();
    };
    Array.prototype.forEach.call(btns, function (b) { b.addEventListener('click', function () { go(b.getAttribute('data-tab')); }); });
    var fromHash = function () { var h = location.hash.replace('#', ''); go(h && bar.querySelector('[data-tab="' + h + '"]') ? h : btns[0].getAttribute('data-tab')); };
    window.addEventListener('hashchange', fromHash); fromHash();
    // the tabs get narrower when the site's own font arrives, so place the chosen tab again then
    window.addEventListener('load', see); if (document.fonts && document.fonts.ready) document.fonts.ready.then(see);
  });

  // Opens WhatsApp with the message. If the browser blocks the new window, the link under the button does the same.
  function send(msg, id) {
    var url = WA + encodeURIComponent(msg.join('\n'));
    document.getElementById(id + '-go').href = url;
    document.getElementById(id + '-done').hidden = false;
    try { window.open(url, '_blank', 'noopener'); } catch (e) {}
  }
  function val(f, n) { var el = f.elements[n]; return el ? String(el.value || '').trim() : ''; }
  function clip(s, n) { return s.length > n ? s.slice(0, n) : s; }

  // 5b. Asking a question. Every way in opens WhatsApp with a message that names the page it came from, so each enquiry shows where it started.
  //     Nothing typed here is stored or sent anywhere except into the visitor's own WhatsApp.
  var h1 = document.querySelector('h1'), from = '(Sent from: ' + clip((h1 ? h1.innerText : document.title).replace(/\s+/g, ' ').trim(), 80) + ', shambhavaa.com)';
  function askUrl(q) { return WA + encodeURIComponent(['Namaste Arihant, I have a question' + (q ? '.' : ' about my chart.'), ''].concat(q ? [q, ''] : []).concat([from]).join('\n')); }
  Array.prototype.forEach.call(document.querySelectorAll('a[data-wa]'), function (a) { a.href = askUrl(''); });
  var askBtn = document.getElementById('ask-btn'), askQ = document.getElementById('ask-q');
  if (askBtn && askQ) askBtn.addEventListener('click', function () {
    var q = clip(askQ.value.replace(/\s+/g, ' ').trim(), 400);
    send(['Namaste Arihant, I have a question' + (q ? '.' : ' about my chart.'), ''].concat(q ? [q, ''] : []).concat([from]), 'ask');
  });
  // A slim bar on phones, shown only after some scrolling and never over the ask box or the footer. It can be closed for the visit.
  var askSec = document.getElementById('ask'), barOff = false;
  try { barOff = sessionStorage.getItem('sh-askbar') === '0'; } catch (e) {}
  if (askSec && !barOff) {
    var bar = document.createElement('div'), book = document.querySelector('.hdr .btn');
    bar.className = 'askbar'; bar.hidden = true; bar.lang = 'en';
    bar.innerHTML = '<a class="btn" rel="noopener" target="_blank">Ask on WhatsApp</a>' + (book ? '<a class="bk">Book</a>' : '') + '<button type="button" aria-label="Hide this bar">×</button>';
    bar.querySelector('.btn').href = askUrl(''); if (book) bar.querySelector('.bk').href = book.href;
    document.body.appendChild(bar);
    var place = function () { bar.hidden = barOff || window.scrollY < 600 || askSec.getBoundingClientRect().top < window.innerHeight; };
    window.addEventListener('scroll', place, { passive: true }); window.addEventListener('resize', place);
    bar.querySelector('button').addEventListener('click', function () { barOff = true; place(); try { sessionStorage.setItem('sh-askbar', '0'); } catch (e) {} });
  }

  // 6. Booking: details, then payment, then a WhatsApp message. Nothing is stored and no payment detail is read.
  var bf = document.getElementById('book');
  if (bf) {
    var R = { one: 'One question', topic: 'One-topic session', full: 'Full reading', match: 'Marriage matching', manifest: 'Manifest with your chart', vastu: 'Astro-vastu reading', map: 'Astrocartography reading', num: 'Numerology reading', blueprint: 'Life Blueprint' };
    var MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
    var s1 = document.getElementById('b-step1'), s2 = document.getElementById('b-step2'), steps = document.getElementById('b-steps').children;
    var want = (location.search.match(/[?&]r=(\w+)/) || [])[1];
    if (want && R[want] && fee(want)) bf.elements.r.value = want;
    var step = function (n) {
      s1.hidden = n !== 1; s2.hidden = n === 1;
      for (var i = 0; i < steps.length; i++) { if (i === n - 1) steps[i].setAttribute('aria-current', 'step'); else steps[i].removeAttribute('aria-current'); }
    };
    var sync = function () {
      var r = bf.elements.r.value;
      document.getElementById('b-name').textContent = R[r];
      document.getElementById('b-fee').textContent = fee(r);
      document.getElementById('b-match').hidden = r !== 'match';
      var bm = document.getElementById('b-map'); if (bm) bm.hidden = r !== 'map';
      bf.elements.time.disabled = bf.elements.notime.checked;
    };
    bf.addEventListener('change', sync); sync();
    bf.addEventListener('submit', function (e) {
      e.preventDefault();
      var r = bf.elements.r.value, need = [], err = document.getElementById('b-err');
      if (!val(bf, 'name')) need.push('your name');
      if (!val(bf, 'date')) need.push('date of birth');
      if (!val(bf, 'time') && !bf.elements.notime.checked) need.push('time of birth');
      if (!val(bf, 'place')) need.push('city of birth');
      if (C !== 'IN' && !val(bf, 'live')) need.push('where you live at present');
      if (!bf.elements.adult.checked) need.push('the 18 or older box');
      if (need.length) { err.textContent = 'Still needed: ' + need.join(', ') + '.'; err.focus(); return; }
      err.textContent = '';
      document.getElementById('p-amt').textContent = fee(r);
      document.getElementById('p-for').textContent = R[r] + ' for ' + val(bf, 'name');
      var qr = document.getElementById('p-qr'), app = document.getElementById('p-app');
      if (qr) qr.src = qr.getAttribute('data-qr') + r + '.svg';
      if (app) app.href = 'upi://pay?pa=' + PAY.upi + '&pn=' + encodeURIComponent(PAY.name) + '&am=' + F[r].replace(/,/g, '') + '&cu=INR&tn=' + encodeURIComponent('Shambhavaa ' + R[r]);
      step(2); s2.focus(); s2.scrollIntoView({ block: 'start' });
    });
    document.getElementById('p-back').addEventListener('click', function () { document.getElementById('b-done').hidden = true; step(1); });
    each('#p-copy,[data-copy]', function (b) {
      b.addEventListener('click', function () {
        var done = function () { b.textContent = 'Copied'; setTimeout(function () { b.textContent = 'Copy'; }, 2000); };
        try { navigator.clipboard.writeText(PAY.upi).then(done, function () {}); } catch (e) {}
      });
    });
    var details = function (first) {
      var d = val(bf, 'date').split('-');
      var born = d.length === 3 ? (+d[2]) + ' ' + MON[+d[1] - 1] + ' ' + d[0] : val(bf, 'date');
      var msg = [first, 'Name: ' + val(bf, 'name'), 'Date of birth: ' + born, 'Time of birth: ' + (bf.elements.notime.checked ? 'not known' : val(bf, 'time')), 'City of birth: ' + val(bf, 'place')];
      if (C !== 'IN') msg.push('I live in: ' + val(bf, 'live'));
      msg.push('I am 18 or older.');
      for (var i = 0; i < steps.length; i++) { if (i === 2) steps[i].setAttribute('aria-current', 'step'); else steps[i].removeAttribute('aria-current'); }
      return msg;
    };
    var pb = document.getElementById('p-paid');
    if (pb) pb.addEventListener('click', function () {
      var r = bf.elements.r.value;
      var msg = details(PAY.upi ? 'Namaste, I have paid ' + fee(r) + ' by UPI for: ' + R[r] + '.' : 'Namaste, I would like to book: ' + R[r] + ' (' + fee(r) + '). Please send me the UPI details.');
      if (PAY.upi) msg.push('My payment screenshot is attached.');
      send(msg, 'b');
    });
    each('[data-via]', function (b) {
      b.addEventListener('click', function () {
        var r = bf.elements.r.value, via = b.getAttribute('data-via');
        send(details('Namaste, I would like to book: ' + R[r] + ' (' + fee(r) + '). I would like to pay with ' + via + '. Please send me the payment link.'), 'b');
      });
    }, bf);
  }

  // Course: name and place, then a WhatsApp message
  var jf = document.getElementById('join-form');
  if (jf) each('[data-join]', function (b) {
    b.addEventListener('click', function () {
      var need = [], err = document.getElementById('j-err'), via = b.getAttribute('data-join');
      if (!val(jf, 'name')) need.push('your name');
      if (!val(jf, 'live')) need.push('where you live');
      if (need.length) { err.textContent = 'Still needed: ' + need.join(', ') + '.'; return; }
      err.textContent = '';
      send(['Namaste, I would like to join the Learn Astrology course (₹' + PAY.course + ').' + (via === 'UPI' ? ' Please send me the UPI details.' : ' I would like to pay with ' + via + '. Please send me the payment link.'),
        'Name: ' + val(jf, 'name'), 'I live in: ' + val(jf, 'live')], 'j');
    });
  }, jf);

  // 7. Review form. With a reviews address set, a review is saved and shown at once. Without one, or if saving fails, it becomes a WhatsApp message.
  var rf = document.getElementById('review'), liveBox = document.getElementById('live-reviews');
  function revFig(r) {   // built with text nodes only, so nothing a visitor types can run as code
    var f = document.createElement('figure'), q = document.createElement('blockquote'), c = document.createElement('figcaption'), n = document.createElement('strong');
    f.className = 'rev'; q.textContent = '“' + r.text + '”'; n.textContent = r.name;
    c.appendChild(n); c.appendChild(document.createTextNode((r.country ? ', ' + r.country : '') + '. ' + (r.reading || 'Reading') + '.'));
    f.appendChild(q); f.appendChild(c); return f;
  }
  if (liveBox && PAY.reviews) fetch(PAY.reviews).then(function (r) { return r.json(); }).then(function (d) {
    (d.reviews || []).forEach(function (r) { if (r && r.text && r.name) liveBox.appendChild(revFig(r)); });
  }).catch(function () {});
  if (rf) rf.addEventListener('submit', function (e) {
    e.preventDefault();
    var need = [], err = document.getElementById('r-err');
    if (!val(rf, 'name')) need.push('your name');
    if (val(rf, 'text').length < 20) need.push('a review of at least a sentence');
    if (!rf.elements.ok.checked) need.push('the agreement box');
    if (need.length) { err.textContent = 'Still needed: ' + need.join(', ') + '.'; return; }
    err.textContent = '';
    var msg = ['Review for shambhavaa.com', 'Name: ' + val(rf, 'name'), 'Show my name as: ' + (val(rf, 'show') || val(rf, 'name')),
      'Country: ' + val(rf, 'country'), 'Reading: ' + rf.elements.reading.value, '', clip(val(rf, 'text'), 1500), '',
      'I took a reading with Shambhavaa and I agree to this review being published.'];
    if (!PAY.reviews) { send(msg, 'r'); return; }
    var last = 0; try { last = +localStorage.getItem('sh-rev') || 0; } catch (x) {}
    if (Date.now() - last < 12 * 3600 * 1000) { err.textContent = 'You have already posted a review today. Thank you.'; return; }
    var btn = rf.querySelector('button[type=submit]'), label = btn.textContent, done = document.getElementById('r-done'), say = document.getElementById('r-say'), go = document.getElementById('r-go');
    var body = { name: val(rf, 'show') || val(rf, 'name'), country: val(rf, 'country'), reading: rf.elements.reading.value, text: clip(val(rf, 'text'), 1200), agree: true,
                 website: rf.elements.website ? rf.elements.website.value : '' };
    btn.disabled = true; btn.textContent = 'Posting…';
    fetch(PAY.reviews, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(body) })
      .then(function (r) { return r.json(); })
      .then(function (d) {
        if (!d || !d.ok) throw new Error('refused');
        try { localStorage.setItem('sh-rev', String(Date.now())); } catch (x) {}
        rf.reset(); btn.disabled = false; btn.textContent = label; done.hidden = false;
        go.hidden = true; say.textContent = d.shown ? 'Thank you. Your review is on this page now.' : 'Thank you. Your review is received. It has a link, an email address or a phone number in it, so it will show after a check.';
        if (d.shown && liveBox) { var f = revFig(body); liveBox.insertBefore(f, liveBox.firstChild); f.scrollIntoView({ block: 'center' }); }
      })
      .catch(function () { btn.disabled = false; btn.textContent = label; go.hidden = false; say.textContent = 'The review could not be saved just now, so it has been put into a WhatsApp message instead. Press send there.'; send(msg, 'r'); });
  });
})();
