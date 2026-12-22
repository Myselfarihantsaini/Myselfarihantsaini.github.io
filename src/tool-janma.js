/* Janma finder: narrows an uncertain birth time from dated life events.
   Method: star-based zodiac (Lahiri), whole-sign houses, Vimshottari dasha. A birth time is tried every two minutes across the window.
   For each one, every event scores 2 points if the sub-period (antardasha) lord running on its date is linked with the event, and 1 point
   if the main period (mahadasha) lord is. A lord is linked if it rules one of the event's houses, sits in one of them, or is the event's
   planet; for Rahu or Ketu the lord of the sign it sits in is counted too. Birth times that share a rising sign form a run, and the runs
   are ranked by their best score. The top run is then graded: a clear lead, a slight lead, or no separation (see RULE below).
   The smallest claim is a window: no single minute is ever named. */
(function () {
  'use strict';
  var S = window.SH, $ = S.$, STEP = 2, ROWS = 6;
  var EV = JSON.parse($('jf-events').getAttribute('data-ev'));   // houses and planet for each kind of event, written by janma.py
  var MONTH = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var NUM = ['no', 'one', 'two', 'three', 'four', 'five', 'six'];
  // The grades. A clear lead needs this many events, the top run this many points ahead of the second, and at this share of the maximum or more
  // (with up to six events that means the full score). A lead of 2 or more points that falls short of this is a slight lead; less is no separation.
  // The thresholds and the table under them come from tmp/janma_sim.py: 10,000 random births with dates that have nothing to do with the chart.
  // They are set so that such dates reach a clear lead in under 10 windows in 100 at every window size (worst: 9.1, two hours either side, four events).
  // The "about" copy in janma.py states the rule in words; change both together.
  var RULE = { events: 4, lead: 3, fit: 0.95 };
  // Per cent of windows in which unrelated dates reach [a clear lead, at least a slight lead]. Keys: window length in minutes. Columns: 2, 3, 4, 5 and 6 events.
  var ODDS = {
    1440: [[0, 0], [0, 2], [0, 7], [2, 15], [3, 22]],
    240: [[0, 30], [0, 41], [9, 49], [6, 55], [4, 58]],
    120: [[0, 46], [0, 56], [8, 62], [5, 66], [3, 69]],
    60: [[0, 51], [0, 60], [8, 65], [5, 67], [3, 70]],
    30: [[0, 51], [0, 58], [7, 64], [4, 66], [2, 69]]
  };
  var last = null;
  S.bind('jf');

  function clock(m, brief) {   // minutes after midnight, as a clock time
    if (m % 1440 === 0) return 'midnight';
    if (m === 720) return 'noon';
    var h = Math.floor(m / 60), mi = m % 60;
    return (h % 12 || 12) + (brief && !mi ? '' : ':' + (mi < 10 ? '0' : '') + mi) + (h < 12 ? ' am' : ' pm');
  }
  function span(a, b) { return clock(a) + ' to ' + clock(b); }
  function list(a, last) { return a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' ' + (last || 'and') + ' ' + a[a.length - 1]; }
  function rising(r) { return S.SIGN[r.sign]; }
  function when(e) { return (e.d ? e.d + ' ' : '') + MONTH[e.m - 1] + ' ' + e.y; }

  // ---- the method
  function cast(b, m) {   // the chart and the dasha table for a birth m minutes after midnight on the birth date
    var bb = { y: b.y, mo: b.mo, d: b.d, h: 0, mi: m, tz: b.tz, lat: b.lat, lon: b.lon }, c = S.chart(bb);
    c.v = S.vimshottari(c.P.Moon.lon, bb); return c;
  }
  function dashaAt(v, t) {   // [main period lord, sub-period lord] running at time t
    for (var i = 0; i < v.list.length; i++) {
      var md = v.list[i];
      if (t >= md.from && t < md.to) { for (var k = 0; k < 8; k++) if (t < md.ads[k].to) break; return [md.lord, md.ads[k].lord]; }
    }
    return null;
  }
  function reasons(c, lord, ev) {   // how this planet is tied to the event in this chart
    var out = [], rules = ev.houses.filter(function (h) { return S.LORD[(c.lag + h - 1) % 12] === lord; }).sort(function (x, y) { return x - y; });
    if (rules.length) out.push('rules the ' + list(rules.map(S.ord)) + (rules.length > 1 ? ' houses' : ' house'));
    if (ev.houses.indexOf(c.P[lord].house) >= 0) out.push('sits in the ' + S.ord(c.P[lord].house) + ' house');
    if (lord === ev.sig) out.push('is the planet traditionally linked with ' + ev.of);
    return out;
  }
  function why(c, lord, ev) {   // the link in words, or '' when there is none
    var r = reasons(c, lord, ev);
    if (!r.length && (lord === 'Rahu' || lord === 'Ketu')) {
      var host = S.LORD[c.P[lord].sign], hr = reasons(c, host, ev);
      if (hr.length) return 'sits in ' + S.SIGN[c.P[lord].sign] + ', and its lord ' + host + ' ' + list(hr);
    }
    return list(r);
  }
  function linked(c, lord, ev) { return why(c, lord, ev) !== ''; }
  function points(c, e) {   // one event against one candidate chart: up to 3 points
    var d = dashaAt(c.v, e.t), ev = EV[e.type];
    if (!d) return { md: '', ad: '', pts: 0 };
    return { md: d[0], ad: d[1], pts: (linked(c, d[1], ev) ? 2 : 0) + (linked(c, d[0], ev) ? 1 : 0) };
  }
  // Every candidate between two clock times (minutes after midnight, the end not included), grouped into runs of one rising sign.
  function scan(b, from, to, evs) {
    var cands = [], runs = [], stars = [], run = null, m, i, c, s;
    for (m = from; m < to; m += STEP) {
      c = cast(b, m); s = 0;
      for (i = 0; i < evs.length; i++) s += points(c, evs[i]).pts;
      cands.push({ m: m, sign: c.lag, nak: c.P.Moon.nak, score: s });
    }
    cands.forEach(function (x, k) {
      if (k && x.nak !== cands[k - 1].nak) stars.push({ at: x.m, from: cands[k - 1].nak, to: x.nak });
      if (!run || run.sign !== x.sign) { run = { sign: x.sign, a: k, b: k, best: 0 }; runs.push(run); }
      run.b = k; if (x.score > run.best) run.best = x.score;
    });
    runs.forEach(function (r, n) {
      r.from = cands[r.a].m; r.to = n + 1 < runs.length ? cands[runs[n + 1].a].m : to; r.parts = []; r.mins = 0;
      for (var k = r.a; k <= r.b; k++) {   // the stretches of this run where its best score holds
        if (cands[k].score !== r.best) continue;
        var p = r.parts[r.parts.length - 1], end = k < r.b ? cands[k + 1].m : r.to;
        if (p && p.to === cands[k].m) { p.to = end; p.b = k; } else r.parts.push({ from: cands[k].m, to: end, a: k, b: k });
      }
      var longest = r.parts[0];
      r.parts.forEach(function (p) { r.mins += p.to - p.from; if (p.to - p.from > longest.to - longest.from) longest = p; });
      r.whole = r.parts.length === 1 && longest.from === r.from && longest.to === r.to;
      r.mid = cands[Math.floor((longest.a + longest.b) / 2)].m;   // a time in the middle of the longest such stretch, used only to explain the score
    });
    var ranked = runs.slice().sort(function (x, y) { return y.best - x.best || y.mins - x.mins || x.from - y.from; });
    return { from: from, to: to, n: evs.length, max: 3 * evs.length, cands: cands, runs: runs, ranked: ranked, stars: stars };
  }

  function grade(lead, best, n) {   // lead = top score minus second score, best = top score, n = number of events
    if (lead < 2) return 'none';
    return n >= RULE.events && lead >= RULE.lead && best >= Math.ceil(RULE.fit * 3 * n - 1e-9) ? 'clear' : 'slight';
  }
  function chance(R, g) {   // how often dates with no tie to the chart reach this grade, for this window size and number of events, to the nearest 5 in 100
    var len = R.to - R.from, w = len <= 45 ? 30 : len <= 90 ? 60 : len <= 180 ? 120 : len <= 480 ? 240 : 1440, p = ODDS[w][Math.min(R.n, 6) - 2][g === 'clear' ? 0 : 1];
    return 'Dates that have nothing to do with the chart reach ' + (g === 'clear' ? 'a clear lead' : 'at least a slight lead') + ' ' + (p < 2.5 ? 'fewer than 3 times in 100' : 'about ' + Math.round(p / 5) * 5 + ' times in 100')
      + ' on a window this size with ' + NUM[R.n] + ' events.';
  }

  // ---- the result
  function shade(f) {   // one hue, light to dark. The two halves leave a gap in the middle so that the label on top always reads clearly.
    var a = f < 0.5 ? [[216, 203, 189], [168, 144, 133], f * 2] : [[133, 90, 91], [83, 43, 45], f * 2 - 1];
    return 'rgb(' + a[0].map(function (v, i) { return Math.round(v + (a[1][i] - v) * a[2]); }).join(',') + ')';
  }
  function bar(R, W) {
    var len = R.to - R.from, rank = R.n >= 2, pc = function (m) { return ((m - R.from) / len * 100).toFixed(3) + '%'; }, g = '', said = [];
    R.runs.forEach(function (r) {
      var w = (r.to - r.from) / len, px = w * W, name = rising(r), f = rank ? r.best / R.max : 0, full = px >= name.length * 7.5 + 12, text = full ? name : px >= 23 ? name.slice(0, 3) : '';
      var tip = name + ' rising, ' + span(r.from, r.to) + (rank ? ': ' + r.best + ' of ' + R.max + ' points' : '');
      said.push(tip);
      g += '<svg x="' + pc(r.from) + '" width="' + (w * 100).toFixed(3) + '%" height="40" overflow="hidden"><g><title>' + tip + '</title><rect class="seg" width="100%" height="100%" style="fill:' + shade(f) + '"/>'
        + (text ? '<text x="50%" y="25" text-anchor="middle" class="' + (f >= 0.5 ? 'lt' : 'dk') + (full ? '' : ' ab') + '">' + text + '</text>' : '') + '</g></svg>';
    });
    if (rank) R.close.forEach(function (r) { r.parts.forEach(function (p) { g += '<rect class="hold" x="' + pc(p.from) + '" y="44" width="' + ((p.to - p.from) / len * 100).toFixed(3) + '%" height="5"/>'; }); });
    var steps = [5, 10, 15, 30, 60, 120, 180, 360, 720], st = steps[steps.length - 1], i, t;
    for (i = 0; i < steps.length; i++) if (W * steps[i] / len >= 76) { st = steps[i]; break; }
    for (t = Math.ceil(R.from / st) * st; t <= R.to; t += st) {
      var at = (t - R.from) / len;
      g += '<line class="tick" x1="' + pc(t) + '" x2="' + pc(t) + '" y1="54" y2="60"/><text class="t" x="' + pc(t) + '" y="76" text-anchor="' + (at < 0.06 ? 'start' : at > 0.94 ? 'end' : 'middle') + '">' + clock(t, true) + '</text>';
    }
    return '<svg class="jf-bar" role="img" aria-label="Rising signs from ' + span(R.from, R.to) + '. ' + said.join('. ') + '.">' + g + '</svg>';
  }
  function draw() { var el = $('jf-barbox'); if (el && last) el.innerHTML = bar(last, el.clientWidth || 320); }
  function best(r) {   // where inside a run its best score holds, in words
    if (r.whole) return 'The same score all through';
    if (r.parts.length > 3) return 'Best in ' + r.parts.length + ' short stretches';
    return 'Best from ' + list(r.parts.map(function (p) { return span(p.from, p.to); }));
  }
  function line(c, e) {   // one event, explained for one candidate chart
    var ev = EV[e.type], p = points(c, e), hs = 'the ' + list(ev.houses.map(S.ord), 'or') + ' house', t = '<strong>' + ev.name + ', ' + when(e) + '.</strong> ';
    if (!p.md) return t + 'This date is outside the periods worked out.';
    var say = function (lord, role, pts) { var w = why(c, lord, ev); return lord + ', ' + role + ', ' + (w ? w + ': ' + pts + (pts > 1 ? ' points' : ' point') : 'has no link with ' + hs + ': no points') + '. '; };
    t += p.md + '–' + p.ad + ' was running. ' + (p.md === p.ad ? say(p.ad, 'lord of both periods', 3) : say(p.ad, 'the sub-period lord', 2) + say(p.md, 'the main period lord', 1));
    if (!e.d) {   // with no day given, see whether the sub-period changed during that month
      var a = dashaAt(c.v, Date.UTC(e.y, e.m - 1, 1)), z = dashaAt(c.v, Date.UTC(e.y, e.m, 0, 23));
      if (a && z && a[1] !== z[1]) t += 'The sub-period changed during this month, so the day would help. ';
    }
    return t + '<span class="small">' + p.pts + ' of 3</span>';
  }
  function render(b, R, evs) {
    var rank = R.n >= 2, runs = R.runs, order = rank ? R.ranked : runs, top = order[0], win = span(R.from, R.to), h, lede, notes = [];
    R.close = rank ? order.filter(function (r) { return r.best >= top.best - 1; }) : [];
    var g = R.grade = rank && runs.length > 1 ? grade(top.best - order[1].best, top.best, R.n) : '';
    var need = R.n ? 'One event is not enough to rank them. Add at least one more.' : 'Add two or more dated events to rank them.';
    var fit = function (r) { return r.best + ' of ' + R.max; };
    if (runs.length === 1) {
      h = rising(top) + ' rising for this whole window';
      lede = 'The rising sign does not change from ' + win + ', so there is nothing to rank. ' + (rank ? 'With ' + rising(top) + ' rising, your events score ' + fit(top) + ' points. ' + best(top) + '.' : need.replace('rank them', 'look inside it'));
    } else if (!rank) {
      h = 'Rising signs in this window';
      lede = runs.length + ' rising signs come up from ' + win + '. ' + need;
    } else if (R.close.length > 1) {
      var names = R.close.map(rising).filter(function (x, i, a) { return a.indexOf(x) === i; });
      h = 'The events do not separate ' + (names.length === 1 ? 'the two ' + names[0] + ' rising windows' : R.close.length > 3 ? R.close.length + ' of the rising signs' : list(names) + ' rising');
      lede = (R.close.length > 3 ? R.close.length + ' rising signs score within one point of the top score, ' + fit(top) + '.'
        : list(R.close.map(rising)) + ' rising score within one point of each other (' + list(R.close.map(function (r) { return r.best; })) + ' of ' + R.max + ').')
        + ' These events do not separate them. More dated events are needed, with the day where you know it.';
    } else if (g === 'slight') {
      var lead = top.best - order[1].best, same = rising(top) === rising(order[1]);
      h = same ? rising(top) + ' rising, ' + span(top.from, top.to) + ', fits a little better than the rest' : rising(top) + ' rising fits a little better than ' + rising(order[1]);
      lede = rising(top) + ' rising scores ' + fit(top) + ' points. The next best, ' + rising(order[1]) + ' rising, scores ' + order[1].best + '. That is a slight lead, and it is not enough to rely on. '
        + (R.n < RULE.events ? 'With fewer than ' + NUM[RULE.events] + ' events no lead counts as clear. ' : lead < RULE.lead ? 'A clear lead needs ' + NUM[RULE.lead] + ' points or more. ' : 'A clear lead also needs the top sign to score in full, or very close to it. ')
        + 'More dated events are needed, with the day where you know it.';
    } else {
      h = 'Best fit: ' + rising(top) + ' rising, ' + span(top.from, top.to);
      lede = rising(top) + ' rising scores ' + fit(top) + ' points. The next best, ' + rising(order[1]) + ' rising, scores ' + order[1].best + '. That is a clear lead with the events you gave. It is a lead, not proof.';
    }
    R.stars.forEach(function (s) {
      notes.push('The Moon moved from ' + S.NAK[s.from] + ' into ' + S.NAK[s.to] + ' at about ' + clock(s.at) + '. The dasha sequence is different on each side of that time: it starts with the '
        + S.DASA[s.from % 9] + ' period before it and with the ' + S.DASA[s.to % 9] + ' period after it.');
    });
    if (R.cut) notes.push('The window is kept inside the date you gave, so it stops at midnight.');
    if (evs.some(function (e) { return !e.d; })) notes.push('Where no day was given, the 15th of the month is used.');
    notes.push('Times are worked out in two-minute steps, so each edge can be a minute or two out.');
    var rows = order.map(function (r) {
      return '<tr' + (R.close.indexOf(r) >= 0 ? ' class="now"' : '') + '><td><strong>' + rising(r) + '</strong></td><td>' + span(r.from, r.to) + (rank ? '<br><span class="small">' + best(r) + '</span>' : '') + '</td>'
        + (rank ? '<td><strong>' + r.best + '</strong> of ' + R.max + ' points</td>' : '') + '</tr>';
    }).join('');
    var c = rank ? cast(b, top.mid) : null, rect = $('jf-rect');
    last = R;
    S.show('jf-out', '<h2>' + h + '</h2><p class="lede" style="margin-top:14px">' + lede + '</p>'
      + '<div id="jf-barbox">' + bar(R, 320) + '</div>'
      + (rank ? '<p class="small" style="margin-top:6px">A darker block is a better fit. The line under a block marks where its best score holds.</p>' : '')
      + '<h3 style="margin-top:40px">' + (rank ? 'The rising signs, ranked' : 'The rising signs, in order of time') + '</h3>'
      + '<div class="tw" style="margin-top:12px"><table><thead><tr><th>Rising sign</th><th>Time range</th>' + (rank ? '<th>Fit</th>' : '') + '</tr></thead><tbody>' + rows + '</tbody></table></div>'
      + (g === 'clear' || g === 'slight' ? '<p class="small" id="jf-chance" style="margin-top:12px;max-width:44em">' + chance(R, g) + '</p>' : '')
      + '<ul class="lines" style="margin-top:24px"><li>' + notes.join('</li><li>') + '</li></ul>'
      + (c ? '<h3 style="margin-top:40px">How ' + rising(top) + ' rising scored</h3><p class="small" style="margin:6px 0 12px;max-width:44em">'
        + (R.close.length > 1 ? 'It is listed first, so it is the one shown here. ' : '') + 'Each event can score 3 points: 2 if the lord of the sub-period is linked with it, and 1 if the lord of the main period is. The periods are read from the middle of its best stretch.</p>'
        + '<ul class="lines"><li>' + evs.map(function (e) { return line(c, e); }).join('</li><li>') + '</li></ul>' : '')
      + '<h3 style="margin-top:40px">How far this can go</h3><p style="margin-top:10px;max-width:44em">Dated events can narrow the rising sign, and sometimes a slice of it. The exact minutes need the divisional charts and a conversation with you. '
      + 'That is what I do in the paid ' + (rect ? '<a href="' + S.esc(rect.getAttribute('href')) + '">birth time rectification reading</a>' : 'birth time rectification reading') + '.</p>');
    draw();
  }

  // ---- the form
  function readEvents(b, errs) {
    var out = [], born = Date.UTC(b.y, b.mo - 1, b.d), now = Date.now() + b.tz * 3600000;
    for (var i = 1; i <= ROWS; i++) {
      var p = 'jf-e' + i, ty = $(p + '-type').value, mo = $(p + '-mon').value, yr = $(p + '-year').value.trim(), dy = $(p + '-day').value.trim();
      if (!ty && !mo && !yr && !dy) continue;
      if (!ty || !mo || !/^\d{4}$/.test(yr)) { errs.push('Event ' + i + ': choose what happened, the month and a four-digit year.'); continue; }
      var y = +yr, m = +mo, d = dy ? +dy : 0;
      if (dy && (!/^\d{1,2}$/.test(dy) || d < 1 || d > new Date(Date.UTC(y, m, 0)).getUTCDate())) { errs.push('Event ' + i + ': that day is not in the month. Leave the day empty if you are not sure of it.'); continue; }
      var t = Date.UTC(y, m - 1, d || 15, 12);
      if (Date.UTC(y, m - 1, d || 28, 23) < born) { errs.push('Event ' + i + ': this is before the date of birth.'); continue; }
      if (Date.UTC(y, m - 1, d || 1) > now) { errs.push('Event ' + i + ': this date has not come yet.'); continue; }
      if (t - born > 100 * 365.25 * S.DAY) { errs.push('Event ' + i + ': this is more than 100 years after the birth.'); continue; }
      out.push({ type: ty, y: y, m: m, d: d, t: Math.max(t, born + S.DAY) });
    }
    return out;
  }
  function mode() { var r = document.querySelector('input[name="jf-know"]:checked'); return r ? r.value : 'rough'; }
  function go() {
    var b = S.read('jf', { time: false, place: true }), err = $('jf-err'), errs = [], from = 0, to = 1440, cut = false, k = mode();
    if (b.err) errs.push(b.err.charAt(0).toUpperCase() + b.err.slice(1));
    else if (Math.abs(b.lat) > 66 || Math.abs(b.lon) > 180) errs.push(Math.abs(b.lat) > 90 || Math.abs(b.lon) > 180 ? 'Check the latitude and longitude.' : 'This far north or south the rising sign cannot be worked out reliably, so this tool stops at 66 degrees.');
    if (k === 'rough') {
      if (!$('jf-time').value) errs.push('Add the rough time of birth, or choose another answer about the time.');
      else { var w = +$('jf-within').value, at = b.err ? 0 : b.h * 60 + b.mi; from = Math.max(0, at - w); to = Math.min(1440, at + w); cut = from !== at - w || to !== at + w; if ((to - from) % STEP) { if (to < 1440) to += 1; else from -= 1; } }   // keep whole two-minute steps
    } else if (k === 'part') { from = +$('jf-slot').value * 240; to = from + 240; }
    var evs = b.err ? [] : readEvents(b, errs);
    if (errs.length) { err.textContent = errs.join(' '); return; }
    err.textContent = '';
    var R = scan(b, from, to, evs); R.cut = cut;
    render(b, R, evs);
  }
  function showMode() { var k = mode(); $('jf-rough').hidden = k !== 'rough'; $('jf-part').hidden = k !== 'part'; $('jf-none').hidden = k !== 'none'; }
  function rowsShown() { return document.querySelectorAll('#jf-events .jf-ev:not([hidden])').length; }
  function showRows(n) {
    var rows = document.querySelectorAll('#jf-events .jf-ev');
    for (var i = 0; i < rows.length; i++) if (i < n) rows[i].hidden = false;
    $('jf-add').hidden = rowsShown() >= ROWS;
  }
  function setEvents(list) {
    for (var i = 1; i <= ROWS; i++) {
      var e = list[i - 1] || ['', '', '', ''], p = 'jf-e' + i;
      $(p + '-type').value = e[0]; $(p + '-mon').value = e[1]; $(p + '-year').value = e[2]; $(p + '-day').value = e[3];
    }
    showRows(Math.max(3, list.length));
  }
  [].forEach.call(document.querySelectorAll('input[name="jf-know"]'), function (r) { r.addEventListener('change', showMode); });
  $('jf-add').addEventListener('click', function () { showRows(rowsShown() + 1); });
  $('jf-form').addEventListener('submit', function (e) { e.preventDefault(); go(); });
  $('jf-example').addEventListener('click', function () {   // an invented person, not a real chart
    $('jf-date').value = '1990-08-14'; $('jf-place').value = 'Pune'; $('jf-list').innerHTML = '';
    $('jf-lat').value = '18.5204'; $('jf-lon').value = '73.8567'; $('jf-tz').value = '5.5';
    $('jf-found').textContent = 'Example: an invented person with invented events, born in Pune, India.';
    document.querySelector('input[name="jf-know"][value="rough"]').checked = true; $('jf-time').value = '07:30'; $('jf-within').value = '120'; showMode();
    setEvents([['job', '3', '2011', ''], ['move', '11', '2015', ''], ['marriage', '2', '2016', '18'], ['child', '4', '2019', '12'], ['rise', '2', '2024', '']]);
    go();
  });
  var timer = 0;
  window.addEventListener('resize', function () { clearTimeout(timer); timer = setTimeout(draw, 150); });
  showMode();
  window.__janma = { scan: scan, cast: cast, points: points, grade: grade, RULE: RULE, ODDS: ODDS, last: function () { return last; } };   // for the site's own tests
})();
