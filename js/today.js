/* "How will your day be?" A daily reading for a Moon sign, worked out in the browser from where the Moon is at this moment.
   Needs moonLong, sunLong, lahiri and norm360 from astro-engine.js. Keeps only the chosen sign and birth star, on this device. Sends nothing. */
(function () {
  'use strict';
  var D = {"sign": ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"], "hindi": ["Mesha", "Vrishabha", "Mithuna", "Karka", "Simha", "Kanya", "Tula", "Vrishchika", "Dhanu", "Makara", "Kumbha", "Meena"], "nak": ["Ashwini", "Bharani", "Krittika", "Rohini", "Mrigashira", "Ardra", "Punarvasu", "Pushya", "Ashlesha", "Magha", "Purva Phalguni", "Uttara Phalguni", "Hasta", "Chitra", "Swati", "Vishakha", "Anuradha", "Jyeshtha", "Mula", "Purva Ashadha", "Uttara Ashadha", "Shravana", "Dhanishta", "Shatabhisha", "Purva Bhadrapada", "Uttara Bhadrapada", "Revati"], "tone": {"good": "A supportive day", "mixed": "A mixed day", "quiet": "A quiet day", "low": "A day to keep simple"}, "house": {"1": ["good", "In Vedic astrology this is a favourable place. The day is about you, and feelings sit closer to the surface. Traditionally good for personal matters and for starting something of your own."], "2": ["mixed", "This is the house of family and speech, and tradition calls it a mixed day. Family conversations come up, and careful words go further than quick ones."], "3": ["good", "This is the house of courage, effort and short journeys, a favourable place. Traditionally good for messages, meetings, travel nearby and anything that needs initiative."], "4": ["quiet", "This is the house of home and mother, traditionally a quieter day. Matters at home ask for attention, and the day suits rest and family more than big moves."], "5": ["mixed", "This is the house of children, study and ideas, a mixed place in the tradition. It suits learning, creative work and time with children. Decisions are better thought through than rushed."], "6": ["good", "This is the house of work and competition, a favourable place. Traditionally a day when pending work gets cleared and obstacles give way to steady effort."], "7": ["good", "This is the house of the partner and of other people, a favourable place. Traditionally good for meetings, agreements and time with your spouse or partner."], "8": ["low", "This is Chandrashtama, traditionally the low point of the lunar month for your sign. Keep plans simple, stay out of arguments, and leave important beginnings for another day if you can."], "9": ["mixed", "This is the house of elders, teachers and faith, a mixed place in the tradition. It suits prayer, learning, advice from elders and long-distance matters. Results come slowly."], "10": ["good", "This is the house of work and reputation, a favourable place. Traditionally a day when effort at work is seen and things move."], "11": ["good", "This is the house of gains and friends, a favourable place and traditionally the easiest of the twelve. Good for friends, groups, and asking for what you want."], "12": ["quiet", "This is the house of expenses, distance and rest, traditionally a day for winding down. It suits rest, prayer and finishing things more than starting them."]}, "tara": [["Janma", "mixed", "today’s star is in your Janma group, the group of your own birth star. Tradition treats it as a sensitive day: fine for routine, less so for big beginnings."], ["Sampat", "good", "today’s star is in your Sampat group, the star of gain. Traditionally favourable."], ["Vipat", "care", "today’s star is in your Vipat group. Traditionally a day for caution with new starts."], ["Kshema", "good", "today’s star is in your Kshema group, the star of well-being. Traditionally favourable."], ["Pratyari", "care", "today’s star is in your Pratyari group. Traditionally a day of small obstacles, when patience helps."], ["Sadhana", "good", "today’s star is in your Sadhana group, the star of achievement. Traditionally favourable for effort."], ["Naidhana", "care", "today’s star is in your Naidhana group. Traditionally the least favourable of the nine, so the day is kept simple."], ["Mitra", "good", "today’s star is in your Mitra group, the friendly star. Traditionally favourable."], ["Parama Mitra", "good", "today’s star is in your Parama Mitra group, the closest friend. Traditionally very favourable."]], "week": [["the Sun (Surya)", "Om Hraam Hreem Hraum Sah Suryaya Namah"], ["the Moon (Chandra)", "Om Shraam Shreem Shraum Sah Chandramase Namah"], ["Mars (Mangal)", "Om Kraam Kreem Kraum Sah Bhaumaya Namah"], ["Mercury (Budh)", "Om Braam Breem Braum Sah Budhaya Namah"], ["Jupiter (Guru)", "Om Graam Greem Graum Sah Gurave Namah"], ["Venus (Shukra)", "Om Draam Dreem Draum Sah Shukraya Namah"], ["Saturn (Shani)", "Om Praam Preem Praum Sah Shanaischaraya Namah"]], "tithi": ["Pratipada", "Dwitiya", "Tritiya", "Chaturthi", "Panchami", "Shashthi", "Saptami", "Ashtami", "Navami", "Dashami", "Ekadashi", "Dwadashi", "Trayodashi", "Chaturdashi"]}, MIN = 60000, HOUR = 3600000, NS = 360 / 27;
  var WD = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  var MO = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function ord(n) { return n + (n % 100 >= 11 && n % 100 <= 13 ? 'th' : n % 10 === 1 ? 'st' : n % 10 === 2 ? 'nd' : n % 10 === 3 ? 'rd' : 'th'); }
  function low(s) { return s.charAt(0).toLowerCase() + s.slice(1); }

  // The Moon and Sun at a moment (milliseconds), sidereal (Lahiri)
  function at(ms) {
    var JD = ms / 86400000 + 2440587.5, T = (JD - 2451545) / 36525, ay = lahiri(JD), m = norm360(moonLong(T) - ay), e = norm360(m - norm360(sunLong(T) - ay));
    return { moon: m, elong: e, sign: Math.floor(m / 30), nak: Math.floor(m / NS), tithi: Math.floor(e / 12) };
  }
  // When the sign, star or tithi next changes, to the nearest five minutes
  function next(ms, key, hours) {
    var v = at(ms)[key], a = ms, b = ms, end = ms + hours * HOUR, c;
    while (b < end) {
      b += 20 * MIN;
      if (at(b)[key] !== v) { a = b - 20 * MIN; while (b - a > MIN) { c = (a + b) / 2; if (at(c)[key] === v) a = c; else b = c; } return Math.round(b / (5 * MIN)) * 5 * MIN; }
    }
    return null;
  }
  function clock(ms) { var d = new Date(ms), h = d.getHours(), m = d.getMinutes(); return ((h + 11) % 12 + 1) + ':' + (m < 10 ? '0' : '') + m + (h < 12 ? ' am' : ' pm'); }
  function midnight(ms, add) { var d = new Date(ms); return new Date(d.getFullYear(), d.getMonth(), d.getDate() + (add || 0)).getTime(); }
  function when(ms, now) { var n = Math.round((midnight(ms) - midnight(now)) / 86400000); return 'about ' + clock(ms) + (n === 0 ? ' today' : n === 1 ? ' tomorrow' : ' on ' + WD[new Date(ms).getDay()]); }
  function tithi(t) { return t % 15 === 14 ? (t < 15 ? 'Purnima' : 'Amavasya') : (t < 15 ? 'Shukla ' : 'Krishna ') + D.tithi[t % 15]; }

  // The wheel: twelve signs with the chosen one at the top, and the Moon drawn with today's phase in the sign it is in
  function pt(r, a) { a = a * Math.PI / 180; return [(160 + r * Math.cos(a)).toFixed(1), (160 + r * Math.sin(a)).toFixed(1)]; }
  function wheel(top, S, mine) {
    var g = '', h, sign, a, p, cls;
    for (h = 1; h <= 12; h++) {
      sign = (top + h - 1) % 12; a = -90 - 30 * (h - 1); p = pt(128, a); cls = sign === S.sign ? 'mo' : (h === 1 && mine ? 'me' : '');
      g += '<g class="' + cls + '"><path class="s" d="M' + pt(150, a + 15) + 'A150,150 0 0 0 ' + pt(150, a - 15) + 'L' + pt(106, a - 15) + 'A106,106 0 0 1 ' + pt(106, a + 15) + 'Z"/><text x="' + p[0] + '" y="' + (+p[1] + 4).toFixed(1) + '">' + D.sign[sign].slice(0, 3) + '</text></g>';
    }
    var h0 = (S.sign - top + 12) % 12, xy = pt(76, -90 - 30 * h0 + 15 - (S.moon % 30)), r = 15, e = S.elong, rx = (r * Math.abs(Math.cos(e * Math.PI / 180))).toFixed(1);
    g += '<g transform="translate(' + xy[0] + ',' + xy[1] + ')' + (e < 180 ? '' : ' scale(-1,1)') + '"><circle class="dark" r="' + r + '"/><path class="lit" d="M0,-' + r + 'A' + r + ',' + r + ' 0 0 1 0,' + r + 'A' + rx + ',' + r + ' 0 0 ' + (e > 90 && e < 270 ? 1 : 0) + ' 0,-' + r + 'Z"/><circle class="rim" r="' + r + '"/></g>';
    g += '<text class="c1" x="160" y="146">Moon in</text><text class="c2" x="160" y="168">' + D.sign[S.sign] + '</text><text class="c1" x="160" y="187">' + tithi(S.tithi) + '</text>';
    return '<svg class="tdy-w" viewBox="0 0 320 320" role="img" aria-label="The twelve signs in a ring' + (mine ? ' with ' + D.sign[top] + ' at the top' : '') + '. The Moon is in ' + D.sign[S.sign] + '.">' + g + '</svg>';
  }

  function start() {
    var box = document.getElementById('today'); if (!box || typeof moonLong !== 'function' || !D) return;
    var mini = box.getAttribute('data-mode') === 'mini', more = box.getAttribute('data-more') || '', find = box.getAttribute('data-find') || '', ask = box.getAttribute('data-ask') || '', share = box.getAttribute('data-share') || more;
    var me = null, star = null, v;
    try { v = localStorage.getItem('sh-moon'); if (v !== null && v !== '' && +v >= 0 && +v < 12) me = +v; v = localStorage.getItem('sh-star'); if (v !== null && v !== '' && +v >= 0 && +v < 27) star = +v; } catch (x) {}
    v = D.sign.map(function (s) { return s.toLowerCase(); }).indexOf((location.hash || '').slice(1).toLowerCase()); if (v >= 0) me = v;
    var opt = function (list, on) { return '<option value="">Choose</option>' + list.map(function (s, i) { return '<option value="' + i + '"' + (i === on ? ' selected' : '') + '>' + esc(s) + '</option>'; }).join(''); };
    box.innerHTML = '<div class="tdy"><div class="tdy-pic" id="tdy-pic"></div><div class="tdy-txt"><div class="fields"><div class="field"><label for="tdy-sign">Your Moon sign</label><select id="tdy-sign">' + opt(D.sign.map(function (s, i) { return s + ' (' + D.hindi[i] + ')'; }), me) + '</select></div>'
      + (mini ? '' : '<div class="field"><label for="tdy-star">Your birth star, if you know it</label><select id="tdy-star">' + opt(D.nak, star) + '</select></div>') + '</div><div id="tdy-out" aria-live="polite"></div></div></div><div class="tdy-panch" id="tdy-p"></div>';
    var pic = document.getElementById('tdy-pic'), out = document.getElementById('tdy-out'), pan = document.getElementById('tdy-p');

    function draw() {
      var now = Date.now(), S = at(now), d = new Date(now), eod = midnight(now, 1), chg = next(now, 'sign', 72), tEnd = next(now, 'tithi', 40), nEnd = next(now, 'nak', 40);
      var date = WD[d.getDay()] + ' ' + d.getDate() + ' ' + MO[d.getMonth()], wk = D.week[d.getDay()], t = '<p class="small"><strong>' + date + '</strong></p>', h, h2, i, S2, T;
      pic.innerHTML = wheel(me === null ? S.sign : me, S, me !== null);
      if (me === null) {
        t += '<p class="tdy-head">The Moon is in ' + D.sign[S.sign] + '</p><p>Choose your Moon sign to see which house that is for you, and how tradition reads the day.</p>' + (find ? '<p class="small">Not sure of your Moon sign? <a href="' + esc(find) + '">Find it free</a>.</p>' : '');
      } else {
        h = ((S.sign - me + 12) % 12) + 1;
        t += '<p class="tdy-head">' + D.tone[D.house[h][0]] + '</p><p><strong>The Moon is in ' + D.sign[S.sign] + ', your ' + ord(h) + ' house.</strong> ' + D.house[h][1] + '</p>';
        if (chg && chg < eod) { h2 = h % 12 + 1; t += '<p>From ' + when(chg, now) + ' the Moon moves into ' + D.sign[(S.sign + 1) % 12] + ', your ' + ord(h2) + ' house: ' + low(D.tone[D.house[h2][0]]) + '.</p>'; }
        if (!mini && star !== null) { T = D.tara[(S.nak - star + 27) % 9]; t += '<p><strong>By your birth star:</strong> ' + T[2] + '</p>'; }
        if (!mini) {
          t += '<ul class="tdy-next">';
          for (i = 1; i <= 2; i++) { S2 = at(midnight(now, i) + 12 * HOUR); h2 = ((S2.sign - me + 12) % 12) + 1; t += '<li><strong>' + (i === 1 ? 'Tomorrow' : WD[(d.getDay() + 2) % 7]) + ':</strong> the Moon in your ' + ord(h2) + ' house. ' + D.tone[D.house[h2][0]] + '.</li>'; }
          t += '</ul>';
        }
        t += '<p class="acts" style="margin-top:22px"><a class="btn dark" href="https://wa.me/?text=' + encodeURIComponent('How will your day be? ' + D.sign[me] + ' Moon, ' + date + ': ' + low(D.tone[D.house[h][0]]) + '. ' + share + '#' + D.sign[me].toLowerCase()) + '" rel="noopener">Share on WhatsApp</a>'
          + (mini ? '<a href="' + esc(more) + '#' + D.sign[me].toLowerCase() + '">Today’s full reading</a>' : (ask ? '<a href="' + esc(ask) + '">Ask about a date that matters</a>' : '')) + '</p>';
      }
      if (mini && me === null && more) t += '<p style="margin-top:18px"><a href="' + esc(more) + '"><strong>Open today’s reading</strong></a></p>';
      out.innerHTML = t;
      pan.innerHTML = '<div><b>Day</b>' + WD[d.getDay()] + ', the day of ' + wk[0] + '</div><div><b>Tithi</b>' + tithi(S.tithi) + (tEnd ? ', until ' + when(tEnd, now) : '') + '</div><div><b>Star</b>' + D.nak[S.nak] + (nEnd ? ', until ' + when(nEnd, now) : '') + '</div><div><b>Moon</b>' + D.sign[S.sign] + (chg ? ', until ' + when(chg, now) : '') + '</div>'
        + (mini ? '' : '<div class="wide"><b>Mantra of the day</b>' + wk[1] + '</div>');
    }
    document.getElementById('tdy-sign').addEventListener('change', function () { me = this.value === '' ? null : +this.value; try { if (me === null) localStorage.removeItem('sh-moon'); else localStorage.setItem('sh-moon', String(me)); } catch (x) {} draw(); });
    var st = document.getElementById('tdy-star');
    if (st) st.addEventListener('change', function () { star = this.value === '' ? null : +this.value; try { if (star === null) localStorage.removeItem('sh-star'); else localStorage.setItem('sh-star', String(star)); } catch (x) {} draw(); });
    draw(); setInterval(draw, 10 * MIN);
  }
  // On the home page this file runs before the astronomy file, so wait for that one; everywhere else it is already there.
  if (typeof moonLong === 'function') start(); else document.addEventListener('DOMContentLoaded', start);
})();
