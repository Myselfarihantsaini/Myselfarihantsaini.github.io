/* Moon sign, nakshatra and dasha. */
(function () {
  'use strict';
  var S = window.SH, $ = S.$;
  S.bind('rs');
  $('rs-form').addEventListener('submit', function (e) {
    e.preventDefault();
    var b = S.read('rs', { time: false, place: false }), err = $('rs-err');
    if (b.err) { err.textContent = b.err.charAt(0).toUpperCase() + b.err.slice(1); return; }
    err.textContent = '';
    var c = S.chart(b), m = c.P.Moon, sun = c.P.Sun, notes = [];
    if (!b.timed) {   // without a time, see whether the Moon changes sign or star during that day
      var a = S.chart({ y: b.y, mo: b.mo, d: b.d, h: 0, mi: 0, tz: b.tz }).P.Moon, z = S.chart({ y: b.y, mo: b.mo, d: b.d, h: 23, mi: 59, tz: b.tz }).P.Moon;
      if (a.sign !== z.sign) notes.push('The Moon changed sign on this day, from ' + S.SIGN[a.sign] + ' to ' + S.SIGN[z.sign] + '. Add your birth time to know which is yours.');
      else if (a.nak !== z.nak) notes.push('The Moon changed nakshatra on this day, from ' + S.NAK[a.nak] + ' to ' + S.NAK[z.nak] + '. Add your birth time to know which is yours.');
      notes.push('No birth time was given, so noon is used. The dasha dates below can be off by several months.');
    } else {
      if (S.edge(m.lon, 30, 0.5)) notes.push('Your Moon is within half a degree of a sign change. A few minutes of birth time can move it.');
      else if (S.edge(m.lon, S.NS, 0.5)) notes.push('Your Moon is within half a degree of a nakshatra change. A few minutes of birth time can change the star and the dasha dates.');
    }
    if (b.guessTz) notes.push('No place was chosen, so India time is assumed.');
    var tile = function (k, v, s) { return '<div><p class="tag">' + k + '</p><p class="rz" style="font-size:30px;color:var(--key);margin:6px 0 4px">' + v + '</p><p class="small">' + s + '</p></div>'; };
    var tiles = tile('Moon sign (rashi)', S.SIGN[m.sign], S.deg(m.deg) + '. Ruled by ' + S.LORD[m.sign] + '.') + tile('Birth star (nakshatra)', S.NAK[m.nak], 'Pada ' + m.pada + '. Ruled by ' + m.star + '.')
      + (c.lag !== null && b.timed ? tile('Rising sign (lagna)', S.SIGN[c.lag], S.deg(c.asc % 30) + '. Ruled by ' + S.LORD[c.lag] + '.') : tile('Rising sign (lagna)', 'Needs time and place', 'Add your birth time and choose your birth place.'))
      + tile('Sun sign, Vedic', S.SIGN[sun.sign], S.deg(sun.deg) + '. It is often one sign behind your Western Sun sign.');
    var v = S.vimshottari(m.lon, b), nowT = Date.now() + b.tz * 3600000, cur = null;
    var rows = v.list.map(function (x) { var on = nowT >= x.from && nowT < x.to; if (on) cur = x; return '<tr' + (on ? ' class="now"' : '') + '><td><strong>' + x.lord + '</strong>' + (on ? ' (now)' : '') + '</td><td>' + S.fmt(x.from) + '</td><td>' + S.fmt(x.to) + '</td><td>' + S.YRS[x.lord] + ' years</td></tr>'; }).join('');
    var sub = cur ? '<h3 style="margin-top:36px">Sub-periods of your ' + cur.lord + ' period</h3><div class="tw"><table><thead><tr><th>Sub-period</th><th>From</th><th>To</th></tr></thead><tbody>'
      + cur.ads.map(function (a) { var on = nowT >= a.from && nowT < a.to; return '<tr' + (on ? ' class="now"' : '') + '><td><strong>' + cur.lord + ' – ' + a.lord + '</strong>' + (on ? ' (now)' : '') + '</td><td>' + S.fmt(a.from) + '</td><td>' + S.fmt(a.to) + '</td></tr>'; }).join('') + '</tbody></table></div>' : '';
    S.show('rs-out', '<h2>Your Moon sign and birth star</h2><div class="grid3" style="margin-top:28px">' + tiles + '</div>'
      + (notes.length ? '<ul class="lines" style="margin-top:24px"><li>' + notes.join('</li><li>') + '</li></ul>' : '')
      + '<h3 style="margin-top:44px">Your planetary periods (Vimshottari dasha)</h3><p class="small" style="margin:6px 0 10px">Born in the ' + v.first + ' period, with ' + v.balance.toFixed(1) + ' years of it left at birth.</p>'
      + '<div class="tw"><table><thead><tr><th>Main period</th><th>From</th><th>To</th><th>Length</th></tr></thead><tbody>' + rows + '</tbody></table></div>' + sub
      + '<p class="small" style="margin-top:16px">These dates can be about a week out, and more if the birth time is rough. A period shows which planet is running. What it brings depends on that planet’s house, sign and strength in your own chart, which a reading checks.</p>');
  });
})();
