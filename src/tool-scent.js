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
  $('sc-form').addEventListener('submit', function (e) {
    e.preventDefault();
    var b = S.read('sc', { time: false, place: false }), err = $('sc-err');
    if (b.err) { err.textContent = b.err.charAt(0).toUpperCase() + b.err.slice(1); return; }
    err.textContent = '';
    var c = S.chart(b), v = c.P.Venus, m = c.P.Moon, n = N[v.sign], n2 = N[m.sign];
    var near = S.edge(v.lon, 30, 0.7) ? '<p class="small" style="margin-top:14px">Your Venus is close to a change of sign. If the next sign’s notes suit you better, that is probably why.</p>' : '';
    S.show('sc-out', '<h2>Venus in ' + S.SIGN[v.sign] + ': ' + n[0].toLowerCase() + '</h2><p class="lede" style="margin-top:14px">' + n[2] + '</p>'
      + '<div class="grid2" style="margin-top:32px"><div><p class="tag">Notes to look for</p><p class="rz" style="font-size:26px;color:var(--key);margin-top:8px;line-height:1.3">' + n[1] + '</p>' + near + '</div>'
      + '<div class="stack"><p class="tag">For days at home</p><p>Your Moon is in ' + S.SIGN[m.sign] + (b.timed ? '' : ' (at noon on that day)') + '. For comfort, people with this Moon often reach for ' + n2[0].toLowerCase() + ': ' + n2[1] + '.</p>'
      + '<p class="small">Venus is at ' + S.deg(v.deg) + ' ' + S.SIGN[v.sign] + ' in the Vedic zodiac, ruled by ' + S.LORD[v.sign] + '. In Western astrology your Venus sign may be the next one along.</p></div></div>'
      + '<p class="small" style="margin-top:24px">This is a playful guide from the sign of Venus and its ruling planet. It is taste, not a remedy, and nothing is promised from wearing a scent.</p>');
  });
})();
