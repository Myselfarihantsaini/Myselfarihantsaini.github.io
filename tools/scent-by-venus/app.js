/* A light one: scent families by the sign of Venus in the Vedic chart. Sign rulers and elements give the notes; nothing here is a remedy. */
(function () {
  'use strict';
  var S = window.SH, $ = S.$;
  var N = [['Warm spice', 'black pepper, cinnamon, saffron, a little leather', 'Bold and quick to notice. Suits evenings.'], ['Soft floral', 'rose, sandalwood, vanilla, white musk', 'Rich and close to the skin. Made to last all day.'],
    ['Fresh green', 'bergamot, mint, green tea, lavender', 'Light and changeable. Easy to wear twice a day.'], ['White floral', 'jasmine, mogra, coconut, milky sandalwood', 'Soft and familiar, like a house you love.'],
    ['Amber and saffron', 'kesar, amber, honey, frankincense', 'Warm and generous. It fills a room.'], ['Clean herbal', 'vetiver (khus), neroli, basil, fresh linen', 'Neat and quiet. Suits daytime and work.'],
    ['Rose and powder', 'rose, iris, peony, soft musk', 'Balanced and polished. Dressed without effort.'], ['Dark and resinous', 'oud, patchouli, incense, black rose', 'Deep and private. A little goes far.'],
    ['Sacred woods', 'saffron, champa, cedar, frankincense', 'Open and bright, with the warmth of a temple.'], ['Dry woods', 'vetiver, cedar, leather, tobacco', 'Plain and well made. It grows on you.'],
    ['Cool and airy', 'ozone, violet leaf, juniper, white tea', 'Clean and a little unusual. Not what others wear.'], ['Water and lotus', 'lotus, jasmine, sea salt, sandalwood', 'Soft at the edges. Dreamy and kind.']];
  // Largest differences from Swiss Ephemeris are 0.026 (Venus) and 0.041 (Moon) degrees. Inside these margins both signs are shown.
  var MARGIN = { Venus: 0.03, Moon: 0.05 }, HOUR = 3600000, picked = null;
  S.bind('sc');

  // The chosen place counts only while the town and the position stay as they were chosen.
  function drop(msg) {
    if (!picked) return;
    picked = null; $('sc-lat').value = ''; $('sc-lon').value = ''; $('sc-tz').value = '';
    if (msg) $('sc-found').textContent = msg;
  }
  $('sc-list').addEventListener('click', function (e) { var t = e.target; if (t && t.tagName === 'BUTTON') picked = { label: t.textContent }; });
  $('sc-place').addEventListener('input', function () { $('sc-list').innerHTML = ''; if (picked) drop('The town was changed. Press Find and choose it again.'); else $('sc-found').textContent = ''; });
  $('sc-find').addEventListener('click', function () { drop(); });
  $('sc-place').addEventListener('keydown', function (e) { if (e.key === 'Enter') drop(); });
  ['sc-lat', 'sc-lon'].forEach(function (id) { $(id).addEventListener('input', function () { if (picked) { picked = null; $('sc-found').textContent = 'Using the position you typed. Add the hours ahead of UTC too.'; } }); });

  function two(n) { return (n < 10 ? '0' : '') + n; }
  function utc(o) { var m = Math.round(Math.abs(o) * 60); return 'UTC' + (o < 0 ? '−' : '+') + Math.floor(m / 60) + ':' + two(m % 60); }
  // Hours ahead of UTC at a moment (ms, UTC). S.read looks the zone up as if the form's clock were UTC, so the moment is put in the form for an instant.
  function offsetAt(ms) {
    var d = $('sc-date'), t = $('sc-time'), dv = d.value, tv = t.value, iso = new Date(ms).toISOString();
    try { d.value = iso.slice(0, 10); t.value = iso.slice(11, 16); return S.read('sc', {}).tz; } finally { d.value = dv; t.value = tv; }
  }
  // Offsets that fit a local clock time: one as a rule, two in the hour that repeats when summer time ends.
  function offsets(local) {
    var a = offsetAt(local - 26 * HOUR), z = offsetAt(local + 26 * HOUR), all = a === z ? [a] : [a, z];
    var ok = all.filter(function (o) { return Math.abs(offsetAt(local - o * HOUR) - o) < 1e-6; });
    return ok.length ? ok : all;
  }
  // Every sign the planet can have been in between two moments
  function signs(p, from, to) {
    var out = [], n = Math.max(1, Math.ceil((to - from) / HOUR));
    for (var i = 0; i <= n; i++) {
      var l = S.sky((from + (to - from) * i / n) / S.DAY + 2440587.5).L[p];
      [l, l - MARGIN[p], l + MARGIN[p]].forEach(function (x) { var s = Math.floor(norm360(x) / 30); if (out.indexOf(s) < 0) out.push(s); });
    }
    return out.sort(function (a, b) { return (b - a + 12) % 12 < 6 ? -1 : 1; });
  }
  function or(list) { return list.length < 2 ? list[0] : list.slice(0, -1).join(', ') + ' or ' + list[list.length - 1]; }
  function names(list) { return or(list.map(function (s) { return S.SIGN[s]; })); }

  $('sc-form').addEventListener('submit', function (e) {
    e.preventDefault();
    var err = $('sc-err'), fail = function (t) { err.textContent = t; }, b = S.read('sc', { time: false, place: false });
    if (b.err) return fail(b.err.charAt(0).toUpperCase() + b.err.slice(1));
    if (b.y < 1900 || b.y > 2050) return fail('Enter a year between 1900 and 2050.');
    var tz = $('sc-tz').value.trim(), pos = $('sc-lat').value.trim() || $('sc-lon').value.trim();
    if (tz && (!/^[+-]?\d{1,2}(\.\d+)?$/.test(tz) || +tz < -12 || +tz > 14)) return fail('Write the hours ahead of UTC as a number from -12 to 14, for example 5.5 for India or -5 for New York in winter.');
    if (!tz && (pos && !picked || picked && b.guessTz)) return fail('Add the hours ahead of UTC for the birth place (India is 5.5).');
    err.textContent = '';

    var placed = !!(tz || picked), day = Date.UTC(b.y, b.mo - 1, b.d), t0 = day + (b.timed ? b.h * HOUR + b.mi * 60000 : 0), t1 = b.timed ? t0 : day + S.DAY - 60000;
    var o0 = placed ? offsets(t0) : [-12, 14], o1 = placed ? (b.timed ? o0 : offsets(t1)) : o0;
    var from = t0 - Math.max.apply(null, o0) * HOUR, to = t1 - Math.min.apply(null, o1) * HOUR, exact = from === to;
    var V = signs('Venus', from, to), M = signs('Moon', from, to);
    var need = [b.timed ? '' : 'your time of birth', placed ? '' : 'your place of birth'].filter(Boolean).join(' and ');

    var zone = o0.concat(o1).filter(function (o, i, a) { return a.indexOf(o) === i; }).map(utc).join(' and ');
    var used = '<p class="small" style="margin-top:24px">Worked out for ' + S.fmt(day) + ', ' + (b.timed ? two(b.h) + ':' + two(b.mi) : 'any time from 0:00 to 23:59') + ', '
      + (placed ? (picked ? S.esc(picked.label) : 'the time zone you entered') + ' (' + zone + ').' : 'any place on earth (UTC−12 to UTC+14).')
      + (!placed && $('sc-place').value.trim() ? ' The town you typed was not chosen from the list, so it was not used. Press Find and choose it.' : '') + '</p>';

    // What makes the answer certain, or what is needed to decide
    var why = function (p, list) {
      if (list.length > 1) return need ? 'Your ' + p + ' can be in ' + names(list) + '. Add ' + need + ' to know which is yours.'
        : exact ? 'Your ' + p + ' is right on the line between ' + names(list).replace(' or ', ' and ') + ', too close for this tool to decide.'
          : 'The clocks changed at this hour, so the time fits two moments, and your ' + p + ' can be in ' + names(list) + '.';
      return need ? 'Your ' + p + ' is in ' + S.SIGN[list[0]] + ' for every ' + (b.timed ? 'place' : placed ? 'time on that day' : 'time and place on that date') + ', so this sign is certain.' : '';
    };
    var small = function (t) { return t ? '<p class="small" style="margin-top:14px">' + t + '</p>' : ''; };
    var notes = function (s) { return '<p class="rz" style="font-size:26px;color:var(--key);margin-top:8px;line-height:1.3">' + N[s][1] + '</p>'; };
    var left = V.length === 1 ? '<p class="tag">Notes to look for</p>' + notes(V[0])
      : V.map(function (s, i) { return '<p class="tag"' + (i ? ' style="margin-top:24px"' : '') + '>If Venus is in ' + S.SIGN[s] + ': ' + N[s][0].toLowerCase() + '</p>' + notes(s) + '<p style="margin-top:8px">' + N[s][2] + '</p>'; }).join('');
    var home = M.length === 1 ? '<p>Your Moon is in ' + S.SIGN[M[0]] + '. For comfort, people with this Moon often reach for ' + N[M[0]][0].toLowerCase() + ': ' + N[M[0]][1] + '.</p>'
      : '<p>For comfort, people often reach for:</p>' + M.map(function (s) { return '<p><strong>Moon in ' + S.SIGN[s] + ':</strong> ' + N[s][0].toLowerCase() + ': ' + N[s][1] + '.</p>'; }).join('');
    var v = S.place(S.sky(from / S.DAY + 2440587.5).L.Venus);
    var at = V.length === 1 ? 'Venus is ' + (exact ? 'at ' + S.deg(v.deg) + ' ' : 'in ') + S.SIGN[V[0]] + ' in the Vedic zodiac, ruled by ' + S.LORD[V[0]] + '. ' : '';
    S.show('sc-out', '<h2>Venus in ' + names(V) + ': ' + or(V.map(function (s) { return N[s][0].toLowerCase(); })) + '</h2>' + (V.length === 1 ? '<p class="lede" style="margin-top:14px">' + N[V[0]][2] + '</p>' : '')
      + '<div class="grid2" style="margin-top:32px"><div>' + left + small(why('Venus', V)) + '</div>'
      + '<div class="stack"><p class="tag">For days at home</p>' + home + small(why('Moon', M))
      + '<p class="small">' + at + 'In Western astrology your Venus sign may be the next one along.</p></div></div>' + used
      + '<p class="small" style="margin-top:24px">This is a playful guide from the sign of Venus and its ruling planet. It is taste, not a remedy, and nothing is promised from wearing a scent.</p>');
  });
})();
