/* Sade Sati: when Saturn passes the sign before the Moon, the Moon's sign and the sign after it. Dates come from the engine and can be a few days out. */
(function () {
  'use strict';
  var S = window.SH, $ = S.$;
  function ms(JD) { return (JD - 2440587.5) * S.DAY; }
  function runs(y0, y1) {   // Saturn's sign day by day
    var out = [], a = julianDay(y0, 1, 1, 0), b = julianDay(y1, 12, 31, 0), cur = null;
    for (var JD = a; JD <= b; JD += 1) {
      var T = (JD - 2451545.0) / 36525, s = Math.floor(norm360(planetLong('Saturn', T) - lahiri(JD)) / 30);
      if (!cur || cur.sign !== s) { if (cur) cur.to = JD; cur = { sign: s, from: JD, to: b }; out.push(cur); }
    }
    return out;
  }
  window.__saturnRuns = runs;
  function groups(list, signs) {   // stretches spent in any of these signs, joined when Saturn steps out for under 400 days
    var g = [], last = null;
    list.forEach(function (r) {
      if (signs.indexOf(r.sign) < 0) return;
      if (last && r.from - last.to < 400) { last.parts.push(r); last.to = r.to; } else { last = { from: r.from, to: r.to, parts: [r] }; g.push(last); }
    });
    return g;
  }
  function span(a, b) { return S.fmt(ms(a)) + ' to ' + S.fmt(ms(b)); }
  $('ss-form').addEventListener('submit', function (e) {
    e.preventDefault();
    var m = +$('ss-sign').value, by = parseInt($('ss-year').value, 10), err = $('ss-err'), yNow = new Date().getUTCFullYear();
    if (isNaN(m) || m < 0) { err.textContent = 'Choose your Moon sign.'; return; }
    if ($('ss-year').value && (isNaN(by) || by < 1900 || by > yNow)) { err.textContent = 'Check the year of birth.'; return; }
    err.textContent = '';
    var y0 = isNaN(by) ? yNow - 32 : by, y1 = Math.max(yNow + 32, y0 + 90), list = runs(y0 - 1, y1), today = S.now();
    var first = (m + 11) % 12, last = (m + 1) % 12, PH = {}; PH[first] = 'First phase'; PH[m] = 'Second phase, over your Moon'; PH[last] = 'Third phase';
    var cyc = groups(list, [first, m, last]), nowIn = cyc.filter(function (c) { return today >= c.from && today < c.to; })[0], next = cyc.filter(function (c) { return c.from > today; })[0];
    var status;
    if (nowIn) { var p = nowIn.parts.filter(function (r) { return today >= r.from && today < r.to; })[0]; status = p ? 'You are in Sade Sati now: ' + PH[p.sign].toLowerCase() + ', with Saturn in ' + S.SIGN[p.sign] + '. This cycle runs ' + span(nowIn.from, nowIn.to) + '.' : 'You are between two parts of a Sade Sati cycle that runs ' + span(nowIn.from, nowIn.to) + '.'; }
    else status = 'You are not in Sade Sati now.' + (next ? ' Your next cycle begins around ' + S.fmt(ms(next.from)) + '.' : '');
    var table = cyc.map(function (c) {
      return '<tr class="' + (c === nowIn ? 'now' : '') + '"><td><strong>' + S.fmt(ms(c.from)).slice(-4) + ' to ' + S.fmt(ms(c.to)).slice(-4) + '</strong></td><td>'
        + c.parts.map(function (r) { return PH[r.sign] + ' (Saturn in ' + S.SIGN[r.sign] + '): ' + span(r.from, r.to); }).join('<br>') + '</td></tr>';
    }).join('');
    var small = groups(list, [(m + 3) % 12]).map(function (c) { return ['4th from your Moon (' + S.SIGN[(m + 3) % 12] + ')', c]; }).concat(groups(list, [(m + 7) % 12]).map(function (c) { return ['8th from your Moon (' + S.SIGN[(m + 7) % 12] + ')', c]; }))
      .sort(function (a, b) { return a[1].from - b[1].from; }).map(function (x) { return '<tr class="' + (today >= x[1].from && today < x[1].to ? 'now' : '') + '"><td>' + x[0] + '</td><td>' + x[1].parts.map(function (r) { return span(r.from, r.to); }).join('<br>') + '</td></tr>'; }).join('');
    S.show('ss-out', '<h2>Sade Sati for a ' + S.SIGN[m] + ' Moon</h2><p class="lede" style="margin-top:14px">' + status + '</p>'
      + '<h3 style="margin-top:36px">Your cycles</h3><div class="tw"><table><thead><tr><th>Cycle</th><th>The three phases</th></tr></thead><tbody>' + table + '</tbody></table></div>'
      + '<h3 style="margin-top:36px">The two shorter passages (dhaiya)</h3><div class="tw"><table><thead><tr><th>Saturn in the</th><th>Dates</th></tr></thead><tbody>' + small + '</tbody></table></div>'
      + '<p class="small" style="margin-top:16px">Dates are worked out in your browser and can be a few days out near a change of sign. Sade Sati is counted from the Moon sign alone. How it goes for you depends on Saturn’s place and strength in your own chart and on the period you are running.</p>');
  });
})();
