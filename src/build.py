# Shambhavaa: every page of the site. Text lives here; layout lives in core.py and site.css.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
import core
S = os.path.join(ROOT, 'src')
REVIEWS = json.load(open(os.path.join(S, 'reviews.json'), encoding='utf-8'))
ASK = wa('Namaste, I have a question before I book.')
ORG = {'@context': 'https://schema.org', '@type': 'ProfessionalService', 'name': 'Shambhavaa', 'url': SITE, 'image': SITE + 'img/share.jpg', 'telephone': '+91 90579 18251',
       'description': 'One-to-one Vedic and KP astrology readings on a call with Arihant Saini.', 'areaServed': 'Worldwide', 'availableLanguage': ['English', 'Hindi'],
       'founder': {'@type': 'Person', 'name': 'Arihant Saini', 'jobTitle': 'Vedic and KP astrologer', 'url': SITE + 'about.html'},
       'sameAs': ['https://www.threads.net/@myself_arihant', 'https://shambhavaa.blog']}
# Profiles that are already linked in the footer. Search engines and AI assistants use these to tie the name to one person.
# Each was opened and checked on 22 Dec 2026: it exists, it is his, and it names Shambhavaa.
SAME = ['https://www.threads.com/@myself_arihant', 'https://www.threads.com/@shambhavaa._', 'https://www.instagram.com/shambhavaa._/', 'https://www.youtube.com/@shambhavaa', 'https://www.youtube.com/@myself_arihant',
        'https://astroseeker.substack.com', 'https://www.tumblr.com/shambhava', 'https://www.quora.com/profile/Arihant-Saini-5', 'https://www.linkedin.com/company/shambhavaa',
        'https://www.threads.com/@shambhavaa_astrovastu', 'https://www.threads.com/@shambhavaa_numerology', 'https://whatsapp.com/channel/0029VbC4J9rJENy0bajwXS1I', 'https://shambhavaa.blog']
FOLLOW = [('https://www.threads.com/@myself_arihant', 'Threads: @myself_arihant'), ('https://www.threads.com/@shambhavaa._', 'Threads: @shambhavaa._'), ('https://www.instagram.com/shambhavaa._/', 'Instagram: @shambhavaa._'),
          ('https://www.youtube.com/@shambhavaa', 'YouTube: @shambhavaa'), ('https://www.youtube.com/@myself_arihant', 'YouTube in Hindi: @myself_arihant'), ('https://whatsapp.com/channel/0029VbC4J9rJENy0bajwXS1I', 'WhatsApp channel'),
          ('https://astroseeker.substack.com', 'Substack: astroseeker'), ('https://www.tumblr.com/shambhava', 'Tumblr: @shambhava'), ('https://www.quora.com/profile/Arihant-Saini-5', 'Quora: Arihant Saini'),
          ('https://www.linkedin.com/company/shambhavaa', 'LinkedIn: Shambhavaa'), ('https://www.threads.com/@shambhavaa_astrovastu', 'Threads, astro-vastu: @shambhavaa_astrovastu'),
          ('https://www.threads.com/@shambhavaa_numerology', 'Threads, numerology: @shambhavaa_numerology'), ('https://shambhavaa.blog', 'Blog: shambhavaa.blog')]
MINE = ['https://www.threads.com/@myself_arihant', 'https://www.youtube.com/@myself_arihant', 'https://www.quora.com/profile/Arihant-Saini-5', 'https://astroseeker.substack.com']   # the profiles in his own name
EMAIL = os.environ.get('CONTACT_EMAIL', '')   # empty until Arihant names the address to show; with it set, the contact page, the facts table and the structured data carry it
KNOWS = ['Vedic astrology', 'Jyotish', 'Kundli reading', 'Vimshottari dasha', 'Kundli matching', 'KP astrology', 'Jaimini astrology', 'Lal Kitab', 'Numerology', 'Astro-vastu', 'Birth time rectification']
_IN = FEES['IN']
OFFERS = [('One question, answered in writing', 'one-question/', _IN['one']), ('Full kundli reading on a call, 30 to 45 minutes', 'vedic-kundli-reading.html', _IN['full']), ('Marriage matching, two charts', 'kundli-matching-consultation.html', _IN['match']),
          ('Manifest with your birth chart', 'manifest/', _IN['manifest']), ('Astro-vastu reading', 'combined/', _IN['vastu']), ('Numerology reading', 'numerology/', _IN['num']), ('Written astrology reports', 'reports/', _IN['reports'])]
ORG.update(sameAs=SAME, knowsAbout=KNOWS, priceRange='₹%s to ₹%s' % (_IN['one'], _IN['match']), paymentAccepted='UPI, Wise, Remitly',
           founder={'@type': 'Person', 'name': 'Arihant Saini', 'jobTitle': 'Vedic and KP astrologer', 'url': SITE + 'about.html', 'sameAs': MINE, 'knowsAbout': KNOWS}, **({'email': EMAIL} if EMAIL else {}),
           hasOfferCatalog={'@type': 'OfferCatalog', 'name': 'Readings', 'itemListElement': [{'@type': 'Offer', 'name': n, 'url': SITE + u, 'price': p.replace(',', ''), 'priceCurrency': 'INR'} for n, u, p in OFFERS]})
_US = FEES['US']
FACTS = [('Who', 'Arihant Saini, Vedic astrologer and founder of Shambhavaa. I do every reading myself.'),
         ('What', 'One-to-one readings from your exact birth details: on a call, or as a written answer or report.'),
         ('Systems', 'Vedic (Parashari) astrology, KP, Jaimini, Lal Kitab, numerology, astro-vastu and astro-psychology.'),
         ('Where', 'Online, for clients in India and abroad. Readings are in English or Hindi.'),
         ('Fees in India', 'One question ₹%s. Full reading ₹%s. Marriage matching ₹%s. Manifest plan ₹%s. Astro-vastu ₹%s. Numerology ₹%s. Written reports from ₹%s.' % (_IN['one'], _IN['full'], _IN['match'], _IN['manifest'], _IN['vastu'], _IN['num'], _IN['reports'])),
         ('Fees abroad', 'In US dollars: one question $%s, one-topic session $%s, full reading $%s, marriage matching $%s, Life Blueprint $%s. The site shows pounds, euros and Australian and Canadian dollars to visitors from those countries.' % (_US['one'], _US['topic'], _US['full'], _US['match'], _US['blueprint'])),
         ('A full reading', 'A 30 to 45 minute call, with a written summary afterwards.'),
         ('Payment', 'UPI in India. Wise or Remitly from other countries. Fees are not refunded.'),
         ('Not offered', 'Guaranteed results, medical, legal or financial advice, or remedies sold through fear. A gemstone or rudraksha is suggested only when the birth chart supports it.'),
         ('Free tools', 'A daily reading by Moon sign, Moon sign and nakshatra, kundli matching out of 36, Sade Sati dates, a 5-minute kundli, a birth time finder, a name check, astro-vastu directions and a gemstone guide. No sign-up, and nothing is stored.'),
         ('Contact', 'WhatsApp +91 90579 18251.' + (' Email %s.' % EMAIL if EMAIL else '')),
         ('Profiles', 'Threads @myself_arihant, @shambhavaa._, @shambhavaa_astrovastu and @shambhavaa_numerology, Instagram @shambhavaa._, YouTube @shambhavaa and @myself_arihant, the Shambhavaa WhatsApp channel, Substack astroseeker, Tumblr @shambhava, Quora (Arihant Saini), LinkedIn (Shambhavaa).')]
def facts(): return sec('<h2>Shambhavaa at a glance</h2><div class="tw" style="margin-top:28px"><table><tbody>%s</tbody></table></div>' % ''.join('<tr><th scope="row" style="white-space:nowrap">%s</th><td>%s</td></tr>' % f for f in FACTS), 'band')
LLMS_HEAD = ('# Shambhavaa\n\n> Shambhavaa is the Vedic astrology practice of Arihant Saini. He gives one-to-one readings, on a call or in writing, from the client’s exact birth details, to clients in India and abroad. '
             'Fees are published on the site. Booking is on the site or on WhatsApp: +91 90579 18251.\n\n## Facts\n\n' + ''.join('- %s: %s\n' % f for f in FACTS).replace('I do every reading myself.', 'He does every reading himself.').replace('your exact', 'the client’s exact')
             + '- Website: https://shambhavaa.com/ . Journal with articles: https://shambhavaa.blog/ .\n\n## Pages\n\n')
AI_BOTS = ['OAI-SearchBot', 'ChatGPT-User', 'GPTBot', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot-Extended', 'meta-externalagent', 'DuckAssistBot', 'MistralAI-User', 'Amazonbot', 'CCBot', 'Bingbot']

TOPICS = [
 dict(id='marriage', path='marriage-astrology-consultation.html', ask='When will I marry?', on=[7, 2, 11], title='7th, 2nd and 11th houses', varga='D9', vname='the marriage chart',
  why='The 7th is the partner, the 2nd is the family you join, and the 11th is the wish coming true.', seo='Marriage timing from your birth chart',
  desc='When will I marry? I read the 7th, 2nd and 11th houses, D9, the KP sub-lord, your dasha and transits, and name the months your chart supports.',
  lede='Marriage timing, read from your own birth chart. You get the months your chart supports, or a plain “not yet”, with the reason.', pic=True,
  houses=[('7th house', 'Your partner, and the marriage itself.'), ('2nd house', 'The family you join.'), ('11th house', 'The wish coming true.')],
  steps=[('Is marriage promised?', 'The 7th house, its lord and the planets in it show whether the chart promises marriage, and what kind of partner it describes. Venus and Jupiter are read alongside as the natural planets of marriage.'),
         ('How strong is the promise?', 'D9, the Navamsa, is the chart read for marriage. A planet that is strong in the birth chart and weak in D9 gives less than it seems to. I read both before I say anything.'),
         ('Yes or no', 'In the KP method the sub-lord of the 7th cusp gives the final answer. When it is linked to the 2nd, 7th or 11th house, marriage is supported. When it is not, you hear that plainly.'),
         ('Which years', 'An event happens only in the period (dasha) of a planet connected with it. I go through your main periods and sub-periods and mark the ones tied to the 7th, 2nd and 11th houses.'),
         ('Which months', 'Inside those years, Saturn and Jupiter both have to touch the 7th house or its lord. Where the period and the two transits overlap, I name the months.')],
  asks=['When will I marry?', 'Is it this person, or someone I have not met?', 'Love marriage or arranged?', 'Why is it getting delayed?', 'I have been told I am Manglik. Is it true?', 'We matched 36 gunas. Is that enough?'],
  no=['Fear about Manglik or Sade Sati.', 'A reading of another person’s chart without their consent.', 'A guarantee. Astrology is guidance, and the decision stays yours.'],
  faq=[('I have been told I am Manglik. Is that bad?', 'It depends on the whole chart. Several placements cancel or soften it, and I check those before I say anything.'),
       ('Can you tell me if one particular person will marry me?', 'I read your own chart for when marriage is supported. To read the two of you together I need both sets of birth details and the other person’s consent. That is the marriage matching reading.'),
       ('We matched 36 gunas. Is that enough?', 'Guna matching compares only the Moon’s star in the two charts. It is a start. A full match also reads the 7th house, D9 and the running periods of both people.')],
  fits=[('One question', 'one-question/', 'one', '“When will I marry?” answered in writing, with its timing.'), ('Full reading', 'vedic-kundli-reading.html', 'full', 'Marriage along with career, money and the period you are in. A 30 to 45 minute call.'), ('Marriage matching', 'kundli-matching-consultation.html', 'match', 'For two people. Both charts read side by side, live.')],
  quote=3),
 dict(id='job', path='career-astrology-consultation.html', ask='Should I change jobs?', on=[10, 6, 2], title='10th, 6th and 2nd houses', varga='D10', vname='the career chart',
  why='The 10th is your career, the 6th is daily work, and the 2nd is the money it brings.', seo='Career astrology: job change, promotion and timing',
  desc='Should I change jobs? I read the 10th, 6th and 2nd houses, D10, the KP sub-lord, your dasha and transits, and tell you when a change is supported.',
  lede='Career questions, read from your own birth chart: whether to move, when a change is supported, and what kind of work the chart backs.',
  houses=[('10th house', 'Your career and your standing.'), ('6th house', 'Daily work and service.'), ('2nd house', 'The money it brings.')],
  steps=[('What the chart promises', 'The 10th house, its lord and the planets in it show the kind of work and the standing you can reach. The 6th shows service and routine, and the 2nd and 11th show income. Saturn, the Sun and Mercury are read as the natural planets of work, authority and skill.'),
         ('How strong it is', 'D10, the Dasamsa, is the chart read for career. It changes about every twelve minutes of birth time, which is why an exact time matters for this question.'),
         ('Stay or move', 'In the KP method the sub-lord of the 10th cusp decides. Links to the 2nd, 6th, 10th and 11th houses hold or raise a job. Links to the 5th and 9th point to leaving one.'),
         ('Which years', 'A change comes in the period (dasha) of a planet tied to those houses. I mark the periods that support a rise, a change or a pause.'),
         ('Which months', 'Saturn and Jupiter both touching the 10th house or its lord narrow a year down to months.')],
  asks=['Should I change jobs now, or wait?', 'When is a promotion or a raise supported?', 'A job, or my own business?', 'What kind of work suits my chart?', 'I lost my job. When does it pick up?', 'Is a move abroad for work shown?'],
  no=['A job title picked for you. The chart shows the kind of work, and you choose.', 'An instruction to resign. You hear what is supported and when.', 'A guarantee. Astrology is guidance, and the decision stays yours.'],
  faq=[('Can astrology tell me which career to choose?', 'It shows what your chart supports: working alone or with people, technical or creative work, service or business. It does not hand you a job title.'),
       ('My birth time is approximate. Does that matter?', 'For career, yes. The career chart changes about every twelve minutes. If your time is rough, I can narrow it from dated events in your life first.'),
       ('Will you tell me to quit?', 'No. I tell you what the chart supports and in which months. What you do with that is your decision.')],
  fits=[('One question', 'one-question/', 'one', 'One career question answered in writing, with its timing.'), ('Full reading', 'vedic-kundli-reading.html', 'full', 'Career along with money, marriage and the period you are in. A 30 to 45 minute call.')],
  quote=1),
 dict(id='money', path='money/index.html', ask='When does money get easier?', on=[2, 11], title='2nd and 11th houses', varga='D2', vname='the wealth chart',
  why='The 2nd is what you keep. The 11th is what comes in.', seo='Money and finances in your birth chart',
  desc='When does money get easier? I read the 2nd and 11th houses, D2, the KP sub-lords, your dasha and transits, and show the periods that build or drain money.',
  lede='Money questions, read from your own birth chart: when income rises, why it does not stay, and which periods build or drain.',
  houses=[('2nd house', 'What you keep: savings and family money.'), ('11th house', 'What comes in: income and gains.')],
  steps=[('What the chart promises', 'The 2nd house shows what you hold, the 11th what you earn. The 6th, 8th and 12th show debt, sudden change and spending. Jupiter is read as the natural planet of wealth.'),
         ('How strong it is', 'D2, the Hora chart, is read for wealth. It shows whether money that comes in is likely to stay.'),
         ('Build or drain', 'In the KP method the sub-lords of the 2nd and 11th cusps decide. Links to the 2nd, 6th, 10th and 11th houses build money. Links to the 8th and 12th show it leaving.'),
         ('Which years', 'Each period (dasha) favours earning, saving or spending. I mark which is which for the next several years.'),
         ('Which months', 'Saturn and Jupiter moving over the 2nd and 11th houses and their lords pick out the stronger and weaker months.')],
  asks=['When will my income rise?', 'Why does money come and not stay?', 'When does this debt clear?', 'Is this a period to build, or to hold?', 'Will money that is stuck come back?', 'Salary or business income?'],
  no=['Financial advice. I read timing; where you put money is for you and a qualified adviser.', 'Lottery, betting or trading tips.', 'A promise that a stone or a ritual will bring money.'],
  faq=[('Is this financial advice?', 'No. It is a reading of timing in your chart. Decisions about investing, borrowing or selling are yours, with a qualified adviser if you need one.'),
       ('Will a gemstone fix my finances?', 'No stone is suggested unless your chart supports it, free remedies come first, and nothing is promised from wearing one.'),
       ('Can you see a windfall?', 'I do not predict lottery or betting results. I can show the periods when gains are better supported and the ones that call for care.')],
  fits=[('One question', 'one-question/', 'one', 'One money question answered in writing, with its timing.'), ('Full reading', 'vedic-kundli-reading.html', 'full', 'Money along with career, marriage and the period you are in. A 30 to 45 minute call.')]),
 dict(id='abroad', path='moving-abroad/index.html', ask='Will I move abroad?', on=[12, 9, 3], title='12th, 9th and 3rd houses', varga='D4', vname='the chart of where you live',
  why='The 12th is life far from home, the 9th is long journeys, and the 3rd is the move itself.', seo='Moving abroad in your birth chart: will it happen and when',
  desc='Will I move abroad? I read the 12th, 9th and 3rd houses, the KP sub-lord, your dasha and transits, and tell you whether and when a move is supported.',
  lede='Moving or settling abroad, read from your own birth chart: whether it is shown, when it is supported, and whether you stay.',
  houses=[('12th house', 'Life far from home.'), ('9th house', 'Long journeys.'), ('3rd house', 'The move itself.')],
  steps=[('Is a move shown?', 'The 12th, 9th and 3rd houses and their lords show a life away from the birthplace. The 4th house is home: when it pulls strongly, people return. Rahu is read as the natural planet of foreign places.'),
         ('How strong it is', 'D4 is read for where you live. It shows whether a move is a visit, a long stay or a settlement.'),
         ('Go or stay', 'In the KP method the sub-lord of the 12th cusp decides. Links to the 3rd, 9th and 12th houses support going. Links to the 2nd, 4th and 11th bring a person back home.'),
         ('Which years', 'A move happens in the period (dasha) of a planet tied to the 3rd, 9th or 12th house. I mark those periods.'),
         ('Which months', 'Saturn and Jupiter crossing those houses or their lords narrow the year down to months.')],
  asks=['Will I move abroad at all?', 'When is the move supported?', 'Will I settle there or come back?', 'Study abroad or work abroad?', 'My application was refused. Should I try again, and when?', 'Is my family’s move shown too?'],
  no=['A visa result. That decision belongs to the authorities.', 'Immigration or legal advice.', 'A country picked for you. I read timing and direction, and you choose.'],
  faq=[('Can you say if my visa will be approved?', 'I read whether and when your chart supports a move. The visa itself is decided by the authorities, and this is not immigration advice.'),
       ('Does Rahu always mean foreign travel?', 'Rahu shows a pull towards foreign places, but alone it is not enough. The 3rd, 9th and 12th houses and your running period have to agree.'),
       ('I already live abroad. What can a reading add?', 'Whether the chart shows settling or returning, and the periods in which either is more likely.')],
  fits=[('One question', 'one-question/', 'one', 'One question about moving abroad answered in writing, with its timing.'), ('Full reading', 'vedic-kundli-reading.html', 'full', 'The move along with career, money and the period you are in. A 30 to 45 minute call.')]),
 dict(id='children', path='children/index.html', ask='When will we have a child?', on=[5, 2, 11], title='5th, 2nd and 11th houses', varga='D7', vname='the chart of children',
  why='The 5th is children, the 2nd is the family growing, and the 11th is the wish coming true.', seo='Children in your birth chart: timing from Vedic astrology',
  desc='When will we have a child? I read the 5th, 2nd and 11th houses, D7, the KP sub-lord, your dasha and transits in both partners’ charts.',
  lede='Questions about children, read from the birth charts of both partners: whether it is shown, and which periods support it.',
  houses=[('5th house', 'Children.'), ('2nd house', 'The family growing.'), ('11th house', 'The wish coming true.')],
  steps=[('What the charts promise', 'The 5th house, its lord and the planets in it are read in both partners’ charts. Jupiter is read as the natural planet of children.'),
         ('How strong it is', 'D7, the Saptamsa, is the chart read for children. It confirms or weakens what the birth chart shows.'),
         ('Yes, delay or no', 'In the KP method the sub-lord of the 5th cusp decides. Links to the 2nd, 5th and 11th houses support a child. Links to the 1st, 4th and 10th show delay.'),
         ('Which years', 'The periods (dashas) of both partners are compared. The supportive years are the ones where both charts agree.'),
         ('Which months', 'Jupiter and Saturn touching the 5th house or its lord in either chart narrow those years down.')],
  asks=['When is a child supported in our charts?', 'Is this a delay, or a no?', 'Is this a good period to plan?', 'What about a second child?', 'Is adoption shown?', 'Do you need both our charts?'],
  no=['The sex of a child. I do not read it.', 'Medical advice. See your doctor for anything medical.', 'Blame placed on either partner.'],
  faq=[('Do you need both partners’ charts?', 'Yes, the reading is best with both. One chart gives half the picture.'),
       ('Does this replace seeing a doctor?', 'No. It is a reading of timing. Anything medical is for your doctor.'),
       ('What if the chart shows delay?', 'I say so plainly, show which periods are more supportive, and suggest remedies only when they fit the chart. Nothing is guaranteed.')],
  fits=[('One question', 'one-question/', 'one', 'One question about children answered in writing, with its timing.'), ('Full reading', 'vedic-kundli-reading.html', 'full', 'Children along with the rest of your chart and the period you are in. A 30 to 45 minute call.')]),
 dict(id='home', path='property/index.html', ask='Is it time to buy a home?', on=[4, 11], title='4th and 11th houses', varga='D4', vname='the property chart',
  why='The 4th is home and land. The 11th is the gain.', seo='Buying a home: property timing from your birth chart',
  desc='Is it time to buy a home? I read the 4th and 11th houses, D4, the KP sub-lord, your dasha and transits, and show when buying or selling is supported.',
  lede='Property questions, read from your own birth chart: when buying is supported, when to wait, and when selling is shown.',
  houses=[('4th house', 'Home and land.'), ('11th house', 'The gain.')],
  steps=[('What the chart promises', 'The 4th house, its lord and the planets in it show home, land and comfort. Mars is read for land, Venus for comfort and vehicles, and Saturn for older buildings and construction.'),
         ('How strong it is', 'D4, the Chaturthamsa, is the chart read for property. It changes about every thirty minutes of birth time.'),
         ('Buy or sell', 'In the KP method the sub-lord of the 4th cusp decides. Links to the 4th, 11th and 12th houses support buying. Links to the 3rd, 5th and 10th point to selling.'),
         ('Which years', 'A purchase comes in the period (dasha) of a planet tied to the 4th and 11th houses. I mark those periods.'),
         ('Which months', 'Saturn and Jupiter touching the 4th house or its lord narrow the year down to months.')],
  asks=['Is this a good period to buy?', 'Buy now, or wait a year?', 'Should I sell the property I have?', 'A flat, or land?', 'Will the family property matter settle?', 'Which way should the home face?'],
  no=['Legal or financial advice. Papers, loans and disputes are for your lawyer and your bank.', 'A view on one particular flat from its price or brochure.', 'A guarantee. Astrology is guidance, and the decision stays yours.'],
  faq=[('Can you tell me if one particular flat is right?', 'I read timing from your chart. For the home itself, its centre and its directions, see astro-vastu.'),
       ('Is this legal or financial advice?', 'No. It is a reading of timing. Loans, papers and disputes are for your bank and your lawyer.'),
       ('What if my birth time is not exact?', 'The property chart changes about every thirty minutes, so a rough time can mislead. I can narrow your time from dated life events first.')],
  fits=[('One question', 'one-question/', 'one', 'One property question answered in writing, with its timing.'), ('Full reading', 'vedic-kundli-reading.html', 'full', 'Property along with career, money and the period you are in. A 30 to 45 minute call.')]),
]
for _t in TOPICS: _t['fits'] = [_t['fits'][0], ('One-topic session', 'one-topic-session/', 'topic', 'This one subject, read live with me.')] + list(_t['fits'][1:])
HOME_FAQ = [('Do I need my exact birth time?', 'Yes, as close to the minute as you can. It sets your rising sign and every house. If you don’t know it, I can narrow it down from four to six dated events in your life, and I tell you how sure the result is.'),
 ('Will my sign be the same as in Western astrology?', 'Often not. Vedic astrology, the Indian system, uses the actual star positions, about 24 degrees behind Western, so your signs can shift.'),
 ('Is the reading done by AI?', 'No. I do every reading myself, live. I use AI to help with messages.'),
 ('What if my chart says no?', 'You hear it plainly, with the reason. Astrology is guidance, not a guarantee, so treat it as one input to your decision.')]
BOOK_FAQ = [('How do I pay?', ('On the booking page, right after your birth details. In India you pay by UPI: scan the code or use the UPI ID, then send your details on WhatsApp with the payment screenshot.' if core.UPI_ID else 'After your birth details, your booking goes to WhatsApp. In India you pay by UPI, and the UPI details come back to you there.') + ' From other countries you choose Wise or Remitly, and the payment link for your country comes on WhatsApp.'),
 ('When is my reading?', 'There are no fixed slots. After you pay, I agree a time with you on WhatsApp, in your own time zone.'),
 ('What if I don’t know my birth time?', 'Tick the box on the booking form. I can narrow the time from four to six dated events in your life, and I tell you how sure the result is.'),
 ('Can I ask about someone else?', 'Only with their consent, and only about adults. For a couple, book marriage matching and send both sets of birth details.'),
 ('Which language is the reading in?', 'English or Hindi, whichever you prefer.')]

def rev_fig(r, cls='rev'):
    return '<figure class="%s"><blockquote>“%s”</blockquote><figcaption><strong>%s</strong>%s. %s.</figcaption></figure>' % (cls, r['text'], r['name'], (', ' + r['role']) if r.get('role') else '', r['reading'])

# ---------------------------------------------------------------- Home
@page('index.html', 'Online Vedic astrology consultation | Shambhavaa', 'One-to-one Vedic and KP astrology readings on a call with Arihant Saini. Your question is checked five ways in your birth chart, and you get the months it supports, or an honest no.',
      yantra='home', ld=lambda: [ld(ORG), ld({'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Shambhavaa', 'url': SITE}), faq_ld(HOME_FAQ)])
def home():
    q = [dict(id=t['id'], ask=t['ask'], on=t['on'], title=t['title'], why=t['why'], varga='Then I check %s, %s.' % (t['varga'], t['vname']), url=href(t['path'].replace('index.html', '')), link='How this question is read') for t in TOPICS]
    t0 = TOPICS[0]
    picker = ('<div class="picker" id="picker" data-q="%s"><ul class="qs">%s</ul>%s<div class="stack"><h3 class="rz" style="font-size:26px;font-weight:400" data-t>%s</h3><p data-w>%s</p><p data-v>%s</p>'
              '<p><a class="btn dark" data-ask href="%s" rel="noopener">Ask me this</a></p><p><a data-more href="%s">How this question is read</a></p></div></div>') % (
        e(json.dumps(q, ensure_ascii=False)), ''.join('<li><button type="button" data-id="%s" aria-pressed="%s">%s</button></li>' % (t['id'], 'true' if i == 0 else 'false', t['ask']) for i, t in enumerate(TOPICS)),
        kundli(t0['on'], 'Birth chart showing the houses read for the chosen question'), t0['title'], t0['why'], q[0]['varga'], wa('Namaste, my question is: ' + t0['ask']), q[0]['url'])
    checks = [('1. Birth chart', 'Is marriage promised at all?', 0, 100, 'Promised', 'If not, I say so and stop here.'), ('2. The chart for that subject', 'D9 for marriage, D10 for career.', 0, 100, 'Well supported', 'Shows how strong the promise is.'),
              ('3. KP sub-lord', 'The final yes or no.', 0, 100, 'Yes', 'If this says no, you hear no.'), ('4. Dasha', 'Your running planetary period.', 20, 36, 'Years 3 to 5', 'Picks the years that can carry it.'),
              ('5. Transits', 'Where Saturn and Jupiter are moving.', 32, 5, 'Five months in year 4', 'Picks the months. This is your answer.')]
    bars = ''.join('<div class="check"><div><h3>%s</h3><p>%s</p></div><div class="bar"><span style="left:%d%%;width:%d%%;%s">%s</span></div><p>%s</p></div>' % (
        a, b, l, w, 'padding-left:0' if w < 10 else '', ('<i style="position:absolute;left:calc(100%% + 10px);color:var(--ink);font-style:normal">%s</i>' % lab) if w < 10 else lab, c) for a, b, l, w, lab, c in checks)
    return ''.join([
     '<section class="deep hero"><div class="txt"><h1>Your question,<br>answered from<br>your birth chart.</h1><p class="lede">I am Arihant Saini, a Vedic astrologer. Ask me about marriage, career, money or moving abroad. On a one-to-one call I read your birth chart and tell you the months when it can happen. If your chart does not show it, I tell you that honestly.</p>'
     '<div class="acts">%s<a data-wa href="%s" rel="noopener">Ask on WhatsApp first</a></div><p class="fee">Readings from %s. Full reading %s: a 30 to 45 minute call, with a written summary.</p></div><div class="pic">%s</div></section>' % (
         btn('Book a reading', 'book/'), ASK, fee('one'), fee('full'), img('reading-a-birth-chart-by-hand', 'A hand drawing a North Indian birth chart on handmade paper, beside a brass lamp and a compass', 1500, 1364, lazy=False)),
     sec('<h2>What is on your mind?</h2><p class="lede" style="margin-top:14px">Your birth chart has twelve houses, and every question lives in a few of them. Pick yours to see where I look.</p>' + picker),
     today.home_section(),
     newtools.sky_section(),
     sec('<h2>Where to start</h2><p class="lede" style="margin-top:14px">Fees are shown for your country.</p>' + tiers()),
     sec('<h2 style="color:var(--ink)">From the articles</h2><div class="rows" style="margin-top:28px">%s</div><p style="margin-top:24px"><a href="%s"><strong>All articles and guides</strong></a></p>' % (
         ''.join('<div class="row"><div><h3><a href="%s">%s</a></h3><p>%s</p></div></div>' % (href(q['path']), e(q['h1']), e(q['desc'])) for q in sorted(legacy.POSTS.values(), key=lambda q: (q['pub'], q['slug']), reverse=True)[:5]), href('articles.html')), 'band'),
     sec('<h2 style="color:var(--ink)">Five checks before I name a month</h2><p class="lede" style="margin-top:14px">The first three tell me whether your chart supports it. The last two tell me when. Here is how the next ten years narrow down to a few months, using a marriage question as the example.</p><div class="checks">%s</div>' % bars, 'band'),
     sec('<div style="display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:12px"><h2>Readings and fees</h2><p class="small" data-feeline>Fees in US dollars</p></div>'
         '<div class="grid2" style="margin-top:32px"><div class="feecard stack"><h3 class="rz" style="font-size:28px;font-weight:400">Full reading</h3><p class="big">%s</p><p>A 30 to 45 minute call with me on Google Meet or WhatsApp, in English or Hindi.</p>'
         '<ul><li>Your whole chart, planet by planet, in plain words</li><li>The period you are in now and what it brings</li><li>Dates for the questions you bring</li><li>Free remedies you can do yourself</li><li>A short written summary to keep</li></ul>'
         '<p><a href="%s">See what the session covers</a></p><p>%s</p></div><div><div class="rows">%s%s%s</div><p class="small" style="margin-top:18px"><span data-pay>Pay by Wise or Remitly. The payment link comes on WhatsApp.</span> <a href="%s">See a sample before you pay</a>.</p></div></div>' % (
             fee('full'), href('vedic-kundli-reading.html'), btn('Book the full reading', 'book/?r=full'),
             row('One question', 'one-question/', 'one', 'One clear question, answered in writing with its timing.') + row(*('One-topic session', 'one-topic-session/', 'topic', 'One area of your life, read live: marriage, career, money or a move.')), row('Marriage matching', 'kundli-matching-consultation.html', 'match', 'Two birth charts read side by side on a call, for couples and families.'),
             row('Manifest with your chart', 'manifest/', 'manifest', 'A written plan for one goal: your best months and a 21-day practice. It is guidance, not a promise.'), href('samples/')), id='fees'),
     '<section class="wash"><div class="split"><div class="pic">%s</div><div class="txt">%s</div></div><div class="wrap" style="padding-bottom:var(--gap)"><div class="grid3">%s</div><p style="margin-top:28px"><a href="%s"><strong>Read all reviews</strong></a></p></div></section>' % (
         img('kundli-on-a-wedding-thali', 'Hands with henna resting on a folded birth chart tied with red thread, on a brass plate with marigold petals', 840, 830),
         '<figure class="quote"><blockquote>“%s”</blockquote><figcaption><strong>%s</strong>, %s. %s.</figcaption></figure>' % (REVIEWS[0]['short'], REVIEWS[0]['name'], REVIEWS[0]['role'], REVIEWS[0]['reading']),
         ''.join('<figure class="rev" style="border-top:2px solid var(--deep)"><blockquote style="font-size:16px">“%s”</blockquote><figcaption><strong>%s</strong>. %s.</figcaption></figure>' % (r['short'], r['name'], r['reading']) for r in REVIEWS[1:4]), href('reviews/')),
     sec('<div class="grid2"><div class="stack"><h2>Arihant Saini</h2><p>Vedic and KP astrologer, and the founder of Shambhavaa. I work from your exact birth time, do every reading myself, and explain it in everyday words.</p>'
         '<p class="small">Kundli Mastery Course, certified by Astro Arun Pandit and Occult Gurukul.</p><p><a href="%s">More about me and my method</a></p></div><div><h3>What you will never hear from me</h3>%s</div></div>' % (
             href('about.html'), lines(['A date your chart does not support.', 'Fear, to sell you a gemstone. Free remedies come first.', 'Anything about death or how long someone will live.', 'Advice to skip your doctor or your lawyer.']))),
     '<section class="deep"><div class="split"><div class="txt stack"><h2>Also at Shambhavaa</h2>%s</div><div class="pic">%s</div></div></section>' % (
         lines(['<a href="%s"><strong>Astro-vastu</strong></a><br>The centre and directions of your home, read together with your chart.' % href('combined/'), '<a href="%s"><strong>Gemstones and rudraksha</strong></a><br>Suggested only when your chart supports the stone.' % href('gems/'),
                '<a href="%s"><strong>Free tools</strong></a><br>Kundli, kundli matching, Moon sign, Sade Sati and more, free in your browser.' % href('tools/'), '<a href="%s"><strong>Learn astrology</strong></a><br>The basics of Vedic astrology, taught live from January 2027.' % href('classes/'),
                '<a href="%s"><strong>Numerology</strong></a><br>Your birth and name numbers, read in writing.' % href('numerology/')]),
         img('rudraksha-mala-and-lamp', 'A rudraksha mala beside a small oil lamp on dark cloth', 548, 540, small=False)),
     sec('<div class="grid2"><h2>Before you book</h2><div>%s</div></div>' % faq(HOME_FAQ))])

# ---------------------------------------------------------------- Book
H3 = 'style="font-size:24px;font-family:var(--tx);font-weight:700;color:var(--ink);margin:36px 0 14px"'
@page('book/index.html', 'Book a reading with Arihant Saini', 'Add your birth details and pay: by UPI in India, or by Wise or Remitly from other countries. Your details reach me on WhatsApp, where your session starts.', yantra='book', nocta=True)
def book():
    opt = lambda k, n: '<label%s><input type="radio" name="r" id="f-r-%s" value="%s"%s> %s <span class="price">%s</span></label>' % (' data-only="XX"' if k in ('topic', 'blueprint') else '', k, k, ' checked' if k == 'full' else '', n, fee(k))
    f = lambda n, l, t='text', x='': '<div class="field"><label for="f-%s">%s</label><input id="f-%s" name="%s" type="%s" maxlength="120" autocomplete="off"%s></div>' % (n, l, n, n, t, x)
    if core.UPI_ID:
        pay = ('<div data-only="IN"><div class="pay"><div><img id="p-qr" data-qr="%s" alt="UPI code for this fee" width="220" height="220"></div><div class="stack"><p><strong>Scan with any UPI app</strong><br>Google Pay, PhonePe, Paytm or your bank’s app. The amount is already filled in.</p>'
               '<p>Or pay to this UPI ID:<br><strong class="upi" id="p-upi">%s</strong> <button type="button" class="mini" id="p-copy">Copy</button><br><span class="small">Name shown: %s</span></p><p class="touch"><a class="btn line" id="p-app" href="#">Open my UPI app</a></p></div></div>'
               '<p style="margin-top:28px"><button type="button" class="btn dark" id="p-paid">I have paid. Send my details on WhatsApp</button></p><p class="small" style="margin-top:10px">Attach your payment screenshot to the WhatsApp message. Your payment is checked and your session starts there.</p></div>'
               % (href('img/upi-'), core.UPI_ID, core.UPI_NAME))
        go = 'Continue to payment'
    else:
        pay = '<div data-only="IN"><p class="lede">The UPI details come back on WhatsApp as soon as your message arrives.</p><p style="margin-top:28px"><button type="button" class="btn dark" id="p-paid">Send my details on WhatsApp</button></p></div>'
        go = 'Continue'
    pay += ('<div data-only="XX"><p class="lede">Would you like to pay with Wise or Remitly?</p><p style="margin-top:10px">Choose one. Your details go to WhatsApp, and the payment link for your country comes back there.</p>'
               '<div class="acts" style="margin-top:24px"><button type="button" class="btn dark" data-via="Wise">Pay with Wise</button><button type="button" class="btn dark" data-via="Remitly">Pay with Remitly</button></div></div>')
    return ('<div class="wrap" style="padding-top:clamp(40px,5vw,72px);padding-bottom:var(--gap)"><h1 style="color:var(--key)">Book a reading</h1><p class="lede" style="margin:14px 0 28px">Three short steps. There are no fixed slots: your time is agreed with me on WhatsApp, in your own time zone.</p>'
      '<ol class="steps" id="b-steps"><li aria-current="step">Your details</li><li>Payment</li><li>WhatsApp</li></ol>'
      '<form id="book" class="booking" novalidate><div><div id="b-step1"><h2 style="font-size:24px;font-family:var(--tx);font-weight:700;color:var(--ink);margin:0 0 14px">Which reading?</h2><div class="opts">%s%s%s%s%s%s%s%s</div><p class="small" id="b-match" hidden style="margin-top:10px">For matching, send your partner’s birth details on WhatsApp in the last step.</p>'
      '<h2 style="font-size:24px;font-family:var(--tx);font-weight:700;color:var(--ink);margin:36px 0 14px">Your birth details</h2><div class="fields">%s%s%s%s<div data-only="XX">%s</div></div><p class="tick field"><input type="checkbox" id="f-notime" name="notime"><label for="f-notime" style="margin:0;font-weight:500">I don’t know my exact birth time</label></p>'
      '<p class="tick"><input type="checkbox" id="f-adult" name="adult"><label for="f-adult" style="margin:0;font-weight:500">I am 18 or older</label></p><p class="small" style="margin-top:10px">By sending these details you agree that I use them only to prepare your reading, as the <a href="../privacy-policy.html">privacy policy</a> explains. You can ask me to delete them at any time.</p><p class="err" id="b-err" tabindex="-1" role="alert"></p>'
      '<button class="btn dark" type="submit">%s</button></div>'
      '<div id="b-step2" hidden tabindex="-1"><h2 style="font-size:24px;font-family:var(--tx);font-weight:700;color:var(--ink);margin:0 0 6px">Pay <span id="p-amt"></span></h2><p id="p-for" style="margin-bottom:24px"></p>%s'
      '<p id="b-done" hidden style="margin-top:14px">Your message is ready in WhatsApp. Press send there. <a id="b-go" href="#" target="_blank" rel="noopener">WhatsApp did not open? Press here.</a></p>'
      '<p style="margin-top:24px"><button type="button" class="mini" id="p-back">Change my details</button></p></div></div>'
      '<aside class="side"><p id="b-name" style="font-weight:700">Full reading</p><p class="big" id="b-fee">%s</p><p class="small" style="color:inherit">Live readings are on Google Meet or WhatsApp, at a time that suits you. Written answers come on WhatsApp.</p><hr>'
      '<ol><li>Add your birth details.</li><li><span data-only="IN">Pay by UPI on this page.</span><span data-only="XX">Choose Wise or Remitly.</span></li><li><span data-only="IN">Your details go to WhatsApp, and your session starts there.</span><span data-only="XX">Your payment link comes on WhatsApp, and your session starts there.</span></li></ol><hr><p class="small" style="color:inherit">Your details go only to Shambhavaa’s WhatsApp. This page does not keep them, and it never sees your payment.</p></aside></form></div>' % (
          opt('one', 'One question'), opt('topic', 'One-topic session'), opt('full', 'Full reading'), opt('match', 'Marriage matching'), opt('manifest', 'Manifest with your chart'), opt('vastu', 'Astro-vastu reading'), opt('num', 'Numerology reading'), opt('blueprint', 'Life Blueprint'),
          f('name', 'Your name'), f('date', 'Date of birth', 'date'), f('time', 'Time of birth', 'time'), f('place', 'City and country of birth'), f('live', 'Where do you live at present?'), go, pay, fee('full'))
      + sec('<div class="grid2"><h2>Before you book</h2><div>%s</div></div>' % faq(BOOK_FAQ), 'wash')).replace('Pay by UPI on this page.', 'Pay by UPI on this page.' if core.UPI_ID else 'Send your details on WhatsApp.').replace('<span data-only="IN">Your details go to WhatsApp, and your session starts there.', '<span data-only="IN">Your details go to WhatsApp, and your session starts there.' if core.UPI_ID else '<span data-only="IN">The UPI details come back there, and your session starts.')

# ---------------------------------------------------------------- Readings
READINGS = [('One question', 'one-question/', 'one', 'One clear question, answered in writing with its timing.'), ('One-topic session', 'one-topic-session/', 'topic', 'One area of your life, read live: marriage, career, money or a move.'), ('Full reading', 'vedic-kundli-reading.html', 'full', 'A 30 to 45 minute call: your whole chart, the period you are in, and dates for the questions you bring.'),
            ('Marriage matching', 'kundli-matching-consultation.html', 'match', 'Two birth charts read side by side on a call, for couples and families.'), ('Manifest with your chart', 'manifest/', 'manifest', 'A written plan for one goal: your best months and a 21-day practice.'), ('Astro-vastu reading', 'combined/', 'vastu', 'Your home read with your birth chart: the centre, the directions and the planets.'), ('Numerology reading', 'numerology/', 'num', 'Your birth and name numbers read in depth, in writing.'),
            ('Life Blueprint', 'life-blueprint/', 'blueprint', 'The deepest reading: your whole chart over three live sessions.')]
def tiers():
    """Three places to start, with the fee for the visitor's country."""
    t = [('Start small', 'One question', 'one', 'One clear question, answered in writing with its timing. The lowest fee here.', 'Ask one question', 'book/?r=one', ''),
         ('The main reading', 'Full reading', 'full', 'Your whole chart on a 30 to 45 minute call, with a written summary to keep.', 'Book the full reading', 'book/?r=full', ' deep'),
         ('For two people', 'Marriage matching', 'match', 'Both charts compared in full, well beyond the 36 points.', 'Book matching', 'book/?r=match', '')]
    return ('<div class="tiers">%s</div><p class="small" style="margin-top:18px">The fee shown is the whole fee for the reading. Not ready to pay? <a href="%s">Try a free tool</a> or <a href="%s">read a sample</a> first.</p>' % (
        ''.join('<div class="tier%s"><p class="tag">%s</p><h3>%s</h3><p class="amt">%s</p><p>%s</p><p class="go">%s</p></div>' % (c, tag, n, fee(k), d, btn(lab, u, '' if c else 'dark')) for tag, n, k, d, lab, u, c in t), href('tools/'), href('samples/')))

@page('astrology/index.html', 'Vedic astrology readings and fees', 'Every Shambhavaa reading with its fee in your own currency: one question, the full reading, marriage matching, the Manifest plan, birth time rectification and the year ahead.',
      ld=lambda: [crumbs_ld('astrology/index.html', [], 'Readings')])
def readings():
    return (phead('Readings and fees', 'I do every reading myself, from your exact birth time. Fees are shown for your country.', extra='<p class="small" style="color:var(--hot)" data-feeline>Fees in US dollars</p>')
      + sec('<h2>Where to start</h2>' + tiers())
      + sec('<h2>Every reading</h2><div class="rows" style="margin-top:28px">%s%s%s</div><p class="small" style="margin-top:18px"><span data-pay>Pay by Wise or Remitly. The payment link comes on WhatsApp.</span> <a href="%s">See a sample before you pay</a>.</p>' % (
          ''.join(row(*r) for r in READINGS), row('Birth time rectification', 'birth-time-rectification/', 'rect', 'Your birth time narrowed down from dated events in your life.'), row('Written reports', 'reports/', 'reports', 'Thirteen written reports sent as PDFs, from the year ahead and Sade Sati to a written kundli and couple matching. Each has a sample. Fees start here.'), href('samples/')))
      + methods()
      + sec('<h2>Start from your question</h2><div class="grid3" style="margin-top:28px">%s</div>' % ''.join('<div><h3><a href="%s">%s</a></h3><p class="small">%s</p></div>' % (href(t['path'].replace('index.html', '')), t['ask'], t['why']) for t in TOPICS), 'band')
      + sec('<div class="grid2"><h2>Before you book</h2><div>%s</div></div>' % faq(BOOK_FAQ)))

def reading_page(path, name, key, title, desc, lede, facts, blocks, faqs, crumbs=(('Readings', 'astrology/'),), book='book/'):
    def fn():
        dl = '<dl class="facts">' + ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % x for x in facts) + '</dl>'
        return ('<section class="deep"><div class="wrap phead" style="padding-bottom:clamp(40px,5vw,72px)"><div class="grid2 center"><div class="stack"><p class="crumb"><a href="%s">Home</a> › <a href="%s">Readings</a></p><h1>%s</h1><p class="lede">%s</p><p>%s</p></div>%s</div></div></section>' % (
            href(''), href('astrology/'), name, lede, btn({'one': 'Ask one question', 'full': 'Book the full reading', 'match': 'Book matching', 'manifest': 'Get the plan'}.get(key, 'Ask on WhatsApp'), book), dl)
          + ''.join(blocks()) + sec('<div class="grid2"><h2>Before you book</h2><div>%s</div></div>' % faq(faqs)))
    PAGES.append(dict(path=path, title=title, desc=desc, fn=fn, ld=lambda: [service_ld(name, desc, path, key) if FEES['US'].get(key) or FEES['IN'].get(key) else '', crumbs_ld(path, crumbs, name), faq_ld(faqs)]))

GRAHA = [('सूर्य', 'Sun'), ('चंद्र', 'Moon'), ('मंगल', 'Mars'), ('बुध', 'Mercury'), ('गुरु', 'Jupiter'), ('शुक्र', 'Venus'), ('शनि', 'Saturn'), ('राहु', 'Rahu'), ('केतु', 'Ketu')]
def two(a_title, a, b_title, b): return sec('<div class="grid2"><div><h2>%s</h2><div style="margin-top:20px">%s</div></div><div><h2>%s</h2><div style="margin-top:20px">%s</div></div></div>' % (a_title, lines(a), b_title, lines(b)))
def others(skip): return sec('<h2>Other readings</h2><div class="rows" style="margin-top:28px">%s</div>' % ''.join(row(*r) for r in READINGS if r[2] != skip), 'band')
LIVE_FACTS = lambda k, mins: [('Fee', fee(k)), ('Length', mins), ('Where', 'Google Meet or WhatsApp'), ('Language', 'English or Hindi'), ('You keep', 'A short written summary')]

reading_page('vedic-kundli-reading.html', 'The full reading', 'full', 'Full Vedic kundli reading on a call', 'A 30 to 45 minute call with Arihant Saini. Your whole birth chart in plain words, the period you are in now, and dates for the questions you bring, with a written summary.',
 '30 to 45 minutes, live, with me. Your whole chart in plain words, the period you are in now, and dates for the questions you bring.', LIVE_FACTS('full', '30 to 45 minutes, live'),
 lambda: [sec('<h2>What the session covers</h2><div style="margin-top:28px">%s</div>' % cards([('Your chart in plain words', 'Each of the nine planets: whether it works for you, how strong it is, and what it gives.'), ('The period you are in', 'Your running planetary period (dasha): what it has brought so far and what comes next.'),
     ('Your questions, with dates', 'A month-by-month view of the next two years. I name a month only when all five checks agree.'), ('The chart for your subject', 'Marriage is read from D9, career from D10, money from D2. Your question gets its own chart.'),
     ('Numbers and home', 'Your birth and destiny numbers, and two or three vastu tips matched to your strongest planet.'), ('What to do next', 'Remedies you can do yourself at no cost, such as a mantra or a habit, and three practical actions.')])),
  sec('<div class="grid2 center"><div class="stack"><h2 style="color:var(--ink)">Nine planets, four questions each</h2><p>I go through your chart planet by planet. For each one you hear four things.</p>%s</div>'
      '<div style="display:grid;grid-template-columns:repeat(3,1fr);border:1.5px solid var(--ink);background:var(--page);max-width:420px;justify-self:end;width:100%%">%s</div></div>' % (
          lines(['Is it working for you or against you?', 'How strong is it?', 'What does it give: name, money, comfort, marriage or travel?', 'When does it act?']),
          ''.join('<div style="border:.75px solid var(--ink);padding:18px 6px;text-align:center"><span lang="hi" style="font-family:var(--rz);font-size:22px;color:var(--key)">%s</span><br><span class="small">%s</span></div>' % g for g in GRAHA)), 'band'),
  two('Before the call', ['Send your date, exact time and place of birth.', 'Send the questions that matter most to you.', 'I prepare your chart before you meet, so the session goes on answers.'],
      'After the call', ['You get a short written summary of the reading.', 'The months I named are in it, so you can check them later.', 'If your chart says no to something, that is written down too, with the reason.']),
  quote(REVIEWS[1]['pull'], REVIEWS[1]['name'], REVIEWS[1]['reading'] + '.'), others('full')],
 [('Can I ask about more than one thing?', 'Yes. The full reading covers every area of life, and you can bring several questions.'), BOOK_FAQ[1], BOOK_FAQ[0]], book='book/?r=full')

reading_page('numerology/index.html', 'Numerology reading', 'num', 'Numerology reading: your birth and name numbers in depth', 'A written numerology reading from Arihant Saini: your birth number, destiny number and name number, the Lo Shu grid of your birth date, and the year you are in.',
 'Your birth and name numbers, read in depth and sent to you in writing.', [('Fee', fee('num')), ('How', 'In writing, as a PDF on WhatsApp'), ('Language', 'English or Hindi'), ('You send', 'Full name and date of birth')],
 lambda: [two('What is read', ['Your birth number (mulank), from the day you were born.', 'Your destiny number (bhagyank), from the full date.', 'Your name number, and how it sits with the other two.', 'The Lo Shu grid of your birth date: the numbers you have and the ones missing.', 'The personal year you are in.'],
              'What you get', ['A written reading of each number in plain words.', 'Where the numbers agree and where they pull against each other.', 'Simple suggestions that fit your numbers, starting with free ones.', 'A name spelling check, if you ask for one.']),
  sec('<h2 style="color:var(--ink)">Numbers and the chart</h2><p class="lede" style="margin-top:14px">Numerology reads the date and the name. A birth chart also reads the time and the place, so it can show timing that numbers cannot. If your question is “when”, a chart reading fits better.</p><p style="margin-top:20px"><a href="%s">Try the free name tool</a></p>' % href('tools/namakshara/'), 'band'),
  others('num')],
 [('Do you need my birth time?', 'No. Numerology uses your date of birth and your name as you write it.'), ('Will you tell me to change my name?', 'Only if you ask for a spelling check, and only as a suggestion. Nothing is promised from a change of spelling.'), BOOK_FAQ[0]], book='book/?r=num')
reading_page('one-topic-session/index.html', 'One-topic session', 'topic', 'One-topic astrology session on a call', 'One area of your life read on a call with Arihant Saini: marriage, career, money, a move abroad, children or property. For clients outside India.',
 'One area of your life, read live with me: marriage, career, money, a move abroad, children or property.', [('Fee', fee('topic')), ('Length', 'A call of about 30 minutes'), ('Where', 'Google Meet or WhatsApp'), ('Language', 'English or Hindi')],
 lambda: [two('What you get', ['One subject read in depth: the birth chart, the chart for that subject, the KP sub-lord, your period and the transits.', 'The months your chart supports, or a plain no with the reason.', 'Time for your follow-up questions on that subject.', 'A remedy only when it fits your chart, starting with free ones.'],
              'How it differs', ['One question is answered in writing. This session is live.', 'The full reading covers your whole chart. This session stays on one subject.', 'If your question spreads across several areas, the full reading fits better, and I tell you before you pay.']),
  others('topic')],
 [('Which subjects can I choose?', 'Marriage, career, money, a move abroad, children or property. Tell me which one when you book.'), ('Is this offered in India?', 'This session is for clients outside India. In India, the one question and the full reading cover the same ground.'), BOOK_FAQ[1], BOOK_FAQ[0]], book='book/?r=topic')
reading_page('one-question/index.html', 'One question', 'one', 'Ask one astrology question, answered in writing with timing', 'One clear question, answered in writing by Arihant Saini from your birth chart, with the months it supports or a plain no and the reason.',
 'One clear question, answered in writing from your birth chart, with its timing.', [('Fee', fee('one')), ('How', 'In writing, on WhatsApp'), ('Language', 'English or Hindi'), ('You keep', 'The written answer')],
 lambda: [two('What you get', ['A direct answer: yes, not yet, or no.', 'The months your chart supports, when the answer is yes.', 'The reason, in plain words.', 'A remedy only when it fits your chart, starting with free ones.'],
              'How to ask', ['Ask about one decision or one event.', '“When will I marry?” works. “Tell me about my life” needs the full reading.', 'Add what has already happened, with dates if you have them.', 'Send your date, exact time and place of birth.']),
  sec('<h2 style="color:var(--ink)">The same five checks</h2><p class="lede" style="margin-top:14px">A written answer is checked the same way as a live reading: the birth chart, the chart for that subject, the KP sub-lord, your running period and the transits. A month is named only when all five agree.</p><p style="margin-top:20px"><a href="%s">See how each kind of question is read</a></p>' % href('astrology/'), 'band'),
  quote(REVIEWS[2]['short'], REVIEWS[2]['name'], REVIEWS[2]['reading'] + '.'), others('one')],
 [('What counts as one question?', 'One decision or one event. If your question has several parts, I tell you before you pay whether it fits here or needs the full reading.'), BOOK_FAQ[1], BOOK_FAQ[0]], book='book/?r=one')

reading_page('kundli-matching-consultation.html', 'Marriage matching', 'match', 'Kundli matching for marriage: two charts read live', 'Marriage matching with Arihant Saini: both birth charts read side by side on a call. Guna score, Manglik check, the 7th house and D9 of each person, and the periods ahead.',
 'Two birth charts read side by side on a call, for couples and families.', LIVE_FACTS('match', 'Live session'),
 lambda: [sec('<h2>What is read</h2><div style="margin-top:28px">%s</div>' % cards([('The guna score', 'The traditional 36-point match of the two Moon stars. It is where matching starts, not where it ends.'), ('Manglik, checked properly', 'Mars is read in both charts, with the placements that cancel or soften it.'),
     ('The 7th house of each', 'What each chart promises about marriage and the kind of partner it describes.'), ('D9 of each', 'The marriage chart of both people, which shows how the promise holds over time.'),
     ('The periods ahead', 'The planetary periods both of you are running, and where they help or strain each other.'), ('Timing', 'The months both charts support for the marriage, when you ask for them.')])),
  two('What you get', ['A clear view of where the two charts agree and where they need care.', 'Plain answers to the questions both families bring.', 'Remedies only when they fit, starting with free ones.', 'A short written summary.'],
      'What you will not get', ['A verdict based on the guna score alone.', 'Fear about Manglik or any other label.', 'A reading of someone’s chart without their consent.']),
  quote(REVIEWS[3]['short'], REVIEWS[3]['name'], REVIEWS[3]['reading'] + '.'), others('match')],
 [('Do you need both birth times?', 'Yes, both dates, times and places of birth, with both people’s consent.'), ('Our guna score is low. Is that the end of it?', 'No. The score compares only the two Moon stars. I read the full charts before I say anything.'), BOOK_FAQ[0]], book='book/?r=match')

reading_page('manifest/index.html', 'Manifest with your chart', 'manifest', 'Manifest with your birth chart: a written plan for one goal', 'A written plan from Arihant Saini for one goal: the months your birth chart supports, and a 21-day practice built around your strongest planet. Guidance, not a promise.',
 'A written plan for one goal: your best months and a 21-day practice. It is guidance, not a promise.', [('Fee', fee('manifest')), ('How', 'A written plan, on WhatsApp'), ('Language', 'English or Hindi'), ('For', 'One goal')],
 lambda: [sec('<h2>What is in the plan</h2><div style="margin-top:28px">%s</div>' % cards([('Your goal, in your chart', 'Which house and which planet carry the goal you name.'), ('Your best months', 'The months when your running period and the transits support acting on it, and the months to prepare instead.'),
     ('A 21-day practice', 'A short daily practice built around your strongest planet: when to do it and which direction to face.'), ('What to avoid', 'The habits and timings that work against that planet in your chart.')])),
  sec('<h2 style="color:var(--ink)">What it is, and what it is not</h2><p class="lede" style="margin-top:14px">The plan shows when your chart supports effort and gives you a steady practice for it. It does not promise an outcome, and it does not replace the work the goal needs.</p>', 'band'), others('manifest')],
 [('Is a result guaranteed?', 'No. The plan is guidance on timing and practice. What comes of it depends on what you do.'), ('What kind of goal can I bring?', 'One clear goal of your own, such as a job change, a move, or a project you want to start.'), BOOK_FAQ[0]], book='book/?r=manifest')

reading_page('life-blueprint/index.html', 'Life Blueprint', 'blueprint', 'Life Blueprint: your whole chart, over three live sessions', 'The Life Blueprint with Arihant Saini: the deepest reading, three live sessions over two to three months with a written summary after each. For clients outside India.',
 'The deepest reading I do: your whole chart, in three live sessions over two to three months.', [('Fee', fee('blueprint', 'Ask on WhatsApp')), ('Length', 'Three live sessions'), ('Spread over', 'Two to three months'), ('Open to', 'Clients outside India')],
 lambda: [sec('<h2>How it runs</h2><div style="margin-top:28px">%s</div>' % cards([('Session one', 'Your chart in depth, planet by planet and degree by degree, and how each one acts in your life.'), ('Session two', 'The planetary periods ahead, year by year, with the questions that matter most to you.'),
     ('Session three', 'A follow-up after you have lived with the first two: what happened, what comes next, and what to do.'), ('In writing', 'A written summary after each session.')])),
  two('What is covered', ['Every planet: its house, sign, nakshatra, degree and strength.', 'The charts for marriage (D9) and career (D10), and others your birth time supports.', 'The KP sub-lord for each area of life, as a yes or a no.', 'Your periods for the years ahead, with the months that pass all five checks.'],
      'Who it is for', ['You want the whole picture, not one answer.', 'You are ready to give exact birth details and dated life events.', 'You would like to follow your own timing afterwards.']),
  sec('<p class="lede" data-only="IN">The Life Blueprint is offered to clients outside India at present. In India, start with the full reading.</p><p class="lede" data-only="OUT">Not sure yet? Start with one question or a full reading, and move to the Blueprint later.</p>', 'band'), others('none')],
 [('Do I need a reading first?', 'No. You can book the Blueprint directly. Some clients take one question or a full reading first, to see how I work.'), ('Can I pay in parts?', 'Ask on WhatsApp before you book.'), BOOK_FAQ[0]], book='book/?r=blueprint')

SKY = '<div class="tw"><table><thead><tr><th>Planet</th><th>Where it is in 2027</th></tr></thead><tbody><tr><td><strong>Saturn</strong></td><td>Pisces until 3 June, Aries from 3 June to 20 October, then Pisces again</td></tr><tr><td><strong>Jupiter</strong></td><td>Leo until 25 January, Cancer to 26 June, Leo to 26 November, then Virgo</td></tr><tr><td><strong>Rahu and Ketu</strong></td><td>Rahu in Capricorn and Ketu in Cancer, all year</td></tr></tbody></table></div><p class="small" style="margin-top:10px">Sidereal zodiac, Lahiri. A date can differ by a day with your time zone.</p>'
reading_page('dasha-transit-reading.html', 'Year ahead 2027', 'year', 'Dasha and transit reading: your year ahead 2027', 'A written year-ahead report from Arihant Saini: your planetary periods and the 2027 transits of Saturn, Jupiter, Rahu and Ketu, month by month, read from your birth chart.',
 'A written, month-by-month view of 2027: the periods you are running and where Saturn, Jupiter, Rahu and Ketu move in your chart.', [('Fee', fee('year', 'Ask on WhatsApp')), ('How', 'A written report'), ('Covers', 'January to December 2027'), ('Sample', '<a href="SAMPLES#year">See one</a>')],
 lambda: [sec('<div class="grid2"><div class="stack"><h2>The sky in 2027</h2><p>These moves are the same for everyone. What they mean depends on which house each sign is in your chart, counted from your rising sign.</p></div><div>%s</div></div>' % SKY),
  two('What the report shows', ['Your main period and sub-periods through 2027, with the dates they change.', 'The house Saturn, Jupiter, Rahu and Ketu occupy in your chart, month by month.', 'The months to act in and the months to wait, for the questions you send.', 'Remedies that fit your chart, starting with free ones.'],
      'Why both are read', ['A period (dasha) says what can happen.', 'A transit says when.', 'An event needs both: the right period, and Saturn and Jupiter both touching the right house.']),
  sec('<p class="lede">The sample file shows the layout for an invented person, so you can see what you get before you pay.</p><p style="margin-top:20px">%s</p>' % btn('See the sample', 'samples/#year', 'dark'), 'band'), others('none')],
 [('Do I need an exact birth time?', 'Yes. The houses are counted from your rising sign, which depends on the minute of birth.'), ('Is this a live call?', 'No, it is a written report. For a live conversation, book the full reading.'), BOOK_FAQ[0]], book=wa('Namaste, I would like the Year ahead 2027 report.'))

reading_page('birth-time-rectification/index.html', 'Birth time rectification', 'rect', 'Birth time rectification from life events', 'Don’t know your exact birth time? I narrow it down from four to six dated events in your life and tell you how sure the result is.',
 'If you don’t know your exact birth time, it can be narrowed down from dated events in your life. You are told how sure the result is.', [('Fee', fee('rect', 'Ask on WhatsApp')), ('You send', 'Four to six dated life events'), ('You get', 'A time range, and how sure it is'), ('Sample', '<a href="SAMPLES#rect">See one</a>')],
 lambda: [sec('<h2>Why minutes matter</h2><p class="lede" style="margin-top:14px">Your rising sign changes about every two hours, and the finer charts change much faster: the marriage chart about every thirteen minutes and the career chart about every twelve. A time that is off by a quarter of an hour can move a planet into a different house there.</p>'),
  two('What you send', ['Your date and place of birth, and the time as you know it (“early morning”, “around 6:40”).', 'Four to six events with their month and year: a first job, a move, a marriage, a child, a home.', 'Anything the family remembers about the birth.'],
      'How it is done', ['Every few minutes across the possible range is tested.', 'For each time, each event is checked against the planetary periods running on that date.', 'The times where the events fit best are kept.', 'If two rising signs remain possible, one more event settles it.']),
  sec('<p class="lede">You are told the result as a range, with how well it fits. If your events do not point to one time, I say so.</p><p style="margin-top:20px">%s</p>' % btn('See the sample', 'samples/#rect', 'dark'), 'band'), others('none')],
 [('How exact is the result?', 'It depends on your events. With five clear, dated events the range is often under twenty minutes. You are always told how sure it is.'), ('I know nothing about my birth time at all.', 'Then the range to test is the whole day, and more events are needed. I tell you first whether it is worth doing.'), BOOK_FAQ[0]], book=wa('Namaste, I would like my birth time rectified.'))

# ---------------------------------------------------------------- Topic pages
def topic_page(t):
    def fn():
        hero = ('<section class="deep hero"><div class="txt"><p class="crumb"><a href="%s">Home</a> › <a href="%s">Readings</a></p><h1>%s</h1><p class="lede">%s</p><div class="acts">%s</div><p class="fee">One question %s. Full reading %s.</p></div>%s</section>' % (
            href(''), href('astrology/'), t['ask'], t['lede'], '<a class="btn" href="%s" rel="noopener">Ask me this</a>' % wa('Namaste, my question is: ' + t['ask']), fee('one'), fee('full'),
            '<div class="pic">%s</div>' % img('kundli-on-a-wedding-thali', 'Hands with henna resting on a folded birth chart tied with red thread, on a brass plate with marigold petals', 840, 830, lazy=False) if t.get('pic') else ''))
        steps = '<ol style="list-style:none;padding:0;counter-reset:s" class="lines">' + ''.join('<li><h3>%d. %s</h3><p style="margin-top:6px;max-width:44em">%s</p></li>' % (i + 1, a, b) for i, (a, b) in enumerate(t['steps'])) + '</ol>'
        half = (len(t['asks']) + 1) // 2
        return (hero + sec('<div class="grid2 center"><div style="justify-self:center;width:100%%;max-width:360px">%s</div><div class="stack"><h2>Where this sits in your chart</h2>%s<p>Then I check %s, %s.</p></div></div>' % (
                kundli(t['on'], 'Birth chart with the %s highlighted' % t['title']), lines('<strong>%s.</strong> %s' % h for h in t['houses']), t['varga'], t['vname']))
            + sec('<h2 style="color:var(--ink)">How I read it</h2><p class="lede" style="margin:14px 0 28px">Five checks, in this order. The first three decide if it is shown. The last two decide when.</p>' + steps, 'band')
            + sec('<h2>Questions people bring</h2><div class="grid2" style="margin-top:24px;gap:0 clamp(32px,6vw,80px)">%s%s</div>' % (lines(t['asks'][:half]), lines(t['asks'][half:])))
            + two('What you get', ['The months your chart supports, in writing.', 'The reason, in plain words.', 'A plain “not yet” or “no” if the chart does not show it.', 'Remedies only when they fit your chart, starting with free ones.'], 'What you will not get', t['no'])
            + (quote(REVIEWS[t['quote']]['short'], REVIEWS[t['quote']]['name'], REVIEWS[t['quote']]['reading'] + '.') if 'quote' in t else '')
            + sec('<h2>Which reading fits</h2><div class="rows" style="margin-top:28px">%s</div>' % ''.join(row(*r) for r in t['fits']), 'band' if 'quote' not in t else '')
            + sec('<div class="grid2"><h2>Before you ask</h2><div>%s</div></div>' % faq(t['faq'])))
    PAGES.append(dict(path=t['path'], title=t['seo'], desc=t['desc'], fn=fn, ld=lambda: [crumbs_ld(t['path'], [('Readings', 'astrology/')], t['ask']), faq_ld(t['faq'])]))
for _t in TOPICS: topic_page(_t)

# ---------------------------------------------------------------- Reviews, samples
LIVE_REV = bool(core.REVIEWS_API)
def _rev_csp():
    from urllib.parse import urlsplit
    u = urlsplit(core.REVIEWS_API); src = '%s://%s' % (u.scheme, u.netloc) + (' https://script.googleusercontent.com' if 'google' in u.netloc else '')
    return core.CSP.replace("connect-src 'none'", 'connect-src ' + src)
@page('reviews/index.html', 'Reviews of Shambhavaa readings', 'Reviews of readings with Arihant Saini, in the words of the people who wrote them. Took a reading? Write yours and it appears on the page.' if LIVE_REV else
      'Reviews from clients who took a reading with Arihant Saini, published with their permission and not edited. Took a reading? Write yours.', **({'csp': _rev_csp()} if LIVE_REV else {}))
def reviews():
    f = lambda n, l, x='': '<div class="field"><label for="r-%s">%s</label><input id="r-%s" name="%s" type="text" maxlength="80" autocomplete="off">%s</div>' % (n, l, n, n, x)
    done = ('<p id="r-done" hidden style="margin-top:12px" role="status"><span id="r-say"></span> <a id="r-go" href="#" target="_blank" rel="noopener" hidden>Open WhatsApp</a></p>' if LIVE_REV else
            '<p id="r-done" hidden style="margin-top:12px">Your review is ready in WhatsApp. Press send there. It appears here after I confirm your reading. <a id="r-go" href="#" target="_blank" rel="noopener">WhatsApp did not open? Press here.</a></p>')
    trap = '<div aria-hidden="true" style="position:absolute;left:-9999px"><label for="r-website">Leave this empty</label><input id="r-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>' if LIVE_REV else ''
    form = ('<form id="review" class="band" style="padding:24px;align-self:start;position:relative" novalidate><h2 style="font-family:var(--tx);font-weight:700;font-size:21px;color:var(--ink);margin-bottom:16px">Took a reading? Write a review</h2>%s%s%s'
      '<div class="field"><label for="r-reading">Reading you took</label><select id="r-reading" name="reading"><option>Full reading</option><option>One question</option><option>Marriage matching</option><option>Manifest with your chart</option><option>Other</option></select></div>'
      '<div class="field"><label for="r-text">Your review</label><textarea id="r-text" name="text" maxlength="1200"></textarea></div>%s<p class="tick field"><input type="checkbox" id="r-ok" name="ok"><label for="r-ok" style="margin:0;font-weight:500">I took a reading with Shambhavaa, and I agree to this review being published.</label></p>'
      '<p class="err" id="r-err" role="alert"></p><button class="btn dark" type="submit" style="width:100%%">%s</button>%s</form>') % (
          f('name', 'Your name'), f('show', 'Show my name as', '<p class="small" style="margin-top:4px">Leave empty to show your name as written above.</p>'), f('country', 'Country'), trap, 'Post my review' if LIVE_REV else 'Send review', done)
    steps = ([('1. You write it', 'In your own words, good or bad.'), ('2. It appears at once', 'Your review shows on this page as soon as you post it. One with a link, an email address or a phone number waits for a check.'),
              ('3. It is not edited', 'I do not change what people write. Spam and abuse are removed.')] if LIVE_REV else
             [('1. You write it', 'In your own words, good or bad.'), ('2. I check it', 'I confirm that you took a reading. Nothing else is checked.'), ('3. It appears here', 'Unedited. Only private details, such as birth data, are removed.')])
    lede = 'Written by people who took a reading, in their own words. I do not edit them.' if LIVE_REV else 'Every review here comes from a client who took a reading. Reviews are published with the client’s permission and are not edited.'
    return (phead('Reviews', lede, deep=False).replace('<h1>', '<h1 style="color:var(--key)">')
      + '<div class="wrap" style="padding-bottom:var(--gap)"><div class="booking"><div>%s%s</div>%s</div></div>' % ('<div id="live-reviews"></div>' if LIVE_REV else '', ''.join(rev_fig(r) for r in REVIEWS), form)
      + sec('<h2 style="color:var(--ink)">How a review gets here</h2><div class="grid3" style="margin-top:28px">%s</div>' % ''.join('<div style="border-top:2px solid var(--ink);padding-top:14px"><h3>%s</h3><p class="small" style="margin-top:6px">%s</p></div>' % x for x in steps), 'band'))

PDFS = ('year', 'love', 'career', 'finance', 'varsha', 'rect', 'sadesati', 'saturn', 'jupiter', 'rahuketu', 'kundli', 'name', 'match')   # samples that also have a PDF (made by src/make_pdfs.py)
TABS = [('year', 'Transit and year ahead'), ('love', 'Love and marriage'), ('career', 'Career'), ('finance', 'Finance'), ('varsha', 'Varshphal 2027'), ('lalkitab', 'Lal Kitab'), ('rect', 'Birth time rectification'),
        ('sadesati', 'Sade Sati'), ('saturn', 'Saturn 2027'), ('jupiter', 'Jupiter 2027'), ('rahuketu', 'Rahu and Ketu'), ('kundli', 'Written kundli'), ('name', 'Name analysis'), ('match', 'Couple matching')]
@page('samples/index.html', 'Sample report files: see what you get before you pay', 'Sample report files from Shambhavaa, made for one invented person so you can see what you get before you pay. Most can be downloaded as a PDF. The files: transit and year ahead, love and marriage, career, finance, varshphal 2027, Lal Kitab, birth time rectification, Sade Sati, the Saturn, Jupiter and Rahu-Ketu transits, written kundli, name analysis and couple matching.')
def samples():
    rd = lambda n: open(os.path.join(S, 'sample-%s.html' % n), encoding='utf-8').read()
    return (phead('See what you get before you pay', 'These files are made for one invented person, so no client’s chart is shown. Your own file follows the same layout.', deep=False).replace('<h1>', '<h1 style="color:var(--key)">')
      + '<div class="wrap" style="padding-bottom:var(--gap)"><div class="tabs" role="tablist">%s</div><p class="small tabs-hint">%d sample files. Swipe the row to see them all.</p>%s</div>' % (
          ''.join('<button type="button" role="tab" data-tab="%s" aria-selected="%s">%s</button>' % (k, 'true' if i == 0 else 'false', n) for i, (k, n) in enumerate(TABS)), len(TABS),
          ''.join('<div id="%s" style="container-type:inline-size;margin-bottom:32px">%s%s</div>' % (k, '<p class="getpdf"><a class="btn line" href="sample-%s.pdf" download>Download this sample as a PDF</a></p>' % k if k in PDFS else '', rd(k)) for k, n in TABS)))

REPORTS = [('transit', 'Transit report', 'year', 'Where Saturn, Jupiter, Rahu and Ketu move in your chart through the year, month by month, set against the periods you are running.', 'dasha-transit-reading.html'),
 ('love', 'Love and marriage report', 'love', 'Your 5th and 7th houses, Venus, D9 and the KP sub-lord, with the windows your chart supports for a relationship or marriage.', ''),
 ('career', 'Career report', 'career', 'Your 10th, 6th, 2nd and 11th houses, D10 and the KP sub-lord, with the windows your chart supports for a change or a rise.', ''),
 ('finance', 'Finance report', 'finance', 'Your 2nd and 11th houses, D2 and the KP sub-lords, with the windows your chart supports for income and savings. A reading of timing, not financial advice.', 'money/'),
 ('varshphal', 'Varshphal 2027 report', 'varsha', 'Your annual chart, cast for the moment the Sun returns to its birth position: the year’s rising sign, the Muntha and the year lord.', ''),
 ('lal-kitab', 'Lal Kitab report', 'lalkitab', 'Your chart read by the Lal Kitab: planet by planet, the debts of the chart, and simple remedies written for you.', ''),
 ('sade-sati', 'Sade Sati report', 'sadesati', 'Whether Sade Sati or a dhaiya is running for your Moon sign, the dates of all three phases, the house Saturn crosses in each one, and how I read each phase for your chart.', ''),
 ('saturn-transit', 'Saturn transit report 2027', 'saturn', 'Saturn in Pisces and Aries through 2027: the houses it crosses from your rising sign and your Moon, and the planets of your chart it passes over or aspects, with dates.', ''),
 ('jupiter-transit', 'Jupiter transit report 2027', 'jupiter', 'Jupiter in Leo, Cancer and Virgo through 2027: the houses it crosses from your rising sign and your Moon, and the planets of your chart it passes over or aspects, with dates.', ''),
 ('rahu-ketu-transit', 'Rahu and Ketu transit report', 'rahuketu', 'Rahu in Capricorn and Ketu in Cancer until June 2028: the two houses they cross in your chart, the planets of yours on that axis, and the dates.', ''),
 ('written-kundli', 'Written kundli report', 'kundli', 'Your whole chart in writing: every planet by sign, house, star and dignity, the twelve houses and their lords, your running periods, and a short reading of each area of life.', ''),
 ('name-analysis', 'Name analysis report', 'name', 'Your name checked against the syllables of your birth star and by its Chaldean number, set beside your birth number and destiny number.', ''),
 ('couple-matching', 'Couple matching report', 'match', 'A written guna count out of 36 for two charts, part by part, with the Manglik check for both and what the count leaves out. It is not the marriage matching reading on a call, which compares both whole charts.', '')]
REPORT_FEE = {'varshphal': 'repv', 'lal-kitab': 'replk', 'written-kundli': 'replk', 'couple-matching': 'replk'}   # every other report uses 'rep'
@page('reports/index.html', 'Written astrology reports', 'Written reports from Arihant Saini, each read from your own birth chart and sent as a PDF. Read a sample of each before you pay. The reports: transit, love and marriage, career, finance, varshphal 2027, Lal Kitab, Sade Sati, the Saturn, Jupiter and Rahu-Ketu transits, written kundli, name analysis and couple matching.',
      ld=lambda: [crumbs_ld('reports/index.html', [('Readings', 'astrology/')], 'Reports')])
def reports():
    rows = ''.join('<div class="row" id="%s"><div><h3>%s</h3><p>%s</p><p class="dots"><a href="%s">See the sample</a>%s%s</p></div><div class="price">%s<br><a class="ask" href="%s" rel="noopener">Order on WhatsApp</a></div></div>' % (
        i, n, d, href('samples/#' + tab), '<a href="%s">Download the sample PDF</a>' % href('samples/sample-%s.pdf' % tab) if tab in PDFS else '', '<a href="%s">More about this report</a>' % href(more) if more else '', fee(REPORT_FEE.get(i, 'rep')), wa('Namaste, I would like to order the ' + n + '.')) for i, n, tab, d, more in REPORTS)
    return (phead('Written reports', 'Each report is written by me from your own birth chart and sent to you as a PDF on WhatsApp. Every one has a sample you can read first.', crumbs=[('Readings', 'astrology/')])
      + sec('<h2>The reports</h2><div class="rows" style="margin-top:24px">%s</div><p class="small" style="margin-top:18px">The fee is paid before I start writing, and fees are not refunded. <a href="%s">Refund policy</a>.</p>' % (rows, href('refund-cancellation-policy.html')))
      + two('What every report has', ['Your chart and the exact positions it is read from.', 'Each check that report makes, one by one, with what your chart shows.', 'Dates where the report is about timing, or a plain “not this year”.', 'Remedies only when they fit, starting with free ones.'],
            'What to send', ['Your date, exact time and place of birth.', 'The question or the year you want read.', 'Anything that has already happened, with dates if you have them.', 'For couple matching, the birth details of both people. For a name analysis, the name as you spell it.']))

# ---------------------------------------------------------------- About, classes, vastu, gems, tools, contact, FAQ
@page('about.html', 'About Arihant Saini, Vedic and KP astrologer', 'I am Arihant Saini, a Vedic and KP astrologer and the founder of Shambhavaa. How I read a chart, what I check before naming a date, and what I will not do.',
      ld=lambda: [ld({'@context': 'https://schema.org', '@type': 'Person', 'name': 'Arihant Saini', 'jobTitle': 'Vedic and KP astrologer', 'url': SITE + 'about.html', 'worksFor': {'@type': 'Organization', 'name': 'Shambhavaa', 'url': SITE}, 'sameAs': MINE, 'knowsAbout': KNOWS, 'knowsLanguage': ['English', 'Hindi'], 'description': 'Vedic astrologer and founder of Shambhavaa. Gives one-to-one readings from exact birth details to clients in India and abroad.',
                      'hasCredential': {'@type': 'EducationalOccupationalCredential', 'name': 'Kundli Mastery Course', 'recognizedBy': {'@type': 'Organization', 'name': 'Astro Arun Pandit and Occult Gurukul'}}})])
def about():
    return (phead('Arihant Saini', 'Vedic and KP astrologer, and the founder of Shambhavaa. I work from your exact birth time, do every reading myself, and explain it in everyday words.', extra='<p class="small" style="color:var(--hot)">Kundli Mastery Course, certified by Astro Arun Pandit and Occult Gurukul.</p>')
          + facts()
      + sec('<div class="grid2"><div class="stack"><h2>How I read a chart</h2><p>I read the birth chart (D1) together with the chart for your subject, such as D9 for marriage or D10 for career. I then check the KP sub-lord, your running planetary period, and the transits of Saturn and Jupiter.</p>'
            '<p>A month is named only when all five agree. When they do not, you hear “not yet” or “no”, with the reason.</p><p><a href="%s">See the five checks on a marriage question</a></p></div><div><h3>What you will never hear from me</h3>%s</div></div>' % (
                href('marriage-astrology-consultation.html'), lines(['A date your chart does not support.', 'Fear, to sell you a gemstone. Free remedies come first.', 'Anything about death or how long someone will live.', 'Advice to skip your doctor or your lawyer.'])))
      + sec('<h2 style="color:var(--ink)">What Shambhavaa is</h2><div class="grid3" style="margin-top:28px">%s</div>' % ''.join('<div><h3>%s</h3><p class="small" style="margin-top:6px">%s</p></div>' % x for x in [
          ('One astrologer', 'I do every reading myself, on a call or in writing. No team, no call centre.'), ('Online, worldwide', 'Readings are on Google Meet or WhatsApp, in English or Hindi, with fees shown in your own currency.'),
          ('Remedies, kept honest', 'Mantra, habit and charity come first. They are traditional practices, not guaranteed cures.')]), 'band')
      + methods()
      + sec('<div class="grid2"><div class="stack"><h2>Training</h2><p>I completed the Kundli Mastery Course with Astro Arun Pandit and Occult Gurukul. I also work with the KP system and with the classical texts.</p><p class="small">A certificate shows training. It is not proof that any prediction will come true, and I do not present it as one.</p></div>'
            '<figure><img src="%s" alt="Kundli Mastery Course certificate of completion awarded to Arihant Saini" width="900" height="1248" loading="lazy" decoding="async" style="max-width:340px;border:1px solid var(--line)"></figure></div>' % href('img/kundli-mastery-certificate.webp'))
      + sec('<h2>What clients say</h2><div style="margin-top:20px">%s</div><p style="margin-top:20px"><a href="%s"><strong>Read all reviews</strong></a></p>' % (''.join(rev_fig(r) for r in REVIEWS[:2]), href('reviews/')), 'wash'))

COURSE_DESC = 'Learn Vedic astrology from the basics in live online classes with Arihant Saini, starting January 2027. Signs, planets, houses, nakshatras, dasha and how to read a chart. Fee ₹3,500 in every country.'
LEARN = ['What a birth chart is, and how to read the North Indian chart.', 'The twelve signs and the planets that rule them.', 'The nine planets and what each stands for.', 'The twelve houses and what each covers.',
 'Rising sign and house lordship: which planet rules what in a chart.', 'Strength: exalted, own sign and debilitated planets, friends and enemies.', 'Aspects and conjunctions.', 'The Moon and the 27 nakshatras.',
 'The marriage chart (D9) and the career chart (D10): what they add.', 'Vimshottari dasha: how timing works.', 'Transits of Saturn and Jupiter.', 'Reading a chart you have never seen, step by step.']
@page('classes/index.html', 'Learn astrology: the basics of Vedic astrology, live classes', COURSE_DESC,
      ld=lambda: [ld({'@context': 'https://schema.org', '@type': 'Course', 'name': 'Learn Astrology: the basics of Vedic astrology', 'description': COURSE_DESC, 'url': canon('classes/index.html'),
                      'provider': {'@type': 'Person', 'name': 'Arihant Saini', 'url': SITE + 'about.html'}, 'offers': {'@type': 'Offer', 'price': core.COURSE_INR.replace(',', ''), 'priceCurrency': 'INR', 'category': 'Paid'}})])
def classes():
    f = lambda n, l: '<div class="field"><label for="j-%s">%s</label><input id="j-%s" name="%s" type="text" maxlength="120" autocomplete="off"></div>' % (n, l, n, n)
    price = '₹' + core.COURSE_INR + '<span data-about="' + core.COURSE_INR.replace(',', '') + '"></span>'
    facts = ''.join('<div style="border-color:var(--line)"><dt>%s</dt><dd>%s</dd></div>' % x for x in [('Fee', price), ('Starts', 'January 2027'), ('How', 'Live online classes'), ('For', 'Beginners. No earlier study is needed.'), ('Dates and times', 'Sent on WhatsApp when you join')])
    return (phead('Learn astrology', 'The basics of Vedic astrology, taught live. You start from the signs, planets and houses, and finish by reading a chart you have never seen.', crumbs=[],
                  extra='<p class="fee">Starts January 2027. Fee ' + price + ', the same in every country.</p><p>' + btn('Join the course', 'classes/#join') + '</p>')
      + sec('<div class="grid2"><div class="stack"><h2>What you will learn</h2><p>The course works towards one skill: looking at a chart and saying something true about it. Each class builds on the one before.</p>' + lines(LEARN) + '</div>'
            '<div><dl class="facts" style="border-color:var(--line)">' + facts + '</dl></div></div>')
      + sec('<div class="grid2"><div class="stack"><h2 style="color:var(--ink)" id="join">Join the course</h2><p>Add your name and where you live. Your message opens in WhatsApp, and the class dates and payment details come back there.</p>'
            '<p class="small" data-only="IN">In India you pay by UPI.</p><p class="small" data-only="XX">From outside India you pay ₹' + core.COURSE_INR + ' by Wise or Remitly. Choose one and the payment link comes on WhatsApp.</p></div>'
            '<form id="join-form" novalidate><div class="fields">' + f('name', 'Your name') + f('live', 'City and country you live in') + '</div><p class="err" id="j-err" role="alert"></p>'
            '<div data-only="IN"><button type="button" class="btn dark" data-join="UPI">Join on WhatsApp</button></div>'
            '<div data-only="XX" class="acts"><button type="button" class="btn dark" data-join="Wise">Pay with Wise</button><button type="button" class="btn dark" data-join="Remitly">Pay with Remitly</button></div>'
            '<p id="j-done" hidden style="margin-top:14px">Your message is ready in WhatsApp. Press send there. <a id="j-go" href="#" target="_blank" rel="noopener">WhatsApp did not open? Press here.</a></p></form></div>', 'band')
      + sec('<div class="grid2"><h2>Before you join</h2><div>' + faq([('Do I need to know any astrology?', 'No. The course starts from the beginning.'), ('What do I need?', 'A phone or a laptop, and your own date, time and place of birth, because you practise on your own chart.'),
            ('Will I be able to read charts after this?', 'The course covers the basics of reading a chart: the rising sign, the planets by house and sign, and the period a person is running. Predicting dates takes more study and practice.'),
            ('Is the fee refunded if I stop?', 'No. Fees are not refunded once paid.')]) + '</div></div>'))

DIRS = [('East', 'Sun'), ('South-east', 'Venus'), ('South', 'Mars'), ('South-west', 'Rahu'), ('West', 'Saturn'), ('North-west', 'Moon'), ('North', 'Mercury'), ('North-east', 'Jupiter')]
@page('combined/index.html', 'Astro-vastu: your home read with your birth chart', 'Astro-vastu with Arihant Saini: the centre and the eight directions of your home read together with the planets in your birth chart.')
def vastu():
    return (phead('Astro-vastu', 'The centre and the directions of your home, read together with your birth chart.', crumbs=[], extra='<p class="fee">Astro-vastu reading %s. Read live from your birth chart and your floor plan.</p><div class="acts">%s<a data-wa href="%s" rel="noopener">Ask on WhatsApp first</a></div>' % (fee('vastu'), btn('Book the astro-vastu reading', 'book/?r=vastu'), wa('Namaste, I would like to ask about astro-vastu for my home.')))
      + sec('<div class="grid2"><div class="stack"><h2>How it works</h2><p>In vastu each direction of a home belongs to a planet, and the centre is kept open and light. In astro-vastu those directions are read against your own chart: the planets that are strong for you, and the ones that need support.</p>'
            '<p>I look at the centre of the home, where the entrance, kitchen and bedroom fall, and which directions carry your stronger and weaker planets. The advice is about use and placement. I do not ask you to rebuild.</p></div>'
            '<div class="tw"><table><thead><tr><th>Direction</th><th>Planet</th></tr></thead><tbody>%s</tbody></table></div></div>' % ''.join('<tr><td>%s</td><td>%s</td></tr>' % d for d in DIRS))
      + sec('<div class="grid2"><div class="stack"><h2 style="color:var(--ink)">See your own directions first</h2><p>The free astro-vastu tool lays your birth chart over a floor plan and shows which part of your home each planet falls in.</p><p>%s</p></div>'
            '<div class="stack"><h3>Follow astro-vastu notes</h3><p>Short notes on directions, the centre of the home and the planets go out on Threads.</p><p><a href="https://www.threads.com/@shambhavaa_astrovastu" rel="noopener">Threads: @shambhavaa_astrovastu</a></p></div></div>' % btn('Open the astro-vastu tool', 'tools/astro-vastu/', 'dark'), 'band')
      + two('What to send', ['A floor plan or a simple sketch, with north marked.', 'Your date, exact time and place of birth.', 'What you want from the home: rest, work, money, or peace in the family.'], 'What you will not get', ['Demolition or costly changes.', 'Objects to buy as cures.', 'A guarantee. Vastu is a traditional practice, and results are not promised.']))

STONES = [('Sun', 'Ruby', 'Manik'), ('Moon', 'Pearl', 'Moti'), ('Mars', 'Red coral', 'Moonga'), ('Mercury', 'Emerald', 'Panna'), ('Jupiter', 'Yellow sapphire', 'Pukhraj'), ('Venus', 'Diamond or white sapphire', 'Heera'),
          ('Saturn', 'Blue sapphire', 'Neelam'), ('Rahu', 'Hessonite', 'Gomed'), ('Ketu', 'Cat’s eye', 'Lehsunia')]
@page('gems/index.html', 'Gemstones, suggested from your birth chart', 'Gemstones at Shambhavaa are suggested only when your birth chart supports them: the nine stones, how a stone is chosen, what you are told before you pay, and a free guide by rising sign.')
def gems():
    return (phead('Gemstones', 'Suggested only when your chart supports the stone. Free remedies come first.', crumbs=[], extra='<div class="acts"><a class="btn" href="%s" rel="noopener">Ask about a stone</a><a href="%s">Rudraksha</a></div>' % (wa('Namaste, I would like to ask whether a gemstone suits my chart.'), href('rudraksha/')))
      + sec('<div class="grid2"><div class="stack"><h2>The nine stones</h2><p>Each planet has a stone linked with it by tradition. Wearing it is meant to strengthen that planet, which helps only when the planet works in your favour.</p><p>%s</p></div>'
            '<div class="tw"><table><thead><tr><th>Planet</th><th>Stone</th><th>Hindi name</th></tr></thead><tbody>%s</tbody></table></div></div>' % (btn('See the guide for your rising sign', 'tools/gemstone-by-rising-sign/', 'dark'), ''.join('<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td></tr>' % x for x in STONES)))
      + two('How a stone is suggested', ['Your chart is read first. A stone is named only for a planet that rules a helpful house for you and is weak.', 'A mantra, a habit or charity is offered first, at no cost.', 'If a stone fits, you are told which one, the weight, the metal, the finger and the day to begin.', 'A planet that rules a difficult house for you is never strengthened with a stone.'],
            'What you are told before you pay', ['The weight in carats and ratti.', 'Where the stone comes from, and whether it has been heated or treated.', 'Its lab certificate, with photographs of the stone.', 'The price for that exact stone, quoted on WhatsApp.', 'Shipping from India, loose or set in silver or gold.'])
      + sec('<p class="lede">Gemstones are a traditional remedy in Vedic astrology. They are not medicine, and no result is promised from wearing one.</p>', 'band'))

MUKHI = [('1 mukhi', 'Sun'), ('2 mukhi', 'Moon'), ('3 mukhi', 'Mars'), ('4 mukhi', 'Mercury'), ('5 mukhi', 'Jupiter'), ('6 mukhi', 'Venus'), ('7 mukhi', 'Saturn'), ('8 mukhi', 'Rahu'), ('9 mukhi', 'Ketu')]
@page('rudraksha/index.html', 'Rudraksha, suggested from your birth chart', 'Rudraksha at Shambhavaa: what the beads are, the planet linked with each mukhi from one to nine, how a bead is chosen from your chart, and what you are told before you pay.')
def rudraksha():
    return (phead('Rudraksha', 'Beads chosen from your chart, with the details in writing before you pay.', crumbs=[], extra='<div class="acts"><a class="btn" href="%s" rel="noopener">Ask about rudraksha</a><a href="%s">Gemstones</a></div>' % (wa('Namaste, I would like to ask which rudraksha suits my chart.'), href('gems/')))
      + sec('<div class="grid2"><div class="stack"><h2>What a rudraksha is</h2><p>A rudraksha is the dried seed of the rudraksha tree, worn as a single bead or strung as a mala and used in prayer. The lines running down a bead are its faces, or mukhi.</p>'
            '<p>By tradition each mukhi is linked with a planet, so a bead can be chosen the same way a gemstone is: for a planet that works in your favour.</p></div>'
            '<div class="tw"><table><thead><tr><th>Bead</th><th>Planet linked with it</th></tr></thead><tbody>%s</tbody></table><p class="small" style="margin-top:10px">Beads of ten mukhi and more are suggested for particular cases.</p></div></div>' % ''.join('<tr><td><strong>%s</strong></td><td>%s</td></tr>' % x for x in MUKHI))
      + two('How a bead is suggested', ['Your chart is read first, and the bead is chosen for a planet that helps you.', 'Five mukhi is the common bead and is worn by many people without a reading.', 'You are told how to wear it and on which day to begin.'],
            'What you are told before you pay', ['The mukhi, the size in millimetres and where the bead grew.', 'A lab certificate for the bead, with photographs.', 'The price for that exact bead, quoted on WhatsApp.', 'Shipping from India.'])
      + sec('<p class="lede">Rudraksha is worn as a traditional and devotional practice. It is not medicine, and no result is promised from wearing one.</p>', 'band'))

METHODS = [('Vedic astrology', 'The classical Indian system: houses, lords, strength and the divisional charts such as D9 and D10.'), ('KP', 'The Krishnamurti method. The sub-lord of a house cusp gives a plain yes or no before any date is named.'),
           ('Jaimini', 'A second classical system, used to cross-check career and marriage through its own karakas.'), ('Lal Kitab', 'A North Indian tradition known for simple, low-cost remedies.'),
           ('Numerology', 'Your birth and name numbers, read on their own or beside the chart.'), ('Astro-vastu', 'The directions of your home read against the planets in your chart.'),
           ('Astro-psychology', 'How your Moon, Mercury and rising sign shape the way you think, decide and react.')]
def methods(): return sec('<h2>What I work with</h2><p class="lede" style="margin-top:14px">One chart, read through more than one system, so that each checks the others.</p><div class="grid3" style="margin-top:28px">%s</div>' % ''.join('<div><h3>%s</h3><p class="small" style="margin-top:6px">%s</p></div>' % x for x in METHODS))

import toolpages, newtools
import janma   # the rewritten Janma finder registers itself with newtools, so it must be imported before TOOLS is built
TOOLS = ([('How will your day be?', 'today/', 'Today for your Moon sign, from where the Moon is right now. Updates by itself every day.'),
          ('<span lang="hi">आज का राशिफल</span> (Hindi)', 'aaj-ka-rashifal/', 'The same daily reading in Hindi. <span lang="hi">चंद्र राशि से आज का दिन, हिंदी में।</span>')] + [(n, 'tools/%s/' % sl, sh) for sl, n, sh in newtools.NEW[:3]] + [(toolpages.T[t]['name'], 'tools/%s/' % t, toolpages.T[t]['short']) for t in toolpages.ORDER]
         + [('Astro-vastu directions', 'tools/astro-vastu/', 'Where each planet of your chart falls in your home, by direction.')] + [(n, 'tools/%s/' % sl, sh) for sl, n, sh in newtools.NEW[3:]])
_j = next(t for t in TOOLS if t[1] == 'tools/janma-finder/'); TOOLS.remove(_j); TOOLS.insert(next(i for i, t in enumerate(TOOLS) if t[1] == 'tools/five-minute-kundli/') + 1, _j)   # keep the birth time tool beside the kundli
core.MENU_TOOLS = TOOLS
@page('tools/index.html', 'Free Vedic astrology tools: kundli, matching, Sade Sati', 'Free Vedic astrology tools from Shambhavaa: Moon sign and nakshatra, kundli matching, Sade Sati dates, a 5-minute kundli, birth time rectification, name check, astro-vastu directions and more.')
def tools():
    return (phead('Free tools', 'Look at your own chart before you book. The tools are free, they run in your own browser, and nothing you type is stored.', crumbs=[])
      + sec('<h2>The tools</h2><div class="rows" style="margin-top:24px">%s</div>' % ''.join('<div class="row"><div><h3><a href="%s">%s</a></h3><p>%s</p></div><div><a class="btn line" href="%s">Open</a></div></div>' % (href(u), n, d, href(u)) for n, u, d in TOOLS))
      + sec('<h2 style="color:var(--ink)">A tool shows where things are. It cannot tell you when.</h2><p class="lede" style="margin-top:14px">Timing needs five checks done by hand. In a reading, I do them for your question and name the months.</p><p style="margin-top:20px">%s</p>' % btn('See the readings', 'astrology/', 'dark'), 'band'))

@page('contact.html', 'Contact Shambhavaa', 'Reach Shambhavaa on WhatsApp at +91 90579 18251, and see where to follow Shambhavaa on Threads, Instagram, YouTube and WhatsApp.')
def contact():
    return (phead('Contact', 'The quickest way to reach me is WhatsApp.', crumbs=[], extra='<p><a class="btn" href="%s" rel="noopener">WhatsApp +91 90579 18251</a></p>' % ASK)
      + sec('<div class="grid2"><div class="stack"><h2>When readings happen</h2><p>There are no fixed hours. After you book, I agree a time with you on WhatsApp, in your own time zone.</p><p class="small">Messages are usually answered within a day.</p>%s</div>'
            '<div><h2>Follow</h2><div style="margin-top:20px">%s</div></div></div>' % ('<h2 style="margin-top:36px">Email</h2><p>For anything that does not fit in a message: <a href="mailto:%s">%s</a>. For a booking or a quick question, WhatsApp is faster.</p>' % (EMAIL, EMAIL) if EMAIL else '', lines(['<a href="%s" rel="noopener">%s</a>' % x for x in FOLLOW]))))

ALL_FAQ = HOME_FAQ + BOOK_FAQ + [('How is a date worked out?', 'Five checks: the birth chart, the chart for that subject, the KP sub-lord, your running period and the transits of Saturn and Jupiter. A month is named only when all five agree.'),
 ('Are remedies part of the reading?', 'Yes, when they fit your chart. Free ones such as a mantra, a habit or charity come first. They are traditional practices and nothing is promised from them.'),
 ('Can I see what I will get before I pay?', 'Yes. The sample files show a Year ahead report and a birth time rectification for an invented person.'),
 ('Do you predict death or illness?', 'No. I do not say anything about death or how long someone will live, and I do not give medical advice.'),
 ('Who can book?', 'Adults, 18 or older, asking about themselves, or about another adult with that person’s consent.')]
@page('faq.html', 'Questions and answers about Shambhavaa readings', 'Answers to common questions about Shambhavaa readings: birth time, how dates are worked out, payment, remedies, language and who can book.', ld=lambda: [faq_ld(ALL_FAQ)])
def faqpage(): return phead('Questions and answers', 'What people ask before they book.', crumbs=[], deep=False).replace('<h1>', '<h1 style="color:var(--key)">') + '<div class="wrap" style="padding-bottom:var(--gap)"><div style="max-width:820px">%s</div></div>' % faq(ALL_FAQ)

# ---------------------------------------------------------------- Policies
def policy(path, title, desc, h1, md, **kw):
    def fn(): return phead(h1, desc, crumbs=[], deep=False).replace('<h1>', '<h1 style="color:var(--key)">') + '<div class="wrap" style="padding-bottom:var(--gap)"><div class="prose">%s<p class="small">Last updated: 22 December 2026.</p></div></div>' % md
    PAGES.append(dict(path=path, title=title, desc=desc, fn=fn, **kw))
policy('privacy-policy.html', 'Privacy policy', 'What this site collects, what it does not, and how to ask for your details to be deleted.', 'Privacy',
 ('<h2>What this site collects</h2><p>The booking form does not send your details to a server. It puts your words into a WhatsApp message, which you read and send yourself.</p><h2>Reviews</h2><p>When you post a review, the name you choose to show, your country, the reading you took and your review are saved in a Google Sheet that I keep, and shown on the reviews page. Nothing else is saved. To have your review removed, write to me on WhatsApp.</p>' if core.REVIEWS_API else
  '<h2>What this site collects</h2><p>Nothing is stored by this site. The booking form and the review form do not send your details to a server. They put your words into a WhatsApp message, which you read and send yourself.</p>') +
 '<h2>What I receive</h2><p>When you send that message, I receive it on WhatsApp: your name, your birth details, your question and where you live. I use them only to prepare and give your reading.</p>'
 '<h2>Fees by country</h2><p>The page reads your device’s time zone to show fees in your currency. This happens in your browser and is not sent anywhere.</p>'
 '<h2>Payment</h2><p>You pay in your own UPI, Wise or Remitly app. This site never sees your card, bank or UPI details.</p>'
 '<h2>Cookies, ads and tracking</h2><p>The reading, booking and policy pages set no cookies and load nothing from other companies. Article and guide pages load Google AdSense, which may set cookies to show ads once ads are switched on. You can manage this in <a href="https://adssettings.google.com/" rel="noopener">Google’s ad settings</a>.</p>'
 '<h2>Free tools</h2><p>The tools work out your chart in your own browser. To find the place you type, they ask a public place-name service (Open-Meteo) for its position and time zone. Only the place name is sent, never your name or birth date.</p>'
 '<h2>Reviews</h2><p>A review is published only with your agreement, under the name you choose. Birth details are never published.</p>'
 '<h2>Deleting your details</h2><p>To have your messages and birth details deleted, ask me on WhatsApp at +91 90579 18251.</p><h2>Children</h2><p>Shambhavaa is for adults, 18 or older.</p>')
policy('terms-and-conditions.html', 'Terms and conditions', 'The terms on which Shambhavaa readings are given: fees and payment, what a reading covers, and how your details are used.', 'Terms',
 '<h2>The service</h2><p>Shambhavaa offers astrology readings by Arihant Saini, on a call or in writing. A reading is guidance based on Vedic and KP astrology. It is not medical, legal, financial or psychological advice, and no outcome is guaranteed.</p>'
 '<h2>Who can book</h2><p>You must be 18 or older. You may ask about yourself, or about another adult with that person’s consent.</p>'
 '<h2>Fees and payment</h2><p>Fees are shown on this site in your currency. Payment is made before the reading: by UPI in India, and by a Wise or Remitly link from other countries. Fees are not refunded; see the refunds page.</p>'
 '<h2>Your details</h2><p>You are responsible for the accuracy of the birth details you send. A reading can only be as accurate as the birth time it is based on.</p>'
 '<h2>Your decisions</h2><p>What you decide after a reading is your own choice and responsibility.</p><h2>Content</h2><p>The text, images and tools on this site belong to Shambhavaa and may not be copied without permission.</p>'
 '<h2>Law</h2><p>These terms are governed by the laws of India.</p>')
policy('disclaimer.html', 'Disclaimer', 'What an astrology reading from Shambhavaa is and what it is not: guidance from tradition, not medical, legal or financial advice.', 'Disclaimer',
 '<p>Astrology is a traditional system of guidance. A reading from Shambhavaa is an interpretation of your birth chart, and it is offered for your reflection and planning.</p>'
 '<ul><li>It is not medical, legal, financial or psychological advice. For those, see a qualified professional.</li><li>No result is guaranteed, from a reading or from any remedy, gemstone or rudraksha.</li>'
 '<li>Remedies such as mantra, charity and habits are traditional practices. They are not cures.</li><li>I do not predict death, lifespan or the sex of a child.</li><li>The decisions you make remain your own.</li></ul>')
policy('refund-cancellation-policy.html', 'Refunds and cancellation', 'Fees are not refunded. How a change of time and a missed reading are handled.', 'Refunds and cancellation',
 '<h2>No refunds</h2><p>Fees are not refunded once paid. Every reading is prepared for you personally, and work on your chart begins when you book. There is one exception, set out below.</p>'
 '<h2>Changing your time</h2><p>If you need a different time, message me on WhatsApp before your reading is due and I will give you a new one.</p>'
 '<h2>If you miss your reading</h2><p>If you miss your time without a message, the reading counts as taken.</p>'
 '<h2>If I cannot take your reading</h2><p>I tell you at once and give you a new time. If no time can be found at all, I return your fee in full. This is the only case in which a fee is returned.</p><h2>Questions</h2><p>Message me on WhatsApp at +91 90579 18251.</p>')

@page('404.html', 'Page not found', 'The page you asked for is not here. Use the menu to find readings, free tools and articles on Shambhavaa.', noindex=True)
def notfound(): return phead('This page is not here', 'It may have moved. These will get you where you were going.', crumbs=[], extra='<div class="acts">%s<a href="%s">See the readings</a></div>' % (btn('Go to the home page', ''), href('astrology/')))

# ---------------------------------------------------------------- Old addresses that now point somewhere else
MOVED = {'posts/venus-and-health-framework.html': 'posts/venus-in-all-12-houses.html', 'consultation-process.html': 'book/', 'remedies-consultation.html': 'vedic-kundli-reading.html', 'nakshatra-reading.html': 'vedic-kundli-reading.html', 'rahu-ketu-kaal-sarpa-consultation.html': 'vedic-kundli-reading.html',
         'vastu-consultation.html': 'combined/', 'vastu/index.html': 'combined/', 'tarot-reading-consultation.html': 'astrology/', 'fusion-os.html': 'tools/janma-finder/',
         'cookie-policy.html': 'privacy-policy.html', 'tools/compatibility/index.html': 'tools/kundli-matching/', 'tools/third-chart/index.html': 'tools/'}
# Addresses Google still asks for. OrdinHR pages now live under /payroll/; old article links used post.html?id=slug.
PAYROLL = ['services/index.html', 'services/payroll-management.html', 'services/labour-compliance.html', 'services/hr-operations.html', 'industries.html', 'products.html', 'solutions.html', 'terms-of-use.html']
def away(url):
    return '<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><title>This page has moved</title><link rel="canonical" href="%s"><meta http-equiv="refresh" content="0; url=%s"><meta name="robots" content="noindex"></head><body><p>This page has moved. <a href="%s">Go to the new page</a>.</p></body></html>\n' % (url, url, url)
def old_post():
    slugs = sorted(legacy.POSTS)
    return ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><title>This article has moved | Shambhavaa</title><link rel="canonical" href="%sarticles.html"><meta name="robots" content="noindex">'
            '<script>(function(){var k=%s,m=/[?&]id=([a-z0-9-]+)/.exec(location.search),t=m&&k.indexOf(m[1])>=0?"posts/"+m[1]+".html":"articles.html";location.replace(t)})()</script>'
            '<noscript><meta http-equiv="refresh" content="0; url=articles.html"></noscript></head><body><p>This article has moved. <a href="articles.html">See all articles</a>.</p></body></html>\n' % (SITE, json.dumps(slugs)))
def stub(src, to):
    core.CUR = src; u = href(to)
    return '<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><title>This page has moved | Shambhavaa</title><link rel="canonical" href="%s"><meta http-equiv="refresh" content="0; url=%s"><meta name="robots" content="noindex"></head><body><p>This page has moved. <a href="%s">Go to the new page</a>.</p></body></html>\n' % (canon(to + ('index.html' if to.endswith('/') else '')), u, u)

KEPT_OLD = ['articles.html', 'editorial-policy.html'] + [t[1] for t in TOOLS] + ['resources/' + x + '.html' for x in ['how-career-is-judged-from-kundli', 'how-d10-chart-helps-career-prediction', 'how-marriage-timing-is-checked', 'how-to-prepare-for-astrology-consultation', 'how-vedic-kundli-reading-works', 'vedic-astrology-research-library', 'why-astrology-remedies-need-full-chart-analysis', 'why-dasha-and-transit-must-be-read-together', 'why-navamsa-is-important-for-marriage']] + [
        'posts/' + x + '.html' for x in ['aries-in-all-12-houses-vedic-astrology', 'how-to-judge-mahadasha-results-from-d1-d9-and-transit', 'ketu-mahadasha-to-venus-mahadasha', 'kundli-matching-before-marriage-36-gunas-manglik-dosha', 'leo-in-all-12-houses-vedic-astrology', 'sun-and-venus-in-1st-house', 'sun-in-12-houses-vedic-astrology', 'sun-in-1st-house-vedic-astrology', 'venus-and-health-framework', 'venus-in-10th-house-reputation-career-public-life', 'venus-in-1st-house', 'venus-in-8th-house-love-intimacy-health-transit', 'venus-in-all-12-houses', 'venus-in-houses-relationship-style', 'why-rahu-makes-you-obsessive', 'why-saturn-creates-emotional-isolation']]

OLD_PREVIEWS = ['assets/om_bg.webp', 'assets/cosmic_banner.png', 'assets/venus_houses.png', 'assets/venus-8th-house.jpg', 'assets/service-marriage.webp', 'assets/blog/sun/sun-venus-1st-house-kundali.svg',
                'assets/blog/sun/sun-in-12-houses-hero.png', 'assets/blog/sun/sun-1st-house-identity-hero.png', 'assets/blog/saturn/saturn-isolation-hero.png', 'assets/blog/rahu/rahu-obsession-hero.png',
                'assets/blog/leo/leo-in-all-12-houses-hero.jpg', 'assets/blog/ketu/ketu-mahadasha-to-venus-mahadasha-hero.png', 'assets/blog/aries/aries-source-credibility.svg']
import legacy, forecast2027, today, abroad
import hindi   # the Hindi daily reading and the Hindi 2027 pages, each paired with its English page
KEPT = []

if __name__ == '__main__':
    for p in PAGES:   # 'SAMPLES' in fact tables stands for the samples page
        if 'fn' in p:
            f0 = p['fn']; p['fn'] = (lambda f0=f0: f0().replace('SAMPLES#', href('samples/') + '#'))
    urls = [canon(p['path']) for p in PAGES if not p.get('noindex')] + [SITE + k for k in KEPT]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join('<url><loc>%s</loc></url>\n' % u for u in urls) + '</urlset>\n'
    extra = {'sitemap.xml': sitemap, 'robots.txt': 'User-agent: *\nAllow: /\nDisallow: /admin\nDisallow: /worklanceo/admin\n\n# AI assistants and AI search may read and cite this site.\n%s\nAllow: /\nDisallow: /admin\nDisallow: /worklanceo/admin\n\nSitemap: %ssitemap.xml\nSitemap: %sworklanceo/sitemap.xml\n' % ('\n'.join('User-agent: ' + x for x in AI_BOTS), SITE, SITE), 'ads.txt': 'google.com, %s, DIRECT, f08c47fec0942fa0\n' % ADSENSE.replace('ca-', ''),
             'reviews.json': json.dumps(REVIEWS, ensure_ascii=False, indent=1), '.nojekyll': '',
             'llms.txt': LLMS_HEAD + ''.join('- [%s](%s): %s\n' % (p['title'], canon(p['path']), p['desc']) for p in PAGES if not p.get('noindex'))}
    for src, to in MOVED.items(): extra[src] = stub(src, to)
    for f in PAYROLL: extra[f] = away(SITE + 'payroll/' + f.replace('/index.html', '').replace('.html', ''))
    extra['post.html'] = old_post()
    extra['BingSiteAuth.xml'] = '<?xml version="1.0"?>\n<users>\n\t<user>A374BF1B7B24C92736D1A741FD2D8EFC</user>\n</users>\n'   # Bing Webmaster Tools: the same account code the journal already uses
    extra['90b17837b702935c7c273efb018646ef.txt'] = '90b17837b702935c7c273efb018646ef'   # IndexNow key: lets Bing and other engines accept change notices for this site
    extra.update(toolpages.files()); extra.update(newtools.files()); extra.update(today.files()); extra.update(hindi.files())
    write_all(extra)
    toolpages.copy_binaries(core.OUT)
    # Link previews saved by Threads, Facebook and others still ask for the old site's preview pictures. Give each old address the new picture.
    from PIL import Image
    share = Image.open(os.path.join(core.OUT, 'img', 'share.jpg')).convert('RGB')
    for old in OLD_PREVIEWS:
        dst = os.path.join(core.OUT, old); os.makedirs(os.path.dirname(dst), exist_ok=True)
        if old.endswith('.svg'): open(dst, 'w', encoding='utf-8').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="#532B2D"/><text x="600" y="335" text-anchor="middle" font-family="Georgia,serif" font-size="96" fill="#F8F2E9">Shambhavaa</text></svg>')
        elif old.endswith('.png'): share.quantize(96).save(dst, optimize=False)
        elif old.endswith('.webp'): share.save(dst, 'WEBP', quality=80)
        else: share.save(dst, 'JPEG', quality=82)
    core.stamp_assets()   # last: every page's script and style addresses get a version, so a deploy is seen at once
    print(len(PAGES), 'pages,', len(MOVED), 'moved addresses,', len(urls), 'addresses in the sitemap')
