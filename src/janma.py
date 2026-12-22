# Janma finder: narrows an uncertain birth time from dated life events. This file registers the page; its script is tool-janma.js.
# It replaces the old Janma finder at the same address. The method table below (houses and planet for each event) is the one source
# for the form, the "about" copy and the script, which reads it from the page.
import json
from core import *
import newtools
from newtools import fld, birth, two_col, H2

MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
# key, name in the form, short name in the result, houses read for it, its planet, what that planet is traditionally linked with
EVENTS = [
    ('marriage', 'Marriage', 'Marriage', [7, 2, 11], 'Venus', 'marriage'),
    ('child', 'Birth of first child', 'First child', [5, 2, 11], 'Jupiter', 'children'),
    ('job', 'First job or start of own work', 'First job or own work', [10, 6, 2], 'Saturn', 'work and service'),
    ('rise', 'A big rise or change in career', 'Career rise or change', [10, 11, 6], 'Sun', 'standing and recognition'),
    ('move', 'Moved to another city or country', 'Move', [12, 9, 3, 4], 'Rahu', 'faraway places'),
    ('home', 'Bought a home or property', 'Home or property', [4, 11, 2], 'Mars', 'land and property'),
]
SLOTS = [(0, 'After midnight (12 am to 4 am)'), (1, 'Early morning (4 am to 8 am)'), (2, 'Morning (8 am to 12 noon)'), (3, 'Afternoon (12 noon to 4 pm)'), (4, 'Evening (4 pm to 8 pm)'), (5, 'Night (8 pm to midnight)')]
WITHIN = [(15, '15 minutes either side'), (30, '30 minutes either side'), (60, '1 hour either side'), (120, '2 hours either side')]
KNOW = [('rough', 'Roughly known'), ('part', 'A part of the day'), ('none', 'Not known at all')]

def _sel(i, label, opts, first='', chosen=None):
    return '<div class="field"><label for="%s">%s</label><select id="%s">%s%s</select></div>' % (i, label, i, '<option value="">%s</option>' % first if first else '',
        ''.join('<option value="%s"%s>%s</option>' % (v, ' selected' if v == chosen else '', t) for v, t in opts))
def _event(n):
    p = 'jf-e%d' % n
    return '<div class="jf-ev"%s>%s%s%s%s</div>' % (' hidden' if n > 3 else '', _sel(p + '-type', 'Event %d' % n, [(k, name) for k, name, *_ in EVENTS], 'Choose'), _sel(p + '-mon', 'Month', list(enumerate(MONTHS, 1)), 'Month'),
        fld(p + '-year', 'Year', 'text', ' inputmode="numeric" maxlength="4"'), fld(p + '-day', 'Day', 'text', ' inputmode="numeric" maxlength="2" placeholder="optional"'))

# The same date and place search as the other tools. The time field moves down, under "Roughly known".
_time = fld('jf-time', 'Time of birth', 'time')
_birth = birth('jf')
assert _time in _birth, 'newtools.birth() has changed: the Janma finder needs its time field taken out'
_birth = _birth.replace(_time, '<div></div>')
_data = e(json.dumps({k: {'name': short, 'houses': hs, 'sig': sig, 'of': of} for k, _, short, hs, sig, of in EVENTS}))

FORM = (
    '<p class="small" style="margin-bottom:28px">Want to see it work first? <button type="button" class="mini" id="jf-example" style="margin-left:6px">Try an example</button></p>'
    + H2 % 'The birth' + _birth
    + '<p class="small" style="margin:-8px 0 40px">Nothing you type is stored. Only the place name goes to a public map service, to find its position.</p>'
    + H2 % 'What do you know about the time?'
    + '<div class="opts" role="radiogroup" aria-label="What do you know about the time?">%s</div>' % ''.join('<label><input type="radio" name="jf-know" value="%s"%s> %s</label>' % (v, ' checked' if v == 'rough' else '', t) for v, t in KNOW)
    + '<div id="jf-rough" class="fields" style="margin-top:20px">%s%s</div>' % (fld('jf-time', 'Rough time of birth', 'time'), _sel('jf-within', 'Sure within', WITHIN, chosen=60))
    + '<div id="jf-part" class="fields" style="margin-top:20px" hidden>%s<div></div></div>' % _sel('jf-slot', 'Which part of the day', SLOTS, chosen=2)
    + '<p id="jf-none" class="small" style="margin:20px 0" hidden>The whole day is checked, from midnight to midnight.</p>'
    + '<div style="margin-top:20px">' + H2 % 'Life events'
    + '<p class="small" style="margin-bottom:20px">Up to six. Give the month and year, and the day if you know it. Two or more events are needed to rank the rising signs.</p>'
    + '<div id="jf-events" data-ev="%s">%s</div>' % (_data, ''.join(_event(n) for n in range(1, 7)))
    + '<p style="margin:4px 0 32px"><button type="button" class="btn line" id="jf-add">Add another event</button></p></div>')

def _about():
    rows = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (short, ', '.join(str(h) for h in hs), sig) for _, _, short, hs, sig, _ in EVENTS)
    return two_col('How it works',
        '<p>The rising sign changes about every two hours. It decides which house each planet falls in, so an hour’s error in the birth time can give a different chart.</p>'
        '<p>This tool tries a birth time every two minutes across your window. For each one it works out the rising sign, the houses, and the planetary periods (Vimshottari dasha) that were running on the date of each event.</p>'
        '<p>In Vedic astrology an event is traditionally read from certain houses and one planet. An event scores 2 points if the lord of the sub-period is linked with it, and 1 point if the lord of the main period is. '
        'A lord is linked if it rules one of the event’s houses, sits in one of them, or is the event’s planet. For Rahu and Ketu the lord of the sign they sit in counts too.</p>'
        '<div class="tw"><table><thead><tr><th>Event</th><th>Houses</th><th>Planet</th></tr></thead><tbody>%s</tbody></table></div>'
        '<p class="small">It uses the star-based zodiac (Lahiri), whole-sign houses and a 365.25-day year.</p>' % rows,
        'What it can and cannot tell you',
        '<p>It shows which rising signs fit your events, and which do not. When two signs score within a point of each other it says so, and it does not pick one.</p>'
        '<p>A lead of two points is called slight, and it is not enough to rely on. A clear lead needs four or more events, a lead of three points or more, and the full score or very close to it.</p>'
        '<p>Even a clear lead is a lead, not proof. Dates that have nothing to do with a chart still reach one in up to about 10 windows in 100, and the result tells you the figure for your window.</p>'
        '<p>It never names a minute. The smallest answer is a window of time.</p>'
        '<p>The exact minutes need the divisional charts and a conversation with you. I do that in a birth time rectification reading.</p>'
        '<p>Nothing you type is stored. Only the place name goes to a public map service, to find its position.</p>'
        '<p><a class="btn dark" id="jf-rect" href="%s">Birth time rectification reading</a></p>' % href('birth-time-rectification/'))

newtools.tool('janma-finder', 'Janma finder', 'Janma finder: narrow an uncertain birth time from life events',
    'A free birth time rectification tool. Enter the date and place of birth, what you know about the time, and a few dated life events. It shows which rising signs fit those events best. Nothing is stored.',
    'For a birth time you are not sure of. It tries a time every two minutes and shows which rising signs fit your dated life events.', FORM, _about,
    'Narrows an uncertain birth time from dated life events.', 'jf', 'Narrow the birth time',
    faqs=[('Can this find my exact birth time?', 'No. It shows which rising signs fit your dated life events, and sometimes a part of one. It never names a minute. The exact minutes need the divisional charts and a conversation, which I do in a birth time rectification reading.'),
          ('How many life events do I need?', 'Two at the least, to rank the rising signs. Four to six separate them better. Events with a clear date work best: marriage, a first child, a first job, a big career change, a move, or buying a home. Add the day where you know it.'),
          ('What if two rising signs score the same?', 'Then the events you gave do not separate them, and the result says so plainly. A lead of two points is only a slight lead. Add more dated events and run it again.'),
          ('Is my birth data stored?', 'No. Everything is worked out in your own browser, and nothing you type is stored. Only the place name goes to a public map service, to find its position.')])
