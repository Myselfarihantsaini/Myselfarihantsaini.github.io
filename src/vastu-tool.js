/* Astro-vastu directions. Works out a sidereal chart in the browser (engine.js) and places each planet in the part of the home that its house maps to. Nothing is stored. */
(function () {
  'use strict';
  var SIGN = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces'];
  var LORD = ['Mars', 'Venus', 'Mercury', 'Moon', 'Sun', 'Mercury', 'Venus', 'Mars', 'Jupiter', 'Saturn', 'Saturn', 'Jupiter'];
  var ORDER = ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Rahu', 'Ketu'];
  // House to part of the home, as used in astro-vastu. Cell = place on a 3 by 3 plan with north at the top.
  var HOUSE = { 1: ['East', 'E'], 2: ['North-west', 'NW'], 3: ['South', 'S'], 4: ['North-east', 'NE'], 5: ['East, towards the north-east', 'E'], 6: ['North', 'N'], 7: ['South-west', 'SW'],
    8: ['South, towards the south-west', 'S'], 9: ['Centre', 'C'], 10: ['West', 'W'], 11: ['West', 'W'], 12: ['South-east', 'SE'] };
  var ZONE = { N: 'money and new opportunities', NE: 'clarity and prayer', E: 'social connections', SE: 'cash flow; the fire corner', S: 'rest and recognition', SW: 'skills and relationships',
    W: 'gains and profit', NW: 'support and banking', C: 'open space, kept light and uncluttered' };
  var FINE = { 5: 'recreation and enjoyment', 8: 'spending and letting go' };
  var GRID = ['NW', 'N', 'NE', 'W', 'C', 'E', 'SW', 'S', 'SE'];
  var NAME = { NW: 'North-west', N: 'North', NE: 'North-east', W: 'West', C: 'Centre', E: 'East', SW: 'South-west', S: 'South', SE: 'South-east' };
  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function ord(n) { return n + (n === 1 ? 'st' : n === 2 ? 'nd' : n === 3 ? 'rd' : 'th'); }
  function deg(x) { var d = Math.floor(x), m = Math.floor((x - d) * 60); return d + '°' + (m < 10 ? '0' : '') + m + "'"; }

  function chart(y, mo, d, hour, tz, lat, lon) {
    var JD = julianDay(y, mo, d, hour - tz), T = (JD - 2451545.0) / 36525, ay = lahiri(JD);
    var sid = function (x) { return norm360(x - ay); };
    var L = { Sun: sid(sunLong(T)), Moon: sid(moonLong(T)), Mars: sid(planetLong('Mars', T)), Mercury: sid(planetLong('Mercury', T)), Jupiter: sid(planetLong('Jupiter', T)), Venus: sid(planetLong('Venus', T)), Saturn: sid(planetLong('Saturn', T)) };
    L.Rahu = sid(meanNode(T)); L.Ketu = norm360(L.Rahu + 180);
    var asc = sid(ascendant(JD, T, lat, lon)), lag = Math.floor(asc / 30), P = {};
    ORDER.forEach(function (p) { var s = Math.floor(L[p] / 30); P[p] = { lon: L[p], sign: s, deg: L[p] - s * 30, house: ((s - lag + 12) % 12) + 1 }; });
    return { asc: asc, lag: lag, P: P };
  }
  window.__avChart = chart;

  function offsetFor(zone, y, mo, d, h, mi) {   // hours east of UTC in that zone at that local time
    try {
      var t = Date.UTC(y, mo - 1, d, h, mi), f = new Intl.DateTimeFormat('en-US', { timeZone: zone, hourCycle: 'h23', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric' });
      var q = {}; f.formatToParts(new Date(t)).forEach(function (x) { q[x.type] = +x.value; });
      return (Date.UTC(q.year, q.month - 1, q.day, q.hour, q.minute) - t) / 3600000;
    } catch (e) { return null; }
  }

  var place = null;
  function setPlace(p) {
    place = p; $('av-lat').value = p.lat.toFixed(4); $('av-lon').value = p.lon.toFixed(4);
    $('av-found').textContent = 'Using ' + p.label + '.'; $('av-list').innerHTML = '';
  }
  function search() {
    var q = $('av-place').value.trim(), st = $('av-found');
    if (q.length < 2) { st.textContent = 'Type a town or city first.'; return; }
    st.textContent = 'Looking up the place…'; $('av-list').innerHTML = '';
    fetch('https://geocoding-api.open-meteo.com/v1/search?count=6&language=en&format=json&name=' + encodeURIComponent(q.split(',')[0].trim() || q)).then(function (r) { return r.json(); }).then(function (j) {
      var res = (j && j.results) || [];
      if (!res.length) { st.textContent = 'No place found by that name. Try the nearest city, or enter the position yourself below.'; return; }
      st.textContent = 'Choose your place:';
      res.forEach(function (r) {
        var b = document.createElement('button'); b.type = 'button'; b.className = 'mini';
        var label = [r.name, r.admin1, r.country].filter(Boolean).join(', '); b.textContent = label;
        b.addEventListener('click', function () { setPlace({ lat: r.latitude, lon: r.longitude, zone: r.timezone, label: label }); });
        $('av-list').appendChild(b);
      });
    }).catch(function () { st.textContent = 'The place search is not reachable just now. Enter the position yourself below.'; });
  }

  function run(e) {
    e.preventDefault();
    var err = $('av-err'), d = $('av-date').value.split('-'), t = $('av-time').value.split(':');
    var lat = parseFloat($('av-lat').value), lon = parseFloat($('av-lon').value), tz = parseFloat($('av-tz').value), need = [];
    if (d.length !== 3) need.push('date of birth');
    if (t.length < 2) need.push('time of birth');
    if (isNaN(lat) || isNaN(lon)) need.push('place of birth');
    if (need.length) { err.textContent = 'Still needed: ' + need.join(', ') + '.'; return; }
    var y = +d[0], mo = +d[1], da = +d[2], h = +t[0], mi = +t[1];
    if (isNaN(tz)) { tz = place && place.zone ? offsetFor(place.zone, y, mo, da, h, mi) : null; }
    if (tz === null || isNaN(tz)) { err.textContent = 'Add the time difference from UTC for the birth place (India is 5.5).'; return; }
    err.textContent = '';
    var c = chart(y, mo, da, h + mi / 60, tz, lat, lon), ruler = LORD[c.lag], rp = c.P[ruler], mp = c.P.Moon;
    var edge = function (x) { return x % 30 < 1 || x % 30 > 29; }, near = [];
    if (edge(c.asc)) near.push('the rising sign');
    ORDER.forEach(function (p) { if (edge(c.P[p].lon)) near.push(p); });
    var cells = {}; GRID.forEach(function (g) { cells[g] = []; });
    for (var hs = 1; hs <= 12; hs++) {
      var who = ORDER.filter(function (p) { return c.P[p].house === hs; });
      cells[HOUSE[hs][1]].push('<span class="h">' + ord(hs) + ' house</span>' + (who.length ? '<strong>' + who.join(', ') + '</strong>' : ''));
    }
    var plan = GRID.map(function (g) { return '<div class="cell' + (g === 'C' ? ' mid' : '') + (g === HOUSE[rp.house][1] ? ' on' : '') + '"><span class="d">' + NAME[g] + '</span>' + cells[g].join('') + '</div>'; }).join('');
    var rows = ORDER.map(function (p) {
      var x = c.P[p], z = HOUSE[x.house];
      return '<tr><td><strong>' + p + '</strong></td><td>' + SIGN[x.sign] + ' ' + deg(x.deg) + '</td><td>' + ord(x.house) + '</td><td>' + z[0] + '</td><td>' + (FINE[x.house] || ZONE[z[1]]) + '</td></tr>';
    }).join('');
    $('av-out').innerHTML = '<h2>Your chart on your floor plan</h2>'
      + '<p class="lede" style="margin-top:14px">Rising sign <strong>' + SIGN[c.lag] + '</strong> ' + deg(c.asc % 30) + '. Your chart’s ruler is <strong>' + ruler + '</strong>, in your ' + ord(rp.house) + ' house: the <strong>' + HOUSE[rp.house][0].toLowerCase() + '</strong> of your home.</p>'
      + '<div class="grid2" style="margin-top:36px"><div><p class="small" style="text-align:center;margin-bottom:6px">North</p><div class="plan" role="img" aria-label="Plan of a home with north at the top, showing which houses and planets fall in each direction">' + plan + '</div><p class="small" style="margin-top:10px">Stand at the centre of your home with a compass. The darker square is your chart ruler’s part of the home.</p></div>'
      + '<div class="stack"><h3>Where to start</h3><ul class="lines"><li><strong>' + HOUSE[rp.house][0] + '</strong>: your chart ruler, ' + ruler + ', sits here. Keep this part of the home clean, lit and in daily use.</li>'
      + '<li><strong>' + HOUSE[mp.house][0] + '</strong>: your Moon is here, in the ' + ord(mp.house) + ' house. Damp, leaks and clutter in this part are worth fixing first.</li>'
      + '<li><strong>North-east</strong>: the 4th house, the home itself. Traditionally kept light, open and free of heavy storage.</li></ul>'
      + (near.length ? '<p class="small">Close to a sign change: ' + near.join(', ') + '. A few minutes of birth time can move it, so have the exact chart checked before you rely on that row.</p>' : '') + '</div></div>'
      + '<div class="tw" style="margin-top:36px"><table><thead><tr><th>Planet</th><th>Sign</th><th>House</th><th>Part of your home</th><th>That part is linked with</th></tr></thead><tbody>' + rows + '</tbody></table></div>'
      + '<p class="small" style="margin-top:16px">Astro-vastu is a traditional practice. This page places your planets by direction; it does not judge whether a planet is strong or weak for you, and nothing is promised from a change at home. Start by clearing clutter, and do not rebuild on the strength of a tool.</p>';
    $('av-out').hidden = false; $('av-out').scrollIntoView({ block: 'start' });
  }
  if ($('av-form')) {
    $('av-form').addEventListener('submit', run);
    $('av-find').addEventListener('click', search);
    $('av-place').addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); search(); } });
  }
})();
