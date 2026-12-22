# Articles written for the new site. Each is plain HTML; legacy.load() adds them to the article list.
# Links are written from the site root ('/tools/sade-sati/'). Facts follow the same tables the free tools use.

def T(head, rows):
    return '<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (''.join('<th>%s</th>' % h for h in head), ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows))

NAK = [('Ashwini', 'Aries 0°00′ to 13°20′', 'Ketu', 'Deva'), ('Bharani', 'Aries 13°20′ to 26°40′', 'Venus', 'Manushya'), ('Krittika', 'Aries 26°40′ to Taurus 10°00′', 'Sun', 'Rakshasa'),
       ('Rohini', 'Taurus 10°00′ to 23°20′', 'Moon', 'Manushya'), ('Mrigashira', 'Taurus 23°20′ to Gemini 6°40′', 'Mars', 'Deva'), ('Ardra', 'Gemini 6°40′ to 20°00′', 'Rahu', 'Manushya'),
       ('Punarvasu', 'Gemini 20°00′ to Cancer 3°20′', 'Jupiter', 'Deva'), ('Pushya', 'Cancer 3°20′ to 16°40′', 'Saturn', 'Deva'), ('Ashlesha', 'Cancer 16°40′ to 30°00′', 'Mercury', 'Rakshasa'),
       ('Magha', 'Leo 0°00′ to 13°20′', 'Ketu', 'Rakshasa'), ('Purva Phalguni', 'Leo 13°20′ to 26°40′', 'Venus', 'Manushya'), ('Uttara Phalguni', 'Leo 26°40′ to Virgo 10°00′', 'Sun', 'Manushya'),
       ('Hasta', 'Virgo 10°00′ to 23°20′', 'Moon', 'Deva'), ('Chitra', 'Virgo 23°20′ to Libra 6°40′', 'Mars', 'Rakshasa'), ('Swati', 'Libra 6°40′ to 20°00′', 'Rahu', 'Deva'),
       ('Vishakha', 'Libra 20°00′ to Scorpio 3°20′', 'Jupiter', 'Rakshasa'), ('Anuradha', 'Scorpio 3°20′ to 16°40′', 'Saturn', 'Deva'), ('Jyeshtha', 'Scorpio 16°40′ to 30°00′', 'Mercury', 'Rakshasa'),
       ('Mula', 'Sagittarius 0°00′ to 13°20′', 'Ketu', 'Rakshasa'), ('Purva Ashadha', 'Sagittarius 13°20′ to 26°40′', 'Venus', 'Manushya'), ('Uttara Ashadha', 'Sagittarius 26°40′ to Capricorn 10°00′', 'Sun', 'Manushya'),
       ('Shravana', 'Capricorn 10°00′ to 23°20′', 'Moon', 'Deva'), ('Dhanishta', 'Capricorn 23°20′ to Aquarius 6°40′', 'Mars', 'Rakshasa'), ('Shatabhisha', 'Aquarius 6°40′ to 20°00′', 'Rahu', 'Rakshasa'),
       ('Purva Bhadrapada', 'Aquarius 20°00′ to Pisces 3°20′', 'Jupiter', 'Manushya'), ('Uttara Bhadrapada', 'Pisces 3°20′ to 16°40′', 'Saturn', 'Manushya'), ('Revati', 'Pisces 16°40′ to 30°00′', 'Mercury', 'Deva')]

GEMS = [('Aries', 'Mars: red coral', 'Sun: ruby', 'Jupiter: yellow sapphire', ''), ('Taurus', 'Venus: diamond', 'Mercury: emerald', 'Saturn: blue sapphire', 'Saturn'),
        ('Gemini', 'Mercury: emerald', 'Venus: diamond', 'Saturn: blue sapphire', ''), ('Cancer', 'Moon: pearl', 'Mars: red coral', 'Jupiter: yellow sapphire', 'Mars'),
        ('Leo', 'Sun: ruby', 'Jupiter: yellow sapphire', 'Mars: red coral', 'Mars'), ('Virgo', 'Mercury: emerald', 'Saturn: blue sapphire', 'Venus: diamond', ''),
        ('Libra', 'Venus: diamond', 'Saturn: blue sapphire', 'Mercury: emerald', 'Saturn'), ('Scorpio', 'Mars: red coral', 'Jupiter: yellow sapphire', 'Moon: pearl', ''),
        ('Sagittarius', 'Jupiter: yellow sapphire', 'Mars: red coral', 'Sun: ruby', ''), ('Capricorn', 'Saturn: blue sapphire', 'Venus: diamond', 'Mercury: emerald', 'Venus'),
        ('Aquarius', 'Saturn: blue sapphire', 'Mercury: emerald', 'Venus: diamond', 'Venus'), ('Pisces', 'Jupiter: yellow sapphire', 'Moon: pearl', 'Mars: red coral', '')]

NEW = [
dict(slug='moon-sign-vs-sun-sign-vedic-astrology', seo='Moon sign vs Sun sign in Vedic astrology: which is yours?', badge='Basics', date='2026-12-22', focus=(1,),
     title='Moon sign vs Sun sign in Vedic astrology: which one is yours?',
     desc='Why your Vedic sign differs from your Western one, why Indian astrology reads the Moon sign first, and how to find your own Moon sign, Sun sign and rising sign.',
     body='''
<p>Most people know one sign: the Sun sign from a magazine column. Then an Indian astrologer asks for their rashi, and the answer is a different sign altogether. Both are correct. They are measured in different ways and they are used for different things.</p>
<h2>Two zodiacs, about 24 degrees apart</h2>
<p>Western astrology uses the tropical zodiac. It starts Aries at the spring equinox, wherever the stars happen to be. Vedic astrology uses the sidereal zodiac, which is fixed to the stars themselves.</p>
<p>The two were lined up roughly 1,700 years ago. The equinox point has drifted since then, and today the gap is a little over 24 degrees. That gap is called the ayanamsa. Most Indian astrologers, and this site, use the Lahiri value.</p>
<p>Each sign is 30 degrees wide. So a gap of 24 degrees moves most planets back by one sign. If your Western Sun sign is Leo, your Vedic Sun sign is Cancer, unless you were born in the last few days of the Leo period.</p>
<h2>The Vedic Sun sign dates</h2>
<p>In the sidereal zodiac the Sun changes sign around the middle of each month. The day can shift by one from year to year.</p>
''' + T(['Vedic Sun sign', 'The Sun is here from about'], [('Aries (Mesha)', '14 April'), ('Taurus (Vrishabha)', '15 May'), ('Gemini (Mithuna)', '15 June'), ('Cancer (Karka)', '16 July'), ('Leo (Simha)', '17 August'), ('Virgo (Kanya)', '17 September'),
        ('Libra (Tula)', '17 October'), ('Scorpio (Vrishchika)', '16 November'), ('Sagittarius (Dhanu)', '16 December'), ('Capricorn (Makara)', '14 January'), ('Aquarius (Kumbha)', '13 February'), ('Pisces (Meena)', '14 March')]) + '''
<p>The change into Capricorn is Makar Sankranti, and the change into Aries is Mesha Sankranti, the solar new year in many parts of India.</p>
<h2>Why Vedic astrology reads the Moon first</h2>
<p>The Sun spends a month in each sign. Everyone born in that month shares it. The Moon crosses a sign in about two and a quarter days, and the rising sign changes about every two hours. They say far more about one person.</p>
<p>When someone in India says “my rashi is Gemini”, they mean the Moon was in Gemini when they were born. The Moon sign is used for:</p>
<ul><li><strong>The birth star (nakshatra).</strong> The Moon’s exact position falls in one of 27 star groups. That star sets the planetary period you were born in.</li>
<li><strong>Dasha periods.</strong> The whole Vimshottari timeline is counted from the Moon.</li>
<li><strong>Sade Sati.</strong> Saturn’s seven and a half years are counted from the Moon sign.</li>
<li><strong>Marriage matching.</strong> The 36-point guna count compares the two Moons.</li>
<li><strong>Daily and yearly rashifal.</strong> Indian horoscope columns are written by Moon sign.</li></ul>
<p>The Moon is read as the mind: how you take things in, what settles you, and what unsettles you.</p>
<h2>Where the rising sign fits</h2>
<p>The rising sign, or lagna, is the sign that was coming up on the eastern horizon at the minute of birth. It decides which sign is your first house, which is your second, and so on. Every statement about career, marriage or money in a Vedic reading depends on it.</p>
<p>That is why an astrologer asks for the time and place of birth. Without them there is a Sun sign and usually a Moon sign, but no houses.</p>
<h2>A worked example</h2>
<p>Take someone born on 14 March 1992 at 6:40 in the morning in Pune.</p>
<ul><li>In the Western zodiac the Sun is in Pisces.</li><li>In the Vedic zodiac the Sun is at 29°57′ of Aquarius, three minutes of arc short of Pisces.</li><li>The Moon is in Gemini, in the star Punarvasu.</li><li>The rising sign is Aquarius.</li></ul>
<p>A Western column would call this person a Pisces. An Indian astrologer would call them a Gemini rashi with Aquarius lagna, and would read the chart from Aquarius.</p>
<h2>How to find yours</h2>
<p>You need your date of birth for the Sun sign, the date and roughly the time for the Moon sign, and the exact time and place for the rising sign. The <a href="/tools/moon-sign-nakshatra/">free Moon sign calculator</a> on this site works all three out in your browser, with your birth star and your dasha periods.</p>
<h2>Common questions</h2>
<h3>Is my Western sign wrong?</h3>
<p>No. It is measured from the equinox, and Western astrology is built around that. It just cannot be mixed with Vedic rules, which assume the star-based zodiac.</p>
<h3>The Moon changed sign on my birthday. Which sign am I?</h3>
<p>It depends on your birth time. The Moon changes sign about every two and a quarter days, so on some days the answer changes at a certain hour. A calculator with your birth time settles it.</p>
<h3>Which sign should I read in a horoscope column?</h3>
<p>For an Indian rashifal, read your Moon sign. For a Western column, read your Western Sun sign. A column for one cannot be read with the other.</p>
'''),

dict(slug='sade-sati-phases-dates-meaning', seo='Sade Sati explained: phases, dates and what it means', badge='Saturn', date='2026-12-22', focus=(12, 1, 2),
     title='Sade Sati explained: the three phases, the dates and what it really means',
     desc='What Sade Sati is, how its three phases are counted from your Moon sign, which Moon signs are in it in 2027, and what decides how it goes for you.',
     body='''
<p>Sade Sati is the most feared phrase in Indian astrology, and most of the fear comes from not knowing what it is. It is a count of where Saturn is, measured from your Moon sign. Nothing more is needed to work it out.</p>
<h2>What it is</h2>
<p>Saturn takes about twenty-nine and a half years to go round the zodiac, so it spends about two and a half years in each sign. Sade Sati is the period when Saturn passes through three signs in a row:</p>
<ul><li>the sign before your Moon sign,</li><li>your Moon sign itself,</li><li>the sign after it.</li></ul>
<p>Three signs at two and a half years each make seven and a half years. “Sade sati” is simply Hindi for seven and a half.</p>
<p>It returns about every 29 years. Most people meet it two or three times: once when young, once in mid-life, and sometimes again in old age.</p>
<h2>The three phases</h2>
''' + T(['Phase', 'Saturn is in', 'What it is traditionally linked with'], [('First', 'The 12th sign from your Moon', 'Expenses, sleep, distance from home, things winding down'), ('Second', 'Your Moon sign', 'The mind itself. More responsibility, a heavier routine, slower results'),
        ('Third', 'The 2nd sign from your Moon', 'Family, savings and speech. Money and home matters need care')]) + '''
<p>The middle phase is usually described as the heaviest, because Saturn is over the Moon. The Moon stands for the mind, and Saturn slows and weighs down whatever it touches.</p>
<h2>Why the dates go back and forth</h2>
<p>Saturn turns retrograde for about four and a half months every year. Near a change of sign it can enter the next sign, step back into the old one, and enter again some months later. So a phase can start, pause and start again.</p>
<p>2027 is a year like that. Saturn is in Pisces now. It enters Aries on 3 June 2027, returns to Pisces on 20 October 2027, and settles into Aries in February 2028.</p>
<h2>Who is in Sade Sati in 2027</h2>
''' + T(['While Saturn is in', 'First phase', 'Second phase', 'Third phase'], [('Pisces (until 3 June 2027, and again from 20 October)', 'Aries Moon', 'Pisces Moon', 'Aquarius Moon'), ('Aries (3 June to 20 October 2027)', 'Taurus Moon', 'Aries Moon', 'Pisces Moon')]) + '''
<p>So people with an Aquarius Moon get a first break in June 2027, and people with a Taurus Moon get a first taste of it. Both are fully settled only in February 2028.</p>
<p>The <a href="/tools/sade-sati/">Sade Sati calculator</a> lists every phase across your life with its dates.</p>
<p>For the rest of the year, see <a href="/horoscope-2027/">2027 by Moon sign</a>.</p>
<h2>The two shorter passages</h2>
<p>Saturn’s two and a half years in the 4th sign and in the 8th sign from your Moon are called dhaiya, or small Sade Sati. The 4th is linked with home and peace of mind, and the 8th with sudden change. They are read the same way: as periods that ask for care, not as verdicts.</p>
<h2>What decides how it goes</h2>
<p>Two people with the same Moon sign can have very different Sade Satis. The count from the Moon only says that Saturn is close. These decide the rest:</p>
<ul><li><strong>What Saturn rules for your rising sign.</strong> For Taurus and Libra rising, Saturn rules the best houses in the chart, and its periods often build a career.</li>
<li><strong>Where Saturn sits in your birth chart</strong> and how strong it is there.</li>
<li><strong>The period (dasha) you are running.</strong> A helpful period can carry you through; a hard one adds to the weight.</li>
<li><strong>The strength of the signs Saturn is crossing</strong> in your own chart.</li></ul>
<p>This is why a calculator can tell you when, but only a chart reading can tell you how.</p>
<h2>What it tends to look like</h2>
<p>The texts describe Saturn as slow, not cruel. The usual picture is delay: promotions take longer, plans need a second attempt, family duties grow, and shortcuts stop working. Saturn is also the planet of lasting results, so the same years are traditionally linked with things built to stay: a qualification, a house, a business that stands.</p>
<h2>What is traditionally done</h2>
<p>The classical advice for Saturn costs nothing: keep your word, be on time, look after elders and people who work for you, and do some service on Saturdays. Many families also light a sesame oil lamp on Saturday evening or read the Hanuman Chalisa.</p>
<p>These are traditional practices. Nothing is promised from them, and no expensive ritual is needed to “remove” Sade Sati. It ends by itself when Saturn moves on.</p>
<h2>Common questions</h2>
<h3>Is Sade Sati always bad?</h3>
<p>No. It is a demanding period, and for many people it is also the period in which they build the most. The result depends on Saturn’s place in your own chart.</p>
<h3>Is it counted from the Moon sign or the rising sign?</h3>
<p>From the Moon sign. Some astrologers also look at Saturn’s position from the rising sign, but the name Sade Sati refers to the count from the Moon.</p>
<h3>How many times does it come in a life?</h3>
<p>Usually two or three times, about 29 years apart.</p>
<h3>Should I delay marriage or a new job because of it?</h3>
<p>Not on this count alone. Such decisions are read from the whole chart and the period you are in. Many people marry and change jobs during Sade Sati.</p>
'''),

dict(slug='nadi-dosha-bhakoot-dosha-cancellation', seo='Nadi dosha and Bhakoot dosha: meaning and cancellation', badge='Marriage', date='2026-12-22', focus=(7,),
     title='Nadi dosha and Bhakoot dosha: what they are and when the texts cancel them',
     desc='Nadi and Bhakoot carry 15 of the 36 matching points. What each one measures, which pairs score zero, and the exceptions the classical texts allow.',
     body='''
<p>When a kundli match comes back low, the reason is nearly always one of two lines: Nadi or Bhakoot. Between them they carry 15 of the 36 points. A pair that loses both can score 21 at most, whatever else is right. So it is worth knowing exactly what they measure.</p>
<h2>Where they sit in the 36 points</h2>
''' + T(['Koota', 'Points', 'What it compares'], [('Varna', '1', 'Outlook'), ('Vashya', '2', 'Pull between the two'), ('Tara', '3', 'The birth stars, counted from each other'), ('Yoni', '4', 'Physical nature'),
        ('Graha maitri', '5', 'Friendship of the Moon-sign lords'), ('Gana', '6', 'Temperament'), ('<strong>Bhakoot</strong>', '<strong>7</strong>', 'The two Moon signs, counted from each other'), ('<strong>Nadi</strong>', '<strong>8</strong>', 'Constitution')]) + '''
<p>All eight are worked out from the two Moons only. You can run the count yourself with the <a href="/tools/kundli-matching/">free kundli matching tool</a>.</p>
<h2>Nadi: eight points or none</h2>
<p>Each of the 27 birth stars belongs to one of three nadis. They are named after the three constitutions of Ayurveda.</p>
''' + T(['Nadi', 'Birth stars'], [('Aadi', 'Ashwini, Ardra, Punarvasu, Uttara Phalguni, Hasta, Jyeshtha, Mula, Shatabhisha, Purva Bhadrapada'), ('Madhya', 'Bharani, Mrigashira, Pushya, Purva Phalguni, Chitra, Anuradha, Purva Ashadha, Dhanishta, Uttara Bhadrapada'),
        ('Antya', 'Krittika, Rohini, Ashlesha, Magha, Swati, Vishakha, Uttara Ashadha, Shravana, Revati')]) + '''
<p>If the two people have different nadis, the pair gets all 8 points. If they share a nadi, it gets 0. There is nothing in between. A shared nadi is called Nadi dosha.</p>
<p>Traditionally it is linked with the health of the couple and of their children. That link is a traditional belief. It is not a medical finding, and it should never be treated as one.</p>
<h3>The exceptions usually accepted</h3>
<ul><li>Both have the same Moon sign but different birth stars.</li><li>Both have the same birth star but different Moon signs. This can happen with stars that cross a sign boundary, such as Krittika or Punarvasu.</li><li>Both have the same birth star but different quarters (padas) of it.</li></ul>
<p>Texts and regions differ on these. An astrologer should say which rule is being applied and why.</p>
<h2>Bhakoot: seven points or none</h2>
<p>Bhakoot counts how far apart the two Moon signs are. Three patterns score zero:</p>
''' + T(['Pattern', 'The Moon signs are', 'Traditionally linked with'], [('2 / 12', 'next to each other', 'Money going out'), ('5 / 9', 'five and nine signs apart', 'Children and agreement on them'), ('6 / 8', 'six and eight signs apart', 'Quarrels and health')]) + '''
<p>Every other distance, including the same sign and the opposite sign, scores the full 7.</p>
<h3>When it is cancelled</h3>
<p>The common rule: Bhakoot dosha is set aside when the two Moon signs are ruled by the same planet, or by planets that are friends.</p>
<ul><li>Aries and Scorpio are six and eight apart, but both are ruled by Mars.</li><li>Taurus and Libra are six and eight apart, but both are ruled by Venus.</li><li>Capricorn and Aquarius are next to each other, but both are ruled by Saturn.</li></ul>
<p>In such pairs the Graha maitri line already scores the full 5, and most astrologers treat the Bhakoot zero as cancelled.</p>
<h2>Why a low score is not a verdict</h2>
<p>The guna count was designed as a first filter for families who knew nothing else about each other. It looks at two Moons. It does not look at:</p>
<ul><li>the 7th house and its lord in each chart,</li><li>Venus and Jupiter,</li><li>the marriage chart (D9, the Navamsa),</li><li>Mars in both charts, read together,</li><li>the periods the two people will run over the next twenty years.</li></ul>
<p>A pair can score 30 and still have 7th houses under strain. A pair can score 15 and have charts and periods that fit well. The count opens the question. The full charts answer it.</p>
<h2>What to do with a zero</h2>
<ol><li>Check the birth times. A Moon near the edge of a star can change the nadi with a few minutes’ difference.</li><li>Check whether one of the accepted exceptions applies.</li><li>Have both charts read in full before anyone decides anything.</li></ol>
<p>No ritual needs to be bought to “remove” either dosha. If someone quotes a price for that before reading both charts, be careful.</p>
<h2>Common questions</h2>
<h3>Can a couple with Nadi dosha marry?</h3>
<p>Many do. The dosha is one line of a count made from the Moons alone. Whether a match is sound is read from both full charts.</p>
<h3>What is the minimum score for marriage?</h3>
<p>Eighteen out of 36 is the traditional pass mark. It is a convention, not a rule of nature.</p>
<h3>Does the count change if we swap groom and bride?</h3>
<p>Slightly. A few lines, such as Varna, Vashya and Gana, treat the two roles differently, so the total can move by a point or two.</p>
<h3>Is Bhakoot dosha cancelled if we have the same Moon sign?</h3>
<p>With the same Moon sign there is no Bhakoot dosha to begin with. That distance scores the full 7.</p>
'''),

dict(slug='gemstones-by-rising-sign-lagna', seo='Gemstones by rising sign (lagna): which stone suits you', badge='Remedies', date='2026-12-22', focus=(1, 5, 9),
     title='Which gemstone suits which rising sign? The rule astrologers use',
     desc='The classical rule for choosing a gemstone by rising sign: the stones of the 1st, 5th and 9th lords for all twelve signs, the stones to avoid, and what a table cannot tell you.',
     body='''
<p>“Which stone should I wear?” is one of the most common questions an astrologer hears. The honest answer has two parts. There is a rule, which fits in one table. And there is your own chart, which decides whether the rule applies to you.</p>
<h2>What a gemstone is meant to do</h2>
<p>In Vedic astrology each planet has a stone linked with it. Wearing the stone is traditionally believed to strengthen that planet. It does not calm a planet, and it does not change what the planet stands for in your chart.</p>
<p>That one fact gives the whole rule. Strengthen a planet that works for you, and you get more of what helps. Strengthen a planet that works against you, and you get more of that too.</p>
''' + T(['Planet', 'Stone', 'Hindi name'], [('Sun', 'Ruby', 'Manik'), ('Moon', 'Pearl', 'Moti'), ('Mars', 'Red coral', 'Moonga'), ('Mercury', 'Emerald', 'Panna'), ('Jupiter', 'Yellow sapphire', 'Pukhraj'), ('Venus', 'Diamond or white sapphire', 'Heera'),
        ('Saturn', 'Blue sapphire', 'Neelam'), ('Rahu', 'Hessonite', 'Gomed'), ('Ketu', 'Cat’s eye', 'Lehsunia')]) + '''
<h2>The rule: the lords of the 1st, 5th and 9th</h2>
<p>Which planets work for you depends on your rising sign, because the rising sign decides which planet rules which house. The 1st, 5th and 9th houses are the trines. Their rulers are counted as the most helpful planets in any chart.</p>
<p>So the classical short list for each rising sign is the stones of those three rulers.</p>
''' + T(['Rising sign', '1st lord', '5th lord', '9th lord'], [(g[0], g[1], g[2], g[3]) for g in GEMS]) + '''
<p>For six rising signs one planet rules both an angle and a trine, which makes it the single best planet of the chart (the yogakaraka): Saturn for Taurus and Libra, Mars for Cancer and Leo, and Venus for Capricorn and Aquarius.</p>
<h2>The stones usually avoided</h2>
<p>The rulers of the 6th, 8th and 12th houses are read as houses of difficulty, obstacles and loss. Their stones are generally not worn, however fashionable they are.</p>
<ul><li>Blue sapphire is a poor choice for Cancer and Leo rising, where Saturn rules difficult houses.</li><li>Yellow sapphire is treated with caution for Taurus and Libra rising, where Jupiter rules the 8th house (Taurus) or the 6th (Libra).</li><li>Red coral is treated with caution for Gemini and Virgo rising.</li></ul>
<p>Some planets rule one good house and one hard one. Mercury for Aquarius rising rules the 5th and the 8th. These need the whole chart before any stone is considered.</p>
<h2>What the table cannot tell you</h2>
<ul><li><strong>Whether the planet is weak.</strong> A stone is considered for a helpful planet that is weak. A planet that is already strong does not need one.</li>
<li><strong>Where the planet sits.</strong> A 9th lord placed in the 8th house behaves differently from one placed in the 10th.</li>
<li><strong>The period you are running.</strong> A stone is usually timed with the period of its planet.</li>
<li><strong>Rahu and Ketu.</strong> They rule no houses, so hessonite and cat’s eye are never chosen from a table.</li>
<li><strong>Stones that should not be worn together.</strong> Stones of planets that are enemies, such as ruby with blue sapphire, are traditionally kept apart.</li></ul>
<h2>Before you buy</h2>
<ol><li>Try what is free first: the planet’s mantra, a habit linked with it, or charity on its day. I suggest these before any stone.</li><li>Ask which planet the stone is for, which houses that planet rules in your chart, and why it needs strengthening.</li><li>Ask for a lab certificate, the weight in carats and ratti, the origin, and whether the stone has been heated or treated.</li><li>Be wary of fear. Nobody needs a stone urgently.</li></ol>
<p>The <a href="/tools/gemstone-by-rising-sign/">gemstone guide by rising sign</a> shows this rule for your own rising sign, with every planet and the houses it rules for you. More about how stones are suggested here is on the <a href="/gems/">gemstones page</a>.</p>
<p>Gemstones are a traditional practice. They are not medicine, and no result is promised from wearing one.</p>
<h2>Common questions</h2>
<h3>Can I choose a stone by my Moon sign or birth month?</h3>
<p>Birth-month stones are a Western custom and have no link with a Vedic chart. Some astrologers suggest by Moon sign, but the classical rule works from the rising sign.</p>
<h3>Is blue sapphire dangerous?</h3>
<p>It has that reputation because Saturn rules hard houses for several rising signs, and the stone was often worn without checking. For Taurus, Libra, Capricorn and Aquarius rising, Saturn is a helpful planet.</p>
<h3>How long does a stone take to work?</h3>
<p>Nobody can honestly promise a time or a result. A stone is a traditional support for a planet, worn alongside your own effort.</p>
<h3>I do not know my rising sign. How do I find it?</h3>
<p>You need your date, exact time and place of birth. The <a href="/tools/moon-sign-nakshatra/">Moon sign calculator</a> shows your rising sign as well.</p>
'''),

dict(slug='vimshottari-dasha-how-periods-are-calculated', seo='Vimshottari dasha: how your periods are calculated', badge='Timing', date='2026-12-22', focus=(1,),
     title='Vimshottari dasha: how your planetary periods are calculated',
     desc='How the 120-year Vimshottari cycle is worked out from the Moon’s birth star, with a worked example, the sub-period formula, and why a few minutes of birth time move the dates.',
     body='''
<p>Ask a Vedic astrologer “when?” and the first thing they open is your dasha table. Dashas are planetary periods: stretches of years in which one planet sets the agenda. The system most astrologers use is Vimshottari, and its arithmetic is simple enough to follow by hand.</p>
<h2>The 120-year cycle</h2>
<p>Vimshottari means “one hundred and twenty”. The nine planets take turns in a fixed order, and their periods add up to 120 years.</p>
''' + T(['Order', 'Planet', 'Years'], [('1', 'Ketu', '7'), ('2', 'Venus', '20'), ('3', 'Sun', '6'), ('4', 'Moon', '10'), ('5', 'Mars', '7'), ('6', 'Rahu', '18'), ('7', 'Jupiter', '16'), ('8', 'Saturn', '19'), ('9', 'Mercury', '17')]) + '''
<p>Nobody lives through all nine in full. Where you start in the cycle depends on the Moon.</p>
<h2>Step 1: find the Moon’s birth star</h2>
<p>The zodiac is divided into 27 birth stars (nakshatras), each 13°20′ wide. Each star is ruled by one of the nine planets, in the same order as the table above, repeated three times. Ashwini is ruled by Ketu, Bharani by Venus, Krittika by the Sun, and so on. The <a href="/posts/27-nakshatras-list-lords-padas.html">full list of 27 nakshatras</a> has every star with its ruler.</p>
<p>The planet that rules the Moon’s star at birth gives your first period.</p>
<h2>Step 2: find how much of that period is left</h2>
<p>You are not born at the start of the star. The share of the star the Moon still has to cross is the share of the first period still to run.</p>
<p><strong>Balance at birth = (part of the star left ÷ 13°20′) × the planet’s years.</strong></p>
<h3>A worked example</h3>
<p>Take a birth on 14 March 1992, 6:40 am, in Pune. The Moon is at 25°18′ of Gemini.</p>
<ul><li>Punarvasu runs from 20°00′ of Gemini to 3°20′ of Cancer, and it is ruled by Jupiter. So the first period is Jupiter’s, which lasts 16 years.</li>
<li>The Moon has crossed 5°18′ of the star. 8°02′ is left.</li>
<li>8°02′ is 482 minutes of arc. A whole star is 800. 482 ÷ 800 = 0.6025.</li>
<li>0.6025 × 16 years = 9.64 years of Jupiter left at birth.</li></ul>
<p>After that the periods follow in order: Saturn for 19 years, Mercury for 17, Ketu for 7, and on through the list.</p>
<h2>Step 3: sub-periods</h2>
<p>Each main period (mahadasha) is divided into nine sub-periods (antardasha), one for each planet. The first sub-period belongs to the main planet itself, and the rest follow in the usual order.</p>
<p><strong>Length of a sub-period = main planet’s years × sub-planet’s years ÷ 120.</strong></p>
<p>In a Mercury main period of 17 years, the Venus sub-period is 17 × 20 ÷ 120 = 2.83 years, or two years and ten months. The Sun’s is 17 × 6 ÷ 120 = 0.85 years, about ten months.</p>
<p>Sub-periods are divided again the same way into shorter ones, which astrologers use to narrow an event down to months.</p>
<h2>Why a few minutes of birth time matter</h2>
<p>The Moon moves about one star a day. So one minute of clock time is roughly 0.55 minutes of arc, and that small slice is multiplied by a period of many years.</p>
''' + T(['First period at birth', 'One minute of birth time moves every date by about'], [('Sun (6 years)', '1.5 days'), ('Moon (10 years)', '2.5 days'), ('Jupiter (16 years)', '4 days'), ('Venus (20 years)', '5 days')]) + '''
<p>A birth time that is half an hour out can shift the whole table by anything from six weeks to five months. This is the main reason an astrologer may ask to check your birth time against events in your life before naming dates.</p>
<h2>Why two websites show different dates</h2>
<ul><li><strong>The length of a year.</strong> Some software counts 365.25 days to a year, some 360. Over decades the gap grows to months.</li><li><strong>The ayanamsa.</strong> Lahiri, KP and Raman values differ slightly, which moves the Moon by a few minutes of arc.</li><li><strong>The birth time and place</strong> entered, including the time zone.</li></ul>
<p>On this site the tools use the Lahiri ayanamsa and a year of 365.25 days.</p>
<h2>What the table does not tell you</h2>
<p>A dasha table says whose turn it is. It does not say what that planet will do. For that an astrologer looks at the houses the planet rules and sits in, its strength, the same planet in the marriage and career charts, and where Saturn and Jupiter are moving at the time. More on that is in <a href="/posts/how-to-judge-mahadasha-results-from-d1-d9-and-transit.html">how a mahadasha is judged</a>.</p>
<p>You can see your own table, with the current sub-periods, in the <a href="/tools/moon-sign-nakshatra/">Moon sign, nakshatra and dasha calculator</a>.</p>
<h2>Common questions</h2>
<h3>Which dasha am I in now?</h3>
<p>It depends on the Moon’s exact position at your birth. Enter your birth details in the calculator and it shows the main period and sub-period running today.</p>
<h3>Is a Saturn or Rahu dasha always hard?</h3>
<p>No. A planet gives results according to the houses it rules and where it sits in your chart. Saturn’s period builds careers for many people.</p>
<h3>Are there other dasha systems?</h3>
<p>Yes. Yogini, Ashtottari and the Jaimini sign-based dashas are also used. Vimshottari is the standard, and others are used to cross-check.</p>
<h3>Does everyone start with the same planet?</h3>
<p>No. The first planet is the ruler of the Moon’s birth star, so it differs from person to person.</p>
'''),

dict(slug='27-nakshatras-list-lords-padas', seo='27 nakshatras list: degrees, ruling planets and gana', badge='Basics', date='2026-12-22',
     title='The 27 nakshatras: a plain list with degrees, ruling planets and gana',
     desc='All 27 nakshatras of Vedic astrology in one table: where each one sits in the zodiac, the planet that rules it, its gana, and how padas and the dasha are worked out from it.',
     body='''
<p>The twelve signs divide the sky into broad bands. The nakshatras divide it more finely, into 27 star groups of 13°20′ each. In Vedic astrology the nakshatra of the Moon at birth, the janma nakshatra or birth star, is used for more decisions than the Moon sign itself.</p>
<h2>The full list</h2>
<p>Positions are in the sidereal (Vedic) zodiac. Each nakshatra is 13°20′ wide, so each sign holds two and a quarter of them.</p>
''' + T(['No.', 'Nakshatra', 'Where it sits', 'Ruling planet', 'Gana'], [(str(i + 1), '<strong>%s</strong>' % n[0], n[1], n[2], n[3]) for i, n in enumerate(NAK)]) + '''
<h2>The ruling planets repeat three times</h2>
<p>Look down the ruling planet column. The order is Ketu, Venus, Sun, Moon, Mars, Rahu, Jupiter, Saturn, Mercury, and it runs three times. That is the order of the Vimshottari dasha.</p>
<p>The planet that rules your birth star gives the planetary period you were born in. Someone born with the Moon in Rohini starts life in the Moon’s period, and someone born in Swati starts in Rahu’s. The arithmetic is explained in <a href="/posts/vimshottari-dasha-how-periods-are-calculated.html">how dasha periods are calculated</a>.</p>
<h2>Padas: the four quarters</h2>
<p>Each nakshatra is split into four quarters called padas, each 3°20′ wide. 27 stars with 4 padas each give 108 padas, the same number as the beads on a mala.</p>
<p>A pada is also one division of the Navamsa, the chart read for marriage. The first pada of Ashwini falls in Aries in the Navamsa, the second in Taurus, and so on round the zodiac. So the pada of a planet tells you its sign in that chart.</p>
<p>Padas are also used for naming. Each pada has a syllable, and a child’s name traditionally begins with the syllable of the Moon’s pada. The <a href="/tools/namakshara/">Namakshara tool</a> checks a name against the birth star.</p>
<h2>Gana: three temperaments</h2>
<p>Every nakshatra belongs to one of three groups: Deva, Manushya or Rakshasa. The names mean divine, human and fierce, but they describe temperament, not goodness. Deva stars are counted as gentle, Manushya as practical, and Rakshasa as forceful and independent.</p>
<p>Gana is one of the eight lines of the marriage count and carries 6 of the 36 points.</p>
<h2>What the birth star is used for</h2>
<ul><li><strong>The dasha timeline.</strong> Counted from the Moon’s star and its exact degree.</li><li><strong>Marriage matching.</strong> Tara, Yoni, Gana and Nadi are all taken from the two birth stars.</li><li><strong>Choosing a date (muhurta).</strong> The star of the day is checked against your own.</li><li><strong>Naming.</strong> The first syllable of a name.</li><li><strong>Reading any planet more finely.</strong> A planet in a sign is coloured by the star it sits in and by that star’s ruler. KP astrology builds its whole method on this.</li></ul>
<h2>The three junction points</h2>
<p>At three places a nakshatra ends exactly where a sign ends: Ashlesha and Cancer, Jyeshtha and Scorpio, Revati and Pisces. In each case a water sign gives way to a fire sign. These junctions are called gandanta. A Moon or rising degree within a degree or so of one is read with extra care, and the birth time is checked closely.</p>
<h2>How to find your nakshatra</h2>
<p>You need your date of birth and, on most days, your birth time, because the Moon moves through a star in about a day. The <a href="/tools/moon-sign-nakshatra/">Moon sign and nakshatra calculator</a> shows your star, its pada and its ruling planet.</p>
<h2>Common questions</h2>
<h3>Are there 27 or 28 nakshatras?</h3>
<p>Twenty-seven are used for the dasha and for matching. A 28th, Abhijit, appears in some muhurta rules and sits inside the span of Uttara Ashadha and Shravana.</p>
<h3>Is a Rakshasa gana star bad?</h3>
<p>No. It describes a forceful, independent temperament. Many capable and kind people are born under these stars.</p>
<h3>Is the nakshatra the same as the Moon sign?</h3>
<p>No. The Moon sign is the 30-degree sign the Moon is in. The nakshatra is the 13°20′ star group inside or across it. Two people with the same Moon sign can have different birth stars.</p>
<h3>Do other planets have nakshatras too?</h3>
<p>Yes. Every planet and the rising degree sit in a nakshatra. “Your nakshatra” on its own means the Moon’s.</p>
'''),

dict(slug='saturn-in-aries-2027-dates-by-moon-sign', seo='Saturn in Aries 2027: dates and effects by Moon sign', badge='Saturn', date='2026-12-22', focus=(1,),
     title='Saturn enters Aries in 2027: the dates and what changes for each Moon sign',
     desc='Saturn moves from Pisces into Aries on 3 June 2027 and steps back on 20 October. The dates, who starts and ends Sade Sati, and the house Saturn enters for each rising sign.',
     body='''
<p>Saturn changes sign only once in about two and a half years, so each change is watched closely. In 2027 it leaves Pisces for Aries, and it does so in two steps.</p>
<h2>The dates</h2>
''' + T(['From', 'To', 'Saturn is in'], [('Now', '3 June 2027', 'Pisces'), ('3 June 2027', '20 October 2027', 'Aries'), ('20 October 2027', 'February 2028', 'Pisces again (retrograde)'), ('February 2028', 'August 2029', 'Aries')]) + '''
<p>These are sidereal dates, as used in Vedic astrology. Western astrology uses a different zodiac and gives different dates.</p>
<p>The step back in October happens because Saturn turns retrograde each year. Seen from the Earth it slides backward for a few months, and in 2027 that takes it over the sign boundary.</p>
<h2>Saturn in Aries</h2>
<p>Aries is ruled by Mars, and it is the sign where Saturn is counted as weakest (debilitated). Saturn stands for patience, structure and slow work. Aries is quick, direct and impatient. The traditional reading is of friction between the two: plans that demand speed while circumstances demand waiting.</p>
<p>A weak Saturn in transit is not a prediction of hardship for everyone. Its effect on you depends on what Saturn rules in your chart and on the houses involved.</p>
<h2>What changes for Sade Sati</h2>
<p>Sade Sati is counted from the Moon sign: Saturn in the sign before it, in it, and in the sign after it.</p>
''' + T(['Your Moon sign', 'Until 3 June 2027', '3 June to 20 October 2027', 'From February 2028'], [('Aquarius', 'Third phase', 'Out of Sade Sati', 'Out of Sade Sati'), ('Pisces', 'Second phase', 'Third phase', 'Third phase'), ('Aries', 'First phase', 'Second phase', 'Second phase'),
        ('Taurus', 'Not in Sade Sati', 'First phase', 'First phase')]) + '''
<p>Between 20 October 2027 and February 2028 Saturn is back in Pisces, so the left-hand column applies again for those months.</p>
<p>The shorter two-and-a-half-year passages (dhaiya) move as well. While Saturn is in Pisces they fall on Sagittarius and Leo Moons. When Saturn is in Aries they fall on Capricorn and Virgo Moons.</p>
<p>The whole year for each sign is on the <a href="/horoscope-2027/">2027 by Moon sign</a> pages.</p>
<p>For the exact dates of your own cycles, use the <a href="/tools/sade-sati/">Sade Sati calculator</a>. For what the phases mean, read <a href="/posts/sade-sati-phases-dates-meaning.html">Sade Sati explained</a>.</p>
<h2>The house Saturn enters, by rising sign</h2>
<p>A transit is read from the rising sign as well as from the Moon. This is the house Saturn moves into when it enters Aries.</p>
''' + T(['Rising sign', 'Saturn enters your', 'The area it presses on'], [('Aries', '1st house', 'Yourself and your daily routine'), ('Taurus', '12th house', 'Expenses, sleep, foreign places'), ('Gemini', '11th house', 'Income and networks. One of Saturn’s better houses'),
        ('Cancer', '10th house', 'Career and responsibility'), ('Leo', '9th house', 'Father, teachers, long journeys'), ('Virgo', '8th house', 'Sudden change, shared money'),
        ('Libra', '7th house', 'Marriage and partnerships'), ('Scorpio', '6th house', 'Work, service and daily routines. One of Saturn’s better houses'), ('Sagittarius', '5th house', 'Children, study, decisions'),
        ('Capricorn', '4th house', 'Home, mother, property'), ('Aquarius', '3rd house', 'Effort, siblings, skills. One of Saturn’s better houses'), ('Pisces', '2nd house', 'Family and savings')]) + '''
<p>Classically Saturn does best in transit through the 3rd, 6th and 11th places, where steady effort is rewarded. The texts count this from the Moon, and many astrologers read it from the rising sign as well.</p>
<h2>How to read this for yourself</h2>
<ol><li>Find your Moon sign and rising sign. The <a href="/tools/moon-sign-nakshatra/">Moon sign calculator</a> gives both.</li><li>Note the house from the table above, and whether you are entering or leaving Sade Sati.</li><li>Check your running period. A transit acts through the dasha you are in. The same Saturn transit lands very differently in a Saturn period and in a Venus period.</li></ol>
<p>A transit shows where the pressure falls. What comes of it is read from your own chart, which is what the <a href="/dasha-transit-reading.html">Year ahead 2027 report</a> does month by month.</p>
<h2>Common questions</h2>
<h3>Is Saturn in Aries bad for Aries people?</h3>
<p>For an Aries Moon it is the middle of Sade Sati, which is a demanding stretch. For Aries rising it is Saturn in the 1st house, which traditionally asks for discipline in daily routine. Neither is a verdict.</p>
<h3>Why are there two dates for the change?</h3>
<p>Saturn enters Aries in June 2027, moves backward into Pisces in October, and returns to Aries in February 2028. Both entries are real.</p>
<h3>Does my Sade Sati end in June 2027 if my Moon is in Aquarius?</h3>
<p>It pauses in June, resumes for a few months from 20 October, and ends fully in February 2028.</p>
'''),
dict(slug='ketu-venus-dasha-and-venus-ketu-dasha', seo='Ketu Venus dasha and Venus Ketu dasha: duration and effects', badge='Timing', date='2026-12-22',
     title='Ketu–Venus and Venus–Ketu dasha: how long each lasts and how it is read',
     desc='Ketu Mahadasha Venus Antardasha and Venus Mahadasha Ketu Antardasha both last 1 year 2 months. Where each falls, how tradition reads it, and what decides the result.',
     body='''
<p>Two different periods share these two planets, and they are easy to mix up. <strong>Ketu–Venus</strong> is the Venus sub-period (antardasha) inside Ketu’s main period (mahadasha). <strong>Venus–Ketu</strong> is the Ketu sub-period inside Venus’s main period. Neither is the same as the handover from Ketu Mahadasha to Venus Mahadasha, which is covered in <a href="/posts/ketu-mahadasha-to-venus-mahadasha.html">Ketu to Venus Mahadasha transition</a>.</p>
<h2>How long each one lasts</h2>
''' + T(['Period', 'Where it falls', 'Length'], [
    ('Ketu–Venus', 'Second sub-period of the 7-year Ketu Mahadasha, straight after Ketu–Ketu', '1 year 2 months'),
    ('Venus–Ketu', 'Ninth and last sub-period of the 20-year Venus Mahadasha, after Venus–Mercury', '1 year 2 months')]) + '''
<p>The length comes from one formula used for every sub-period in the Vimshottari system: the years of the main planet, multiplied by the years of the sub-period planet, divided by 120. Ketu has 7 years and Venus has 20, so 7 × 20 ÷ 120 gives 1.1667 years, which is 1 year 2 months. The formula gives the same answer whichever of the two is the main planet, so the two periods are equal in length.</p>
<p>What comes before and after:</p>
<ul><li>Ketu–Ketu, the opening of Ketu Mahadasha, lasts about 4 months 27 days. Ketu–Venus follows it, and Ketu–Sun comes next.</li>
<li>Venus–Ketu closes the 20 years of Venus. The Sun’s Mahadasha begins right after it, with Sun–Sun, which lasts about 3 months 18 days.</li></ul>
<p>The full method is in <a href="/posts/vimshottari-dasha-how-periods-are-calculated.html">how Vimshottari periods are calculated</a>.</p>
<h2>Ketu Mahadasha, Venus Antardasha</h2>
<p>In Vedic astrology the main planet sets the tone of the years, and the sub-period planet brings its own subjects forward inside that tone. Ketu is traditionally linked with detachment, endings and turning inward. Venus is linked with relationships, comfort, beauty and the arts.</p>
<p>So Ketu–Venus is traditionally read as a stretch when Venus subjects come up inside a period whose mood is withdrawal. Questions about a relationship, about comfort at home, or about what you actually enjoy tend to surface. Ketu adds its usual doubt: is this what I want, or what I was used to wanting?</p>
<h2>Venus Mahadasha, Ketu Antardasha</h2>
<p>Venus–Ketu is the last chapter of Venus’s 20 years. Tradition reads it as a winding down. Ketu’s detachment arrives inside a long period that was about building, enjoying and relating, so people often look again at what those years gave them and what they are ready to leave behind before the Sun’s period begins.</p>
<p>It is the end of one long period, and the Sun’s period that follows has a different character. That alone makes it feel like a junction.</p>
<h2>What decides the result in your chart</h2>
<p>A period name says whose turn it is. It does not say what the planets will do for you. These are the things an astrologer checks:</p>
<ul><li><strong>The houses.</strong> Where Venus and Ketu sit, and which houses Venus rules from your rising sign.</li>
<li><strong>Ketu’s sign lord.</strong> Ketu is traditionally read through the planet that rules the sign it sits in, and through any planet joined with it.</li>
<li><strong>Their position from each other.</strong> A classical rule of thumb: a sub-period is smoother when its planet sits in an angle or a trine from the main planet, and more strained when it sits 6th, 8th or 12th from it.</li>
<li><strong>The strength of Venus.</strong> Venus is exalted in Pisces, in its own signs in Taurus and Libra, and debilitated in Virgo. Its place in the navamsha (D9) chart is checked too.</li>
<li><strong>Transits.</strong> Where Saturn and Jupiter are moving during those 14 months.</li></ul>
<p>More on this is in <a href="/posts/how-to-judge-mahadasha-results-from-d1-d9-and-transit.html">how a mahadasha is judged</a>. To see which sub-period you are in today, use the <a href="/tools/moon-sign-nakshatra/">Moon sign, nakshatra and dasha calculator</a>. If you want this period read in your own chart, you can <a href="/one-question/">ask one question</a>.</p>
<h2>Common questions</h2>
<h3>How long is Ketu Mahadasha Venus Antardasha?</h3>
<p>1 year 2 months. It is the second sub-period of Ketu Mahadasha.</p>
<h3>How long is Venus Mahadasha Ketu Antardasha?</h3>
<p>1 year 2 months. It is the ninth and last sub-period of Venus Mahadasha.</p>
<h3>Is Venus–Ketu a bad period?</h3>
<p>Not by itself. In Vedic astrology no period is good or bad by name. The result depends on where Venus and Ketu sit in your chart, the houses Venus rules, and how the two are placed from each other.</p>
<h3>What comes after Venus Mahadasha Ketu Antardasha?</h3>
<p>The Sun’s Mahadasha, which lasts 6 years. It opens with Sun–Sun, about 3 months 18 days.</p>
<h3>Is Ketu–Venus the same as the Ketu to Venus transition?</h3>
<p>No. Ketu–Venus is a 14-month sub-period near the start of Ketu Mahadasha. The transition is the end of the whole Ketu period, more than five years later, when Venus Mahadasha begins.</p>
'''),
dict(slug='leo-in-12th-house-vedic-astrology', seo='Leo in the 12th house: meaning in Vedic astrology', badge='Houses', date='2026-12-22', focus=(12,),
     title='Leo in the 12th house: what it means in Vedic astrology',
     desc='Leo in the 12th house happens for Virgo rising and makes the Sun your 12th lord. What it means in Vedic astrology and how the Sun’s placement changes it.',
     body='''
<p>If Leo is your 12th house, your rising sign (lagna) is Virgo. Vedic astrology counts one sign per house, so with Virgo in the 1st house Leo is always the 12th. That one fact tells you something specific: the Sun, which rules Leo, is the lord of your 12th house.</p>
<h2>What the 12th house stands for</h2>
<p>In Vedic astrology the 12th house covers what leaves or lies far away: expenses and giving, foreign lands and long journeys, retreat and solitude, and in the end letting go, which the tradition calls moksha. It is one of three houses (the 6th, 8th and 12th) that astrologers handle with care, because they deal with loss, effort and change.</p>
<h2>What Leo adds</h2>
<p>Leo is a fixed fire sign. It holds the birth stars Magha and Purva Phalguni, and the first quarter of Uttara Phalguni. Its subjects are the Sun’s subjects: dignity, authority, recognition and the father.</p>
<p>Put those in the 12th house and tradition reads a quiet kind of recognition. People with this placement often do their best work out of view: behind the scenes, inside large institutions, in another city or country, or in spiritual and charitable settings. The wish to be seen is there, as with every Leo placement, but the house keeps it private. Many describe a feeling that their effort is noticed late.</p>
<p>The same placement is traditionally linked with foreign places and with success away from the birthplace.</p>
<h2>The Sun decides it</h2>
<p>A sign in a house is only the outline. The planet that rules the sign fills it in. For Virgo rising, look at where the Sun sits:</p>
''' + T(['Sun’s sign', 'House for Virgo rising', 'Note'], [
    ('Virgo', '1st', ''), ('Libra', '2nd', 'The Sun is debilitated in Libra'), ('Scorpio', '3rd', ''), ('Sagittarius', '4th', ''), ('Capricorn', '5th', ''),
    ('Aquarius', '6th', '12th lord in the 6th: Vimala yoga'), ('Pisces', '7th', ''), ('Aries', '8th', 'The Sun is exalted in Aries. 12th lord in the 8th: Vimala yoga'),
    ('Taurus', '9th', ''), ('Gemini', '10th', ''), ('Cancer', '11th', ''), ('Leo', '12th', 'The Sun is in its own sign. 12th lord in the 12th: Vimala yoga')]) + '''
<p>Vimala yoga is a classical combination: the lord of the 12th house placed in the 6th, 8th or 12th. Tradition reads it as one hard house looking after another, and links it with independence and with keeping what one earns. Like every yoga, it needs the rest of the chart to support it.</p>
<p>Wherever the Sun sits, its house shows where 12th-house subjects, such as distance, expense or retreat, enter your life. Planets joined with the Sun or aspecting it change the reading again.</p>
<h2>Planets in Leo in your 12th house</h2>
<p>A planet placed in Leo works through the Sun and brings the houses it rules into the 12th. For Virgo rising, Mercury rules the 1st and 10th houses, Venus the 2nd and 9th, Mars the 3rd and 8th, Jupiter the 4th and 7th, Saturn the 5th and 6th, and the Moon the 11th. Each one in the 12th is read through those houses.</p>
<h2>Three common misreadings</h2>
<ul><li><strong>“Leo in the 12th means no confidence.”</strong> It describes where recognition comes from. It says nothing about ability.</li>
<li><strong>“The 12th house is only loss.”</strong> It is also the house of foreign lands, retreat and spiritual life.</li>
<li><strong>“My Western chart shows Leo somewhere else.”</strong> Vedic astrology uses the sidereal zodiac and whole-sign houses, so the two charts often differ.</li></ul>
<p>Leo in every other house is covered in <a href="/posts/leo-in-all-12-houses-vedic-astrology.html">Leo in all 12 houses</a>, and the Sun house by house in <a href="/posts/sun-in-12-houses-vedic-astrology.html">Sun in the 12 houses</a>. To check your rising sign, the <a href="/tools/five-minute-kundli/">free kundli</a> works it out from your birth details.</p>
<h2>Common questions</h2>
<h3>Which rising sign has Leo in the 12th house?</h3>
<p>Virgo rising. With Virgo in the 1st house, Leo is the 12th.</p>
<h3>Who rules the 12th house when Leo is there?</h3>
<p>The Sun. Its sign, house and strength in your chart decide how the 12th house behaves.</p>
<h3>Is Leo in the 12th house bad?</h3>
<p>Not by itself. In Vedic astrology a sign in a house is neither good nor bad. The Sun’s placement decides the result, and the Sun in the 6th, 8th or 12th forms Vimala yoga for Virgo rising.</p>
<h3>Does Leo in the 12th house mean living abroad?</h3>
<p>The 12th is one of the houses read for foreign lands, so the link is traditional. Settling abroad is judged from several factors together, and no single placement decides it.</p>
<h3>What if the Sun itself is in Leo in the 12th house?</h3>
<p>The Sun is then in its own sign, and as 12th lord in the 12th it forms Vimala yoga. Tradition reads this as a strong 12th house.</p>
'''),
dict(slug='venus-mahadasha-to-sun-mahadasha', seo='Venus to Sun Mahadasha transition: what changes and when', badge='Timing', date='2026-12-22',
     title='What happens when Venus Mahadasha ends and Sun Mahadasha begins',
     desc='After Venus Mahadasha (20 years) comes Sun Mahadasha (6 years). The sub-periods on each side, the age it happens at by birth star, and how tradition reads the change.',
     body='''
<p>Venus runs the longest period in the Vimshottari system, twenty years. The Sun runs the shortest, six. So the handover from Venus to the Sun is a change of pace as much as a change of subject, and people often search for it a year or two before it arrives.</p>
<h2>Venus to Sun at a glance</h2>
''' + T(['', ''], [('<strong>Order of periods</strong>', 'Venus, 20 years. Then the Sun, 6 years. Then the Moon, 10 years.'), ('<strong>Last sub-period of Venus</strong>', 'Venus–Ketu, 1 year 2 months.'),
                   ('<strong>First sub-period of the Sun</strong>', 'Sun–Sun, about 3 months 18 days.'), ('<strong>Dasha sandhi</strong>', 'The junction: the closing months of Venus and the opening months of the Sun.')]) + '''
<p>The age at which the Sun’s period starts depends on the Moon’s birth star, because that star decides which period you are born into.</p>
''' + T(['Moon’s birth star is ruled by', 'Birth stars', 'Sun Mahadasha starts between ages'], [('Venus', 'Bharani, Purva Phalguni, Purva Ashadha', '0 and 20'), ('Ketu', 'Ashwini, Magha, Mula', '20 and 27'),
        ('Mercury', 'Ashlesha, Jyeshtha, Revati', '27 and 44'), ('Saturn', 'Pushya, Anuradha, Uttara Bhadrapada', '44 and 63'), ('Jupiter', 'Punarvasu, Vishakha, Purva Bhadrapada', '63 and 79')]) + '''
<p>Your own dates are in the free <a href="/tools/moon-sign-nakshatra/">Moon sign, nakshatra and dasha calculator</a>.</p>
<h2>How tradition reads the change</h2>
<p>In Vedic astrology Venus is linked with relationships, comfort, enjoyment and the arts. The Sun is linked with the self, authority, the father, recognition and duty. The handover is traditionally read as a move from what you enjoy and whom you are with, toward who you are and what you are responsible for.</p>
<p>The classical friendship table also counts Venus and the Sun as unfriendly to each other. That is one reason astrologers treat this junction as a real change of direction, and not a smooth continuation.</p>
<p>The six years of the Sun then run through nine sub-periods:</p>
''' + T(['Sub-period', 'Length'], [('Sun–Sun', '3 months 18 days'), ('Sun–Moon', '6 months'), ('Sun–Mars', '4 months 6 days'), ('Sun–Rahu', '10 months 24 days'), ('Sun–Jupiter', '9 months 18 days'),
                                   ('Sun–Saturn', '11 months 12 days'), ('Sun–Mercury', '10 months 6 days'), ('Sun–Ketu', '4 months 6 days'), ('Sun–Venus', '1 year')]) + '''
<h2>What decides the result in your chart</h2>
<p>A period name says whose turn it is. What the Sun does for you depends on your own chart:</p>
<ul><li><strong>The house the Sun rules and the house it sits in</strong>, counted from your rising sign. The Sun rules Leo, so the house Leo occupies comes forward.</li>
<li><strong>The Sun’s strength.</strong> It is exalted in Aries, in its own sign in Leo, and debilitated in Libra. Its place in the navamsha (D9) chart is checked too.</li>
<li><strong>Planets joined with the Sun</strong> or aspecting it. A planet very close to the Sun is called combust, and that changes the reading of both.</li>
<li><strong>Transits</strong> of Saturn and Jupiter during the six years.</li></ul>
<p>The method is set out in <a href="/posts/how-to-judge-mahadasha-results-from-d1-d9-and-transit.html">how a mahadasha is judged</a>. The handover before this one is covered in <a href="/posts/ketu-mahadasha-to-venus-mahadasha.html">Ketu to Venus Mahadasha</a>, and the last sub-period of Venus in <a href="/posts/ketu-venus-dasha-and-venus-ketu-dasha.html">Venus–Ketu dasha</a>. If you want this change read in your own chart, you can <a href="/one-question/">ask one question</a>.</p>
<h2>Common questions</h2>
<h3>What comes after Venus Mahadasha?</h3>
<p>The Sun’s Mahadasha, which lasts 6 years. After the Sun comes the Moon, for 10 years.</p>
<h3>What happens when Venus Mahadasha ends?</h3>
<p>The last sub-period of Venus is Venus–Ketu, 1 year 2 months. When it ends, the Sun’s period opens with Sun–Sun, about 3 months 18 days. Tradition reads the change as a move from Venus subjects, such as relationships and comfort, toward the Sun’s subjects, such as identity, authority and duty.</p>
<h3>Is Sun Mahadasha difficult after Venus?</h3>
<p>Not by itself. No period is good or bad by name. The result depends on the house the Sun rules and sits in for your rising sign, and on its strength.</p>
<h3>How long is Sun Mahadasha?</h3>
<p>Six years. It is the shortest of the nine periods.</p>
<h3>What is the last sub-period of Sun Mahadasha?</h3>
<p>Sun–Venus, which lasts 1 year. After it the Moon’s Mahadasha begins.</p>
'''),
]
