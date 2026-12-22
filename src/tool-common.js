/* Shared by the newer free tools and the sky panel on the home page. Loads after astro-engine.js. Nothing here stores or sends what is typed,
   except the place name, which goes to a public map service (Open-Meteo) to find its position. */
window.SH = (function () {
  'use strict';
  var SIGN = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces'];
  var LORD = ['Mars', 'Venus', 'Mercury', 'Moon', 'Sun', 'Mercury', 'Venus', 'Mars', 'Jupiter', 'Saturn', 'Saturn', 'Jupiter'];
  var NAK = ['Ashwini', 'Bharani', 'Krittika', 'Rohini', 'Mrigashira', 'Ardra', 'Punarvasu', 'Pushya', 'Ashlesha', 'Magha', 'Purva Phalguni', 'Uttara Phalguni', 'Hasta', 'Chitra', 'Swati', 'Vishakha', 'Anuradha',
    'Jyeshtha', 'Mula', 'Purva Ashadha', 'Uttara Ashadha', 'Shravana', 'Dhanishta', 'Shatabhisha', 'Purva Bhadrapada', 'Uttara Bhadrapada', 'Revati'];
  var DASA = ['Ketu', 'Venus', 'Sun', 'Moon', 'Mars', 'Rahu', 'Jupiter', 'Saturn', 'Mercury'], YRS = { Ketu: 7, Venus: 20, Sun: 6, Moon: 10, Mars: 7, Rahu: 18, Jupiter: 16, Saturn: 19, Mercury: 17 };
  var ORDER = ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Rahu', 'Ketu'], NS = 360 / 27, DAY = 86400000;
  var MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function ord(n) { return n + (n % 100 >= 11 && n % 100 <= 13 ? 'th' : n % 10 === 1 ? 'st' : n % 10 === 2 ? 'nd' : n % 10 === 3 ? 'rd' : 'th'); }
  function deg(x) { var d = Math.floor(x), m = Math.floor((x - d) * 60); return d + '°' + (m < 10 ? '0' : '') + m + '′'; }
  function fmt(ms) { var d = new Date(ms); return d.getUTCDate() + ' ' + MON[d.getUTCMonth()] + ' ' + d.getUTCFullYear(); }
  function edge(x, span, by) { var r = x % span; return r < by || r > span - by; }

  // Sidereal longitudes (Lahiri) for a moment given as a Julian day in UT
  function sky(JD) {
    var T = (JD - 2451545.0) / 36525, ay = lahiri(JD), sid = function (x) { return norm360(x - ay); };
    var L = { Sun: sid(sunLong(T)), Moon: sid(moonLong(T)), Mars: sid(planetLong('Mars', T)), Mercury: sid(planetLong('Mercury', T)), Jupiter: sid(planetLong('Jupiter', T)), Venus: sid(planetLong('Venus', T)), Saturn: sid(planetLong('Saturn', T)) };
    L.Rahu = sid(meanNode(T)); L.Ketu = norm360(L.Rahu + 180);
    return { L: L, T: T, ay: ay };
  }
  function place(l) { var s = Math.floor(l / 30), n = Math.floor(l / NS); return { lon: l, sign: s, deg: l - s * 30, nak: n, pada: Math.floor((l % NS) / (NS / 4)) + 1, star: DASA[n % 9] }; }
  // b: {y, mo, d, h, mi, tz, lat, lon}. lat and lon may be missing: then there is no rising sign and no houses.
  function chart(b) {
    var JD = julianDay(b.y, b.mo, b.d, b.h + b.mi / 60 - b.tz), s = sky(JD), P = {}, out = { JD: JD, P: P, asc: null, lag: null };
    if (typeof b.lat === 'number' && typeof b.lon === 'number' && !isNaN(b.lat) && !isNaN(b.lon)) { out.asc = norm360(ascendant(JD, s.T, b.lat, b.lon) - s.ay); out.lag = Math.floor(out.asc / 30); }
    ORDER.forEach(function (p) { P[p] = place(s.L[p]); if (out.lag !== null) P[p].house = ((P[p].sign - out.lag + 12) % 12) + 1; });
    return out;
  }
  function now() { var d = new Date(); return julianDay(d.getUTCFullYear(), d.getUTCMonth() + 1, d.getUTCDate(), d.getUTCHours() + d.getUTCMinutes() / 60); }

  // Vimshottari periods from the Moon's position. Times are kept as the birth place's own clock.
  function vimshottari(moonLon, b) {
    var n = Math.floor(moonLon / NS), frac = (moonLon % NS) / NS, i0 = n % 9, Y = 365.25 * DAY;
    var t = Date.UTC(b.y, b.mo - 1, b.d, b.h, b.mi) - frac * YRS[DASA[i0]] * Y, out = [];
    for (var k = 0; k < 9; k++) {
      var md = DASA[(i0 + k) % 9], len = YRS[md] * Y, ads = [], ta = t;
      for (var q = 0; q < 9; q++) { var ad = DASA[(i0 + k + q) % 9], la = len * YRS[ad] / 120; ads.push({ lord: ad, from: ta, to: ta + la }); ta += la; }
      out.push({ lord: md, from: t, to: t + len, ads: ads }); t += len;
    }
    return { list: out, balance: (1 - frac) * YRS[DASA[i0]], first: DASA[i0] };
  }

  function offsetFor(zone, y, mo, d, h, mi) {   // hours east of UTC in that zone at that local time
    try {
      var t = Date.UTC(y, mo - 1, d, h, mi), f = new Intl.DateTimeFormat('en-US', { timeZone: zone, hourCycle: 'h23', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric' });
      var q = {}; f.formatToParts(new Date(t)).forEach(function (x) { q[x.type] = +x.value; });
      return (Date.UTC(q.year, q.month - 1, q.day, q.hour, q.minute) - t) / 3600000;
    } catch (e) { return null; }
  }

  // A birth form: fields named <p>-date, <p>-time, <p>-place, <p>-find, <p>-found, <p>-list, <p>-lat, <p>-lon, <p>-tz
  var zones = {};
  function bind(p) {
    if (!$(p + '-find')) return;
    var search = function () {
      var q = $(p + '-place').value.trim(), st = $(p + '-found'), list = $(p + '-list');
      if (q.length < 2) { st.textContent = 'Type a town or city first.'; return; }
      st.textContent = 'Looking up the place…'; list.innerHTML = '';
      var parts = q.split(',').map(function (x) { return x.trim(); }).filter(Boolean), hint = parts.slice(1).join(' ').toLowerCase();
      fetch('https://geocoding-api.open-meteo.com/v1/search?count=8&language=en&format=json&name=' + encodeURIComponent(parts[0] || q)).then(function (r) { return r.json(); }).then(function (j) {
        var res = (j && j.results) || [];
        if (hint) res.sort(function (a, b) { var f = function (r) { return ([r.name, r.admin1, r.country].join(' ').toLowerCase().indexOf(hint) >= 0) ? 1 : 0; }; return f(b) - f(a); });
        res = res.slice(0, 6);
        if (!res.length) { st.textContent = 'No place found by that name. Try the nearest city, or enter the position yourself below.'; return; }
        st.textContent = 'Choose the place:';
        res.forEach(function (r) {
          var b = document.createElement('button'); b.type = 'button'; b.className = 'mini';
          var label = [r.name, r.admin1, r.country].filter(Boolean).join(', '); b.textContent = label;
          b.addEventListener('click', function () { zones[p] = r.timezone; $(p + '-lat').value = r.latitude.toFixed(4); $(p + '-lon').value = r.longitude.toFixed(4); $(p + '-tz').value = ''; st.textContent = 'Using ' + label + '.'; list.innerHTML = ''; });
          list.appendChild(b);
        });
      }).catch(function () { st.textContent = 'The place search is not reachable just now. Enter the position yourself below.'; });
    };
    $(p + '-find').addEventListener('click', search);
    $(p + '-place').addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); search(); } });
  }
  // Reads a birth form. Returns {err: '...'} or the birth details. opt: {time: true, place: true} say what is required; who is a word for messages.
  function read(p, opt, who) {
    opt = opt || {}; who = who ? who + ': ' : '';
    var d = ($(p + '-date').value || '').split('-'), tEl = $(p + '-time'), t = tEl && tEl.value ? tEl.value.split(':') : [], need = [];
    if (d.length !== 3) need.push('date of birth');
    if (opt.time && t.length < 2) need.push('time of birth');
    var lat = $(p + '-lat') ? parseFloat($(p + '-lat').value) : NaN, lon = $(p + '-lon') ? parseFloat($(p + '-lon').value) : NaN, tz = $(p + '-tz') ? parseFloat($(p + '-tz').value) : NaN;
    var hasPlace = !isNaN(lat) && !isNaN(lon);
    if (opt.place && !hasPlace) need.push('place of birth (press Find and choose it)');
    if (need.length) return { err: who + 'still needed: ' + need.join(', ') + '.' };
    var b = { y: +d[0], mo: +d[1], d: +d[2], h: t.length >= 2 ? +t[0] : 12, mi: t.length >= 2 ? +t[1] : 0, timed: t.length >= 2 };
    if (isNaN(tz)) tz = zones[p] ? offsetFor(zones[p], b.y, b.mo, b.d, b.h, b.mi) : null;
    if (tz === null || isNaN(tz)) { if (opt.place) return { err: who + 'add the hours ahead of UTC for the birth place (India is 5.5).' }; tz = 5.5; b.guessTz = true; }
    b.tz = tz; if (hasPlace) { b.lat = lat; b.lon = lon; }
    return b;
  }
  // Shows a result and, under it, a way to send that result with a question. The message holds the result's heading only, never the birth details.
  function show(id, html) {
    var el = $(id); el.innerHTML = html;
    var h = el.querySelector('h2'), h1 = document.querySelector('h1'), msg = ['Namaste Arihant, I used the ' + (h1 ? h1.innerText.replace(/\s+/g, ' ').trim() : 'free tool') + ' on shambhavaa.com.', 'My result: ' + (h ? h.textContent.replace(/\s+/g, ' ').trim() : '') + '.', '', 'My question: '];
    el.insertAdjacentHTML('beforeend', '<div class="askres"><h3>Want this read in your own chart?</h3><p>A free tool shows one part of the chart. Send me this result with your question, and I will tell you which reading answers it and what it costs.</p><p class="acts" style="margin-top:16px"><a class="btn dark" rel="noopener" target="_blank" href="https://wa.me/919057918251?text=' + encodeURIComponent(msg.join('\n')) + '">Ask about this result</a></p></div>');
    el.hidden = false; el.scrollIntoView({ block: 'start' });
  }
  return { SIGN: SIGN, LORD: LORD, NAK: NAK, DASA: DASA, YRS: YRS, ORDER: ORDER, NS: NS, DAY: DAY, $: $, esc: esc, ord: ord, deg: deg, fmt: fmt, edge: edge, sky: sky, place: place, chart: chart, now: now,
    vimshottari: vimshottari, offsetFor: offsetFor, bind: bind, read: read, show: show };
})();
