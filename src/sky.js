/* Home page: the sky right now, and where today's planets fall for a chosen rising sign. */
(function () {
  'use strict';
  var box = document.getElementById('sky'); if (!box || !window.SH) return;
  var S = window.SH, AB = { Sun: 'Su', Moon: 'Mo', Mars: 'Ma', Mercury: 'Me', Jupiter: 'Ju', Venus: 'Ve', Saturn: 'Sa', Rahu: 'Ra', Ketu: 'Ke' };
  var HOUSE = JSON.parse(box.getAttribute('data-house')), JD = S.now(), a = S.sky(JD).L, b = S.sky(JD + 1).L, P = {};
  S.ORDER.forEach(function (p) { P[p] = S.place(a[p]); P[p].retro = ['Sun', 'Moon', 'Rahu', 'Ketu'].indexOf(p) < 0 && ((b[p] - a[p] + 540) % 360) - 180 < 0; });
  var line = function (p) { return '<strong>' + p + '</strong> in ' + S.SIGN[P[p].sign] + (P[p].retro ? ', retrograde' : ''); };
  document.getElementById('sky-now').innerHTML = 'The Moon is in <strong>' + S.SIGN[P.Moon.sign] + '</strong>, in the star ' + S.NAK[P.Moon.nak] + '. ' + line('Sun') + '. ' + line('Jupiter') + '. ' + line('Saturn') + '.';
  var sel = document.getElementById('sky-sign'), out = document.getElementById('sky-you');
  function draw(l) {
    Array.prototype.forEach.call(box.querySelectorAll('.kundli g'), function (g) {
      var h = +g.getAttribute('data-h'), sign = (l + h - 1) % 12, who = S.ORDER.filter(function (p) { return P[p].sign === sign; }).map(function (p) { return AB[p]; });
      g.querySelector('.n').textContent = who.join(' '); g.querySelector('.l').textContent = S.SIGN[sign].slice(0, 3);
      g.setAttribute('class', who.indexOf('Mo') >= 0 ? 'main' : who.length ? 'on' : '');
    });
    var hh = function (p) { return ((P[p].sign - l + 12) % 12) + 1; }, say = function (p) { var h = hh(p); return '<li><strong>' + p + '</strong> is in your ' + S.ord(h) + ' house: ' + HOUSE[h].toLowerCase() + '.</li>'; };
    out.innerHTML = '<p><strong>For ' + S.SIGN[l] + ' rising, today:</strong></p><ul class="lines" style="margin-top:10px">' + say('Moon') + say('Sun') + say('Jupiter') + say('Saturn') + '</ul><p class="small" style="margin-top:12px">The Moon changes house about every two and a half days. The darker house is where it is now.</p>';
  }
  var saved = null; try { saved = localStorage.getItem('sh-rising'); } catch (e) {}
  if (saved !== null && saved !== '' && +saved >= 0 && +saved < 12) sel.value = saved;
  draw(sel.value === '' ? P.Moon.sign : +sel.value);
  if (sel.value === '') out.innerHTML = '<p>Choose your rising sign to see where today’s planets fall in your own chart.</p><p class="small" style="margin-top:10px">Until then the chart is drawn from the Moon’s sign.</p>';
  sel.addEventListener('change', function () { if (sel.value === '') return; try { localStorage.setItem('sh-rising', sel.value); } catch (e) {} draw(+sel.value); });
})();
