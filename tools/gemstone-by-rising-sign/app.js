/* Gemstones by rising sign: which planets rule the helpful houses for each rising sign, and the stone traditionally linked with each. A guide to the rule, not a prescription. */
(function () {
  'use strict';
  var S = window.SH, $ = S.$;
  var STONE = { Sun: 'Ruby (Manik)', Moon: 'Pearl (Moti)', Mars: 'Red coral (Moonga)', Mercury: 'Emerald (Panna)', Jupiter: 'Yellow sapphire (Pukhraj)', Venus: 'Diamond or white sapphire (Heera)', Saturn: 'Blue sapphire (Neelam)' };
  $('gm-form').addEventListener('submit', function (e) {
    e.preventDefault();
    var l = +$('gm-sign').value, err = $('gm-err');
    if (isNaN(l) || l < 0) { err.textContent = 'Choose your rising sign.'; return; }
    err.textContent = '';
    var own = {}; for (var h = 1; h <= 12; h++) { var p = S.LORD[(l + h - 1) % 12]; (own[p] = own[p] || []).push(h); }
    var rows = ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn'].map(function (p) {
      var hs = own[p], tri = hs.some(function (x) { return x === 1 || x === 5 || x === 9; }), ken = hs.some(function (x) { return x === 4 || x === 7 || x === 10; }), dus = hs.every(function (x) { return x === 3 || x === 6 || x === 8 || x === 12; });
      var v = tri && ken && hs.indexOf(1) < 0 ? ['Yogakaraka: rules an angle and a trine', 2] : tri ? ['Rules a helpful house (' + hs.filter(function (x) { return x === 1 || x === 5 || x === 9; }).map(S.ord).join(' and ') + ')', 2] : dus ? ['Rules only difficult houses', 0] : ['Mixed. Needs the whole chart', 1];
      return { p: p, hs: hs, v: v };
    });
    var cls = ['Usually not suggested', 'Only after a full reading', 'Considered, if the planet is weak in your chart'];
    S.show('gm-out', '<h2>' + S.SIGN[l] + ' rising</h2><p class="lede" style="margin-top:14px">Your rising sign is ruled by ' + S.LORD[l] + '. In the classical rule, stones are considered for the planets that rule the 1st, 5th and 9th houses, and only when that planet is weak in your own chart.</p>'
      + '<div class="tw" style="margin-top:28px"><table><thead><tr><th>Planet</th><th>Stone</th><th>Houses it rules for you</th><th>By the rule</th></tr></thead><tbody>'
      + rows.map(function (r) { return '<tr' + (r.v[1] === 2 ? ' class="now"' : '') + '><td><strong>' + r.p + '</strong></td><td>' + STONE[r.p] + '</td><td>' + r.hs.map(S.ord).join(' and ') + '. ' + r.v[0] + '.</td><td>' + cls[r.v[1]] + '</td></tr>'; }).join('')
      + '<tr><td><strong>Rahu</strong></td><td>Hessonite (Gomed)</td><td>Rules no house of its own.</td><td>' + cls[1] + '</td></tr><tr><td><strong>Ketu</strong></td><td>Cat’s eye (Lehsunia)</td><td>Rules no house of its own.</td><td>' + cls[1] + '</td></tr></tbody></table></div>'
      + '<p class="small" style="margin-top:16px">This table shows the rule for your rising sign. It cannot see where each planet sits in your chart, its strength, or the period you are running, and those decide whether a stone suits you. Gemstones are a traditional practice. They are not medicine, and no result is promised from wearing one.</p>');
  });
})();
