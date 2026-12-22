/* Kundli matching: the eight-fold guna count (Ashtakoot, 36 points) from the two Moons, and where Mars sits in each chart. */
(function () {
  'use strict';
  var S = window.SH, $ = S.$;
  S.bind('ma'); S.bind('mb');
  var VARNA = [3, 2, 1, 4, 3, 2, 1, 4, 3, 2, 1, 4], VNAME = { 4: 'water sign', 3: 'fire sign', 2: 'earth sign', 1: 'air sign' };
  var VGROUP = ['four-footed', 'human', 'water', 'wild', 'insect'];
  function vashya(p) { var s = p.sign; if (s === 8) return p.deg < 15 ? 1 : 0; if (s === 9) return p.deg < 15 ? 0 : 2; return [0, 0, 1, 2, 3, 1, 1, 4, 0, 0, 1, 2][s]; }
  var VASHYA = [[2, 1, 1, 0.5, 1], [1, 2, 0.5, 0, 1], [1, 0.5, 2, 1, 1], [0, 0, 0, 2, 0], [1, 1, 1, 0, 2]];   // [bride][groom]
  var YONI_OF = [0, 1, 2, 3, 3, 4, 5, 2, 5, 6, 6, 7, 8, 9, 8, 9, 10, 10, 4, 11, 12, 11, 13, 0, 13, 7, 1];
  var YNAME = ['horse', 'elephant', 'sheep', 'serpent', 'dog', 'cat', 'rat', 'cow', 'buffalo', 'tiger', 'deer', 'monkey', 'mongoose', 'lion'];
  var YONI = [[4, 2, 2, 3, 2, 2, 2, 1, 0, 1, 3, 3, 2, 1], [2, 4, 3, 3, 2, 2, 2, 2, 3, 1, 2, 3, 2, 0], [2, 3, 4, 2, 1, 2, 1, 3, 3, 1, 2, 0, 3, 1], [3, 3, 2, 4, 2, 1, 1, 1, 1, 2, 2, 2, 0, 2], [2, 2, 1, 2, 4, 2, 1, 2, 2, 1, 0, 2, 1, 1],
    [2, 2, 2, 1, 2, 4, 0, 2, 2, 1, 3, 3, 2, 1], [2, 2, 1, 1, 1, 0, 4, 2, 2, 2, 2, 2, 1, 2], [1, 2, 3, 1, 2, 2, 2, 4, 3, 0, 3, 2, 2, 1], [0, 3, 3, 1, 2, 2, 2, 3, 4, 1, 2, 2, 2, 1], [1, 1, 1, 2, 1, 1, 2, 0, 1, 4, 1, 1, 2, 1],
    [3, 2, 2, 2, 0, 3, 2, 3, 2, 1, 4, 2, 2, 1], [3, 3, 0, 2, 2, 3, 2, 2, 2, 1, 2, 4, 3, 2], [2, 2, 3, 0, 1, 2, 1, 2, 2, 2, 2, 3, 4, 2], [1, 0, 1, 2, 1, 1, 2, 1, 1, 1, 1, 2, 2, 4]];
  var FR = { Sun: ['Moon', 'Mars', 'Jupiter'], Moon: ['Sun', 'Mercury'], Mars: ['Sun', 'Moon', 'Jupiter'], Mercury: ['Sun', 'Venus'], Jupiter: ['Sun', 'Moon', 'Mars'], Venus: ['Mercury', 'Saturn'], Saturn: ['Mercury', 'Venus'] };
  var EN = { Sun: ['Venus', 'Saturn'], Moon: [], Mars: ['Mercury'], Mercury: ['Moon'], Jupiter: ['Mercury', 'Venus'], Venus: ['Sun', 'Moon'], Saturn: ['Sun', 'Moon', 'Mars'] };
  function rel(a, b) { return FR[a].indexOf(b) >= 0 ? 'F' : EN[a].indexOf(b) >= 0 ? 'E' : 'N'; }
  function maitri(a, b) { if (a === b) return 5; var k = [rel(a, b), rel(b, a)].sort().join(''); return { FF: 5, FN: 4, NN: 3, EF: 1, EN: 0.5, EE: 0 }[k]; }
  var GANA_OF = [0, 1, 2, 1, 0, 1, 0, 0, 2, 2, 1, 1, 0, 2, 0, 2, 0, 2, 2, 1, 1, 0, 2, 2, 1, 1, 0], GNAME = ['Deva', 'Manushya', 'Rakshasa'];
  var GANA = [[6, 5, 1], [6, 6, 0], [0, 0, 6]];   // [bride][groom]
  var NADI_OF = [0, 1, 2, 2, 1, 0, 0, 1, 2, 2, 1, 0, 0, 1, 2, 2, 1, 0, 0, 1, 2, 2, 1, 0, 0, 1, 2], NNAME = ['Aadi', 'Madhya', 'Antya'];
  function score(g, b) {   // g = groom's Moon, b = bride's Moon
    var c1 = ((g.nak - b.nak + 27) % 27) + 1, c2 = ((b.nak - g.nak + 27) % 27) + 1, bad = function (c) { var r = c % 9; return r === 3 || r === 5 || r === 7; };
    var d = ((g.sign - b.sign + 12) % 12) + 1, yg = YONI_OF[g.nak], yb = YONI_OF[b.nak], vg = vashya(g), vb = vashya(b);
    return [
      ['Varna', 'Outlook and temperament', VARNA[g.sign] >= VARNA[b.sign] ? 1 : 0, 1, VNAME[VARNA[g.sign]] + ' and ' + VNAME[VARNA[b.sign]]],
      ['Vashya', 'Pull between the two', VASHYA[vb][vg], 2, VGROUP[vg] + ' and ' + VGROUP[vb] + ' signs'],
      ['Tara', 'The birth stars, counted from each other', (bad(c1) ? 0 : 1.5) + (bad(c2) ? 0 : 1.5), 3, 'counts of ' + c2 + ' and ' + c1],
      ['Yoni', 'Physical nature', YONI[yb][yg], 4, YNAME[yg] + ' and ' + YNAME[yb]],
      ['Graha maitri', 'Friendship of the Moon-sign lords', maitri(S.LORD[g.sign], S.LORD[b.sign]), 5, S.LORD[g.sign] + ' and ' + S.LORD[b.sign]],
      ['Gana', 'Nature', GANA[GANA_OF[b.nak]][GANA_OF[g.nak]], 6, GNAME[GANA_OF[g.nak]] + ' and ' + GNAME[GANA_OF[b.nak]]],
      ['Bhakoot', 'The two Moon signs, counted from each other', [2, 12, 5, 9, 6, 8].indexOf(d) >= 0 ? 0 : 7, 7, 'signs ' + d + ' and ' + (14 - d > 12 ? 1 : 14 - d) + ' apart'],
      ['Nadi', 'Constitution', NADI_OF[g.nak] === NADI_OF[b.nak] ? 0 : 8, 8, NNAME[NADI_OF[g.nak]] + ' and ' + NNAME[NADI_OF[b.nak]]]];
  }
  window.__gunaScore = function (gn, gs, bn, bs) { return score({ nak: gn, sign: gs, deg: 5 }, { nak: bn, sign: bs, deg: 5 }).reduce(function (t, r) { return t + r[2]; }, 0); };
  function mars(c, who) {
    var H = [1, 2, 4, 7, 8, 12], out = [];
    if (c.lag !== null) out.push('from the rising sign, Mars is in the ' + S.ord(c.P.Mars.house) + ' house');
    var hm = ((c.P.Mars.sign - c.P.Moon.sign + 12) % 12) + 1; out.push('from the Moon, in the ' + S.ord(hm));
    var yes = (c.lag !== null && H.indexOf(c.P.Mars.house) >= 0) || H.indexOf(hm) >= 0;
    return '<li><strong>' + who + ':</strong> ' + out.join('; ') + '. ' + (yes ? 'By the common rule (houses 1, 2, 4, 7, 8 and 12) this counts as Manglik. Classical texts list several cancellations, so it is read with the whole chart.' : 'By the common rule this is not Manglik.') + '</li>';
  }
  $('m-form').addEventListener('submit', function (e) {
    e.preventDefault();
    var a = S.read('ma', { time: true, place: true }, 'Groom'), b = S.read('mb', { time: true, place: true }, 'Bride'), err = $('m-err');
    if (a.err || b.err) { err.textContent = [a.err, b.err].filter(Boolean).join(' '); return; }
    err.textContent = '';
    var ca = S.chart(a), cb = S.chart(b), g = ca.P.Moon, br = cb.P.Moon, rows = score(g, br), total = rows.reduce(function (t, r) { return t + r[2]; }, 0), flags = [];
    if (rows[7][2] === 0) flags.push('<strong>Nadi scores 0.</strong> Both Moons fall in the same nadi (' + NNAME[NADI_OF[g.nak]] + '). The texts give exceptions, for example when the two share a Moon sign but not a star, so it is checked in the full charts.');
    if (rows[6][2] === 0) flags.push('<strong>Bhakoot scores 0.</strong> The Moon signs fall in a 2/12, 5/9 or 6/8 pattern. The texts cancel it when the two sign lords are the same planet or friends.');
    if (S.edge(g.lon, S.NS, 0.5) || S.edge(br.lon, S.NS, 0.5)) flags.push('One Moon is within half a degree of a star change. A few minutes of birth time can change this score.');
    var who = function (n, c) { var m = c.P.Moon; return '<div><p class="tag">' + n + '</p><p style="margin-top:6px"><strong>' + S.SIGN[m.sign] + '</strong> Moon, ' + S.deg(m.deg) + '<br>' + S.NAK[m.nak] + ', pada ' + m.pada + (c.lag !== null ? '<br>Rising sign ' + S.SIGN[c.lag] : '') + '</p></div>'; };
    S.show('m-out', '<h2>Guna count: ' + total + ' out of 36</h2><p class="lede" style="margin-top:14px">' + (total >= 18 ? 'This is above the traditional pass mark of 18.' : 'This is below the traditional pass mark of 18.') + ' The count compares only the two Moons, so read the note below it before you decide anything.</p>'
      + '<div class="grid2" style="margin-top:28px">' + who('Groom', ca) + who('Bride', cb) + '</div>'
      + '<div class="tw" style="margin-top:28px"><table><thead><tr><th>Koota</th><th>What it compares</th><th>This pair</th><th>Score</th></tr></thead><tbody>'
      + rows.map(function (r) { return '<tr><td><strong>' + r[0] + '</strong></td><td>' + r[1] + '</td><td>' + r[4] + '</td><td><strong>' + r[2] + '</strong> of ' + r[3] + '</td></tr>'; }).join('')
      + '<tr class="now"><td><strong>Total</strong></td><td></td><td></td><td><strong>' + total + '</strong> of 36</td></tr></tbody></table></div>'
      + (flags.length ? '<ul class="lines" style="margin-top:24px"><li>' + flags.join('</li><li>') + '</li></ul>' : '')
      + '<h3 style="margin-top:40px">Mars in the two charts</h3><ul class="lines" style="margin-top:12px">' + mars(ca, 'Groom') + mars(cb, 'Bride') + '</ul>'
      + '<h3 style="margin-top:40px">What the count leaves out</h3><p style="margin-top:10px;max-width:44em">It does not look at the 7th house, Venus, Jupiter, the marriage chart (D9), or the periods the two of you are running. Couples with 30 points separate and couples with 14 stay married. A matching reading compares the two full charts.</p>');
  });
})();
