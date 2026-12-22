# One page for clients outside India: the fees in each currency, how payment and the call work across time zones.
# One page on purpose. A page per country would repeat the same words with the currency changed.
from core import *

PATH = 'consultation-from-abroad/index.html'
COLS = [('US', 'United States'), ('GB', 'United Kingdom'), ('EU', 'Europe'), ('AU', 'Australia'), ('CA', 'Canada')]
ROWS = [('One question, answered in writing', 'one', 'one-question/'), ('One-topic session on a call', 'topic', 'one-topic-session/'), ('Full reading on a call, 30 to 45 minutes', 'full', 'vedic-kundli-reading.html'),
        ('Marriage matching, two charts', 'match', 'kundli-matching-consultation.html'), ('Manifest with your birth chart', 'manifest', 'manifest/'), ('Life Blueprint, three sessions', 'blueprint', 'life-blueprint/')]
FAQS = [('Which currency do I pay in?', 'The site shows US dollars, pounds, euros, Australian dollars or Canadian dollars from your time zone. Everywhere else, including the UAE and Singapore, the fee is the US dollar one.'),
        ('How do I pay from outside India?', 'By Wise or Remitly. You choose one on the booking page and I send the payment link on WhatsApp. Both are money transfer services: you pay them from your own bank account or card. Fees are not refunded once paid.'),
        ('What time are the calls?', 'There are no fixed hours. After you book, we agree a time on WhatsApp that works in both time zones. A full reading is a 30 to 45 minute call, and you get a written summary afterwards.'),
        ('I was born outside India. Can you read my chart?', 'Yes. A birth chart is cast for the place and local time of birth, wherever that is. Give the birth time as it was on the clock at the birthplace, not converted to where you live now.'),
        ('I do not know my exact birth time.', 'Tell me what you do know. The free birth time finder on this site narrows it from dated events in your life, and I can check it further in a birth time rectification reading.'),
        ('Is the reading in English?', 'Yes. Readings are in English or Hindi, whichever you prefer.')]

def page_():
    def fn():
        head = '<th scope="col">Reading</th>' + ''.join('<th scope="col">%s</th>' % n for _, n in COLS)
        body = ''.join('<tr><th scope="row"><a href="%s">%s</a></th>%s</tr>' % (href(u), n, ''.join('<td>%s%s</td>' % (FEES[c]['s'], FEES[c][k]) for c, _ in COLS)) for n, k, u in ROWS)
        steps = [('Choose a reading', 'One question is the lightest way to start. A full reading covers your whole chart on a call.'),
                 ('Send your birth details', 'On the booking page: your name, date, time and city of birth, and the country you live in now.'),
                 ('Pay by Wise or Remitly', 'You pick one, and I send the payment link on WhatsApp.'),
                 ('We agree a time', 'There are no fixed hours. We settle a time on WhatsApp that suits both time zones.')]
        return (phead('Vedic astrology readings from outside India', 'For clients in the United States, the United Kingdom, Canada, Australia, Europe, the UAE and elsewhere. The fee is in your own currency, payment is by Wise or Remitly, and the call is at a time that suits us both.', crumbs=[('Readings', 'astrology/')])
          + sec('<h2>Fees by country</h2><div class="tw" style="margin-top:28px"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div><p class="small" style="margin-top:16px">Every other country pays the US dollar fee. Written reports and the live course are on their own pages: <a href="%s">reports</a>, <a href="%s">learn astrology</a>.</p>' % (head, body, href('reports/'), href('classes/')))
          + sec('<h2>How it works from abroad</h2><div class="steps4" style="margin-top:28px">%s</div><div class="acts" style="margin-top:32px">%s<a data-wa href="%s" rel="noopener">Ask on WhatsApp first</a></div>' % (
              ''.join('<div><p class="tag" style="color:var(--deep)">Step %d</p><h3 style="margin-top:6px">%s</h3><p class="small" style="margin-top:6px">%s</p></div>' % (i + 1, a, b) for i, (a, b) in enumerate(steps)), btn('Book a reading', 'book/', 'dark'), WA), 'band')
          + sec('<div class="grid2"><div class="stack"><h2>Your birth details, wherever you were born</h2><p>A chart is cast for the place and the local time of birth. If you were born in Mumbai and live in Toronto, the chart uses Mumbai and the time on the clock there. If you were born in London or Houston, it uses that city. Daylight saving time at the birthplace is taken into account.</p>'
                '<p>Not sure of the time? The <a href="%s">free birth time finder</a> narrows it from dated events in your life.</p></div>'
                '<div class="stack"><h2>What is the same everywhere</h2><ul class="lines"><li>I do every reading myself.</li><li>Readings are in English or Hindi.</li><li>You get plain answers, including a plain no when the chart does not support something.</li><li>No result is guaranteed, and fees are not refunded once paid.</li></ul></div></div>' % href('tools/janma-finder/'))
          + sec('<div class="grid2"><h2>Common questions</h2><div>%s</div></div>' % faq(FAQS), 'wash'))
    PAGES.append(dict(path=PATH, title='Vedic astrology readings from outside India: fees and how it works', seo='Vedic astrologer online for clients outside India', fn=fn,
                      desc='Vedic astrology readings by Arihant Saini for clients in the US, UK, Canada, Australia, Europe and the UAE: fees in your currency, payment by Wise or Remitly, calls across time zones.',
                      ld=lambda: [crumbs_ld(PATH, [('Readings', 'astrology/')], 'Readings from outside India'), faq_ld(FAQS)]))
page_()
