# Search-driven additions to the articles people already find on Google (Search Console, 22 Dec 2026).
# Each entry can set a search title and description, and add one block near the top that answers the exact questions people type.
# Facts here are Vimshottari arithmetic and sign order only; readings stay in the article and in a consultation.
from core import href, e

def T(head, rows):
    return '<div class="tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (''.join('<th>%s</th>' % h for h in head), ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows))

ORD = ['1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th', '10th', '11th', '12th']
RISING_FOR_LEO = ['Leo', 'Cancer', 'Gemini', 'Taurus', 'Aries', 'Pisces', 'Aquarius', 'Capricorn', 'Sagittarius', 'Scorpio', 'Libra', 'Virgo']   # rising sign that puts Leo in the 1st ... 12th house

BOOST = {
'ketu-mahadasha-to-venus-mahadasha': dict(
    seo='Ketu to Venus Mahadasha transition: what changes and when',
    desc='After Ketu Mahadasha (7 years) comes Venus Mahadasha (20 years). How the Ketu to Venus transition and dasha sandhi feel, and what in your chart decides it.',
    id='ketu-to-venus-at-a-glance', head='Ketu to Venus at a glance',
    html=lambda: T(['', ''], [
        ('<strong>Order of periods</strong>', 'Ketu, 7 years. Then Venus, 20 years. Then the Sun, 6 years.'),
        ('<strong>Last sub-period of Ketu</strong>', 'Ketu–Mercury, about 11 months 27 days.'),
        ('<strong>First sub-period of Venus</strong>', 'Venus–Venus, 3 years 4 months.'),
        ('<strong>Dasha sandhi</strong>', 'The junction of the two periods: the closing months of Ketu and the opening months of Venus.')])
      + '<p>The age at which Venus Mahadasha starts depends on the Moon’s birth star (nakshatra), because that star decides which period you are born into.</p>'
      + T(['Moon’s birth star is ruled by', 'Birth stars', 'Venus Mahadasha starts between ages'], [
        ('Ketu', 'Ashwini, Magha, Mula', '0 and 7'), ('Mercury', 'Ashlesha, Jyeshtha, Revati', '7 and 24'), ('Saturn', 'Pushya, Anuradha, Uttara Bhadrapada', '24 and 43'),
        ('Jupiter', 'Punarvasu, Vishakha, Purva Bhadrapada', '43 and 59'), ('Rahu', 'Ardra, Swati, Shatabhisha', '59 and 77'), ('Mars', 'Mrigashira, Chitra, Dhanishta', '77 and 84')])
      + '<p>Your own dates are in the free <a href="%s">Moon sign, nakshatra and dasha calculator</a>.</p>' % href('tools/moon-sign-nakshatra/'),
    faqs=lambda: [
        ('What comes after Ketu Mahadasha?', 'Venus Mahadasha. In the Vimshottari system Ketu runs for 7 years and is always followed by Venus, which runs for 20 years. After Venus comes the Sun, for 6 years.'),
        ('What happens when Ketu Mahadasha ends?', 'The last sub-period of Ketu is Ketu–Mercury, about 11 months 27 days. When it ends, Venus Mahadasha opens with Venus–Venus, which lasts 3 years 4 months. In Vedic astrology the change is read as a move from Ketu’s detachment toward Venus themes such as relationships and comfort. How it goes depends on where Venus sits in your own chart.'),
        ('What is dasha sandhi between Ketu and Venus?', 'Dasha sandhi means the junction of two main periods. The closing months of Ketu and the opening months of Venus are treated as a transition zone, and traditions differ on its exact length. It is traditionally seen as an unsettled stretch, so many astrologers suggest not rushing large commitments during it.'),
        ('Is Ketu–Venus antardasha the same as this transition?', 'No. Ketu–Venus is a sub-period inside Ketu Mahadasha that lasts 1 year 2 months. The transition is the end of the whole 7-year Ketu period and the start of the 20-year Venus period. <a href="%s">Ketu–Venus and Venus–Ketu sub-periods are explained here</a>.' % href('posts/ketu-venus-dasha-and-venus-ketu-dasha.html'))]),
'leo-in-all-12-houses-vedic-astrology': dict(
    seo='Leo in all 12 houses: meaning of each house (Vedic astrology)',
    desc='Leo in each of the 12 houses in Vedic astrology, from the 1st to the 12th: what it means, which rising sign puts Leo there, and what the Sun decides.',
    id='which-house-is-leo-in-your-chart', head='Which house is Leo in your chart?',
    html=lambda: '<p>Leo is the 5th sign of the zodiac and is ruled by the Sun. In the natural zodiac it matches the 5th house. In your own chart, the house Leo occupies is counted from your rising sign (lagna).</p>'
      + T(['Your rising sign', 'Leo is your', 'Read'], [(RISING_FOR_LEO[i], ORD[i] + ' house', '<a href="#leo-in-the-%s-house">Leo in the %s house</a>' % (ORD[i], ORD[i])) for i in range(12)])
      + '<p>Not sure of your rising sign? The <a href="%s">free kundli</a> shows it from your birth details.</p>' % href('tools/five-minute-kundli/'),
    faqs=lambda: [
        ('Which house does Leo rule?', 'Leo is the 5th sign, so in the natural zodiac it corresponds to the 5th house of children, creativity and intelligence. In your own chart Leo falls in the house counted from your rising sign: the 1st for Leo rising, the 12th for Virgo rising, and so on.'),
        ('Who is the lord of Leo in Vedic astrology?', 'The Sun (Surya). Leo is the only sign the Sun rules. Whichever house Leo occupies in your chart, the Sun’s placement and strength decide how that house behaves.'),
        ('What does Leo in the 12th house mean?', 'It happens for Virgo rising and makes the Sun the lord of the 12th house. In Vedic astrology the 12th house stands for expenses, foreign lands, solitude and letting go, so Leo here is traditionally read as recognition that comes quietly: behind the scenes, or away from the birthplace. <a href="%s">Leo in the 12th house is covered in full here</a>.' % href('posts/leo-in-12th-house-vedic-astrology.html'))]),
'why-rahu-makes-you-obsessive': dict(
    seo='Why Rahu makes you obsessive: Rahu and the mind in Vedic astrology',
    desc='Why Rahu is linked with obsession in Vedic astrology: how it magnifies desire, what Rahu Mahadasha feels like, and how the pattern matures with awareness.'),
'sun-and-venus-in-1st-house': dict(
    seo='Sun and Venus conjunction in the 1st house: Vedic astrology',
    desc='Sun and Venus together in the 1st house (lagna) in Vedic astrology: charm, self-image, relationships, combust Venus, and what changes the result in a chart.'),
'why-saturn-creates-emotional-isolation': dict(seo='Why Saturn creates emotional isolation (Vedic astrology)'),
'venus-in-8th-house-love-intimacy-health-transit': dict(seo='Venus in the 8th house: love, intimacy and transit effects', h1='Venus in the 8th House: Love, Intimacy and Transit Effects'),
'venus-in-houses-relationship-style': dict(seo='Venus in the 12 houses: relationship style and transits'),
}
