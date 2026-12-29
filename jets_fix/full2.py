"""Style-2 full video: Eight Jets cold open + XF-108 chapter (0–51 s)."""
import sys, subprocess
sys.path.insert(0, '/tmp/claude-0/s/068610786061/scratchpad/jets')
from engine import Cues
from engine2 import *

C = Cues(f'{J}/words.json')
def sp(ph): return C.find(ph)
def peek(ph):
    p = C.p; r = C.find(ph); C.p = p; return r
SC = []
def scene(ph, kind='content', **kw):
    t0 = peek(ph)[0] if isinstance(ph, str) else ph
    s = Scene(t0 - LEAD, kind, **kw); SC.append(s); return s
def img(s, key, cap, span_ph, note=None, circles=()):
    a, b = sp(span_ph)
    if note and note[1] is None: note = (note[0], a)
    s.add(kind='img', key=key, cap=cap, span=(a, b), t=a, note=note, circles=list(circles)); return s
def side(s, cap, span_ph, icon=None, point=False):
    a, b = sp(span_ph); s.add(kind='side', cap=cap, span=(a, b), t=a, icon=icon, point=point); return s
def text(s, cap, span_ph):
    a, b = sp(span_ph); s.add(kind='text', cap=cap, span=(a, b), t=a); return s

CROP.update({'f20_flight': (.05, .08, .95, .92), 'yf12_side': (.03, .03, .97, .97), 'yf12_front': (.03, .03, .97, .97), 'tu95_side': (.04, .05, .96, .95), 'atlas_launch': (.03, .02, .97, .98)})

CROP['f20_flight'] = (.05, .08, .95, .92)
CROP['yf22_missile'] = (.02, .35, .98, .65)
CROP['yf22_sdasm'] = (.10, .20, .92, .79)
ILL = ('Illustration', None)
HUB = hub_canvas([('xf108_bw', 'XF-108'), ('mig_ill_side', 'MiG 1.44'), ('f20c_museum', 'F-20'), ('x32_side', 'X-32'),
                  ('lavi_museum', 'Lavi'), ('tsr2c_lynes', 'TSR-2'), ('yf23_museum', 'YF-23'), ('arrowc_out', 'Arrow')])
def prev_end(t):
    e = 0
    for (_, a, b, _) in C.w:
        if b <= t - 0.05: e = b
    return e
def chapter(ph, idx, **kw):
    s0, e0 = peek(ph)
    h = Scene(max(prev_end(s0) + 0.15, s0 - 1.4), 'hub', idx=None); SC.append(h)
    z = Scene(s0 - 0.1, 'hub', idx=idx); SC.append(z)
    SC.append(Scene(s0 + 0.55, 'intro', **kw))
# ---------------- cold open ----------------
L0 = 'Eight Brilliant Jets'
s = scene('One was killed', label=L0); img(s, 'lavi_museum', 'Killed by a *single vote*', 'One was killed by a single vote')
img(s, 'tsr2c_lynes', '*Shot to pieces* by its own country', 'One was shot to pieces by its own country')
s = scene('And one was cut', label=L0); img(s, 'arrowc_out', 'Cut apart on *government orders*', 'And one was cut apart on government orders')
SC.append(Scene(peek('Eight brilliant jets')[0] - LEAD, 'hub', idx=None)); sp('Eight brilliant jets')
s = scene('none went to war', label=L0); text(s, '*None* went to war', 'none went to war')
s = scene('and the last one', label=L0); img(s, 'arrowc_side', "Still breaks a *nation's heart*", "the last one still breaks a nation's heart")

# ---------------- XF-108 ----------------
LX = 'XF-108 Rapier'; ICON = cutout('xf108_bw', (250, 125))
chapter('The XF-108 Rapier', 0, label=LX, cut='xf108_bw', tag='Mach 3 Interceptor')
sp('The Mach 3 Interceptor')
s = scene('that never left', label=LX, icon=ICON); img(s, 'xf108_bw', '*Never* left the ground', 'that never left the ground')
s = scene('In the 1950s', label=LX, icon=ICON); img(s, 'tu95_kemp', 'America feared *Soviet bombers*', 'America feared Soviet bombers', note=('1950s', 20.7))
side(s, 'Coming over the *Arctic*', 'coming over the Arctic', icon='2744')
s = scene('The Rapier was designed', label=LX, icon=ICON); img(s, 'xf108_bw', '*3×* the speed of sound', 'three times the speed of sound')
side(s, 'Stop them *far from home*', 'and stop them far from home', point=True)
s = scene('But it was extremely', label=LX, icon=ICON); text(s, 'Extremely *expensive*', 'But it was extremely expensive')
s = scene('and the threat', label=LX, icon=ICON); img(s, 'tu95_side', 'From *bombers*', 'and the threat was shifting from bombers')
img(s, 'atlas_launch', 'To *ballistic missiles*', 'to ballistic missiles')
s = scene('In September 1959', label=LX, icon=ICON); text(s, '*Cancelled* in September 1959', 'In September 1959, it was cancelled')
s = scene('All it left', label=LX, icon=ICON); text(s, 'All it left behind: a *full-size mockup*', 'All it left behind was a full-size mockup')
s = scene('But its radar', label=LX, icon=ICON); img(s, 'yf12c_museum', 'Radar and missile *survived*', 'But its radar and missile survived', note=('YF-12', 43.0))
img(s, 'sr71_flight', 'Cousin of the *SR-71*', 'the interceptor cousin of the SR-71')
s = scene('The Rapier never flew', label=LX, icon=ICON); img(s, 'xf108_bw', 'The Rapier *never flew*', 'The Rapier never flew')
img(s, 'yf12c_flight', 'Its weapons *did*', 'its weapons did')
def ic(k): return cutout(k, (250, 125))
def flagicon(k):
    im = Image.open(f'{J}/img/{k}.png').convert('RGBA'); im.thumbnail((170, 110)); return im

# ---------------- MiG 1.44 ----------------
LM = 'MiG 1.44'; I = flagicon('flag_ru')
chapter('The MiG', 1, label=LM, key='mig_ill_side', tag="Moscow's Answer"); sp('The MiG')
s = scene('The Rapier ran out', label=LM, icon=I); img(s, 'xf108_bw', 'Out of *purpose*', 'The Rapier ran out of purpose')
img(s, 'mig_ill_side', 'Out of *country*', 'the next jet ran out of country', note=ILL)
s = scene('The MiG', label=LM, icon=I); img(s, 'mig_ill_plan', "Moscow's *answer*", 'was Moscow\'s planned answer', note=ILL)
img(s, 'f22_usaf', "To America's *next fighter*", "to America's next-generation fighter")
s = scene('It was designed to cruise', label=LM, icon=I); img(s, 'mig_ill_side', '*Supersonic* without afterburners', 'It was designed to cruise faster than sound without afterburners', note=ILL)
s = scene('Then the Soviet Union', label=LM, icon=I); img(s, 'mig_ill_plan', 'Soviet Union *collapsed*', 'Then the Soviet Union collapsed', note=('Illustration (1991)', None))
side(s, 'Money *dried up*', 'the money dried up', icon='1f4b8')
s = scene('and the prototype sat', label=LM, icon=I); text(s, 'Prototype *waited for years*', 'and the prototype sat waiting for years')
s = scene('It finally flew', label=LM, icon=I); img(s, 'mig_ill_side', 'Finally flew: *February 2000*', 'It finally flew in February 2000', note=ILL)
side(s, 'Once more in *April*', 'and once more that April', icon='2708')
s = scene('It is not known', label=LM, icon=I); text(s, '*Not known* to fly again', 'It is not known to have flown again')
s = scene('Russia eventually', label=LM, icon=I); img(s, 'mig_ill_plan', 'A *different* program', 'Russia eventually pursued a different fighter program', note=ILL)
img(s, 't50_belenko', 'Led to the *Su-57*', 'which led to the Su-57', note=('T-50 prototype', None))
s = scene('The MiG', label=LM, icon=I); img(s, 'mig_ill_side', 'For a superpower that *no longer existed*', 'was designed for a superpower that no longer existed', note=ILL)

# ---------------- F-20 ----------------
LF = 'F-20 Tigershark'; I = ic('f20_flight')
chapter('The F-20', 2, label=LF, cut='f20_flight', tag='No Customers'); sp('The F-20')
s = scene('What if you have', label=LF, icon=I); text(s, 'Money, a jet... and *no customers*', 'What if you have the money, the jet, and still no customers')
s = scene('America had restricted', label=LF, icon=I); img(s, 'f16_usaf', 'Best fighters: *export restricted*', 'America had restricted exports of its best fighters')
s = scene('So Northrop created', label=LF, icon=I); img(s, 'f20_flight', 'Northrop *F-20*', 'So Northrop created the F-20')
side(s, 'Fast, *affordable*, simple', 'fast, affordable, and simple to maintain', icon='1f6e0')
s = scene('Even Chuck Yeager', label=LF, icon=I); img(s, 'yeager', 'Promoted by *Chuck Yeager*', 'Even Chuck Yeager promoted it')
s = scene('Northrop and its partners', label=LF, icon=I); side(s, 'Over *$1 billion* spent', 'spent more than a billion dollars on it', icon='1f4b0')
s = scene('Then Washington relaxed', label=LF, icon=I); img(s, 'f16_usaf2', 'Buyers could get the *F-16*', 'Then Washington relaxed the rules and foreign buyers could get the F-16')
s = scene('Why choose a jet', label=LF, icon=I); img(s, 'f20c_museum', "USAF *didn't* fly it", "Why choose a jet the US Air Force didn't fly")
img(s, 'f16_usaf', 'USAF *did*', 'when you could have won it did')
s = scene('Three prototypes', label=LF, icon=I); text(s, '*3* prototypes built', 'Three prototypes were built')
s = scene('Two crashed', label=LF, icon=I); text(s, '*Two crashed*, killing their pilots', 'Two crashed, killing their pilots')
s = scene('Investigators concluded', label=LF, icon=I); img(s, 'f20c_museum2', 'Investigators *concluded*', 'Investigators concluded that both pilots')
side(s, 'Pilots *blacked out* (G-forces)', 'had blacked out under extreme G-forces', icon='1f635')
s = scene("The jet wasn't", label=LF, icon=I); img(s, 'f20_flight', 'Jet *not to blame*', "The jet wasn't to blame")
side(s, 'Market *moved on*', 'but the market had already moved on', icon='1f4c9')
s = scene('In December 1986', label=LF, icon=I); text(s, 'Program *ended* in 1986', 'In December 1986, Northrop ended the program')
s = scene('Total sales', label=LF, icon=I); text(s, 'Total sales: *zero*', 'Total sales zero')

# ---------------- X-32 ----------------
L3 = 'Boeing X-32'; I = flagicon('flag_us')
chapter('The Boeing X-32', 3, label=L3, key='x32_side', tag='The Grinning Jet'); sp('The Boeing X-32')
s = scene('The Tiger Shark lost', label=L3, icon=I); img(s, 'f20c_museum', 'Lost its *customers*', 'The Tiger Shark lost its customers')
img(s, 'x32_grin', 'Lost the *biggest contest*', 'The next jet lost the biggest fighter contest in history')
s = scene('Meet the Boeing', label=L3, icon=I); img(s, 'x32_front2', 'The *strangest-looking* finalist', 'Meet the Boeing X-32, perhaps the strangest-looking finalist ever')
s = scene('Boeing and Lockheed Martin', label=L3, icon=I); img(s, 'x32_side', 'Boeing *X-32*', 'Boeing and Lockheed Martin were competing')
img(s, 'x35a_flight', 'Lockheed *X-35*', 'to build one stealth fighter family')
s = scene('for the Air Force', label=L3, icon=I); text(s, 'One jet for *Air Force, Navy & Marines*', 'for the Air Force, Navy, and Marines')
s = scene('Behind the', label=L3, icon=I); img(s, 'x32_grin', 'Giant *grin*', "Behind the X-32's giant grin")
side(s, '*Delta wing* for a huge fuel load', 'was a one-piece delta wing built to hold a huge fuel load', icon='26fd')
s = scene('The Marines needed', label=L3, icon=I); img(s, 'x35b_hover', 'Marines: *land vertically*', 'The Marines needed a version that could land vertically')
s = scene('Boeing pointed', label=L3, icon=I); img(s, 'x32_tail', 'Thrust pointed *down*', "Boeing pointed the engine's thrust downward")
side(s, '*Hot exhaust* & weight', 'It worked, but hot exhaust and weight were serious challenges', icon='1f525')
s = scene('Lockheed used', label=L3, icon=I); img(s, 'x35b_hover2', 'Separate *lift fan*', 'Lockheed used the engine to drive a separate fan behind the cockpit')
side(s, '*Cooler* air down', 'pushing cooler air down', icon='1f4a8')
s = scene('It was complex', label=L3, icon=I); text(s, 'Complex, but *more convincing*', 'It was complex, but ultimately more convincing')
s = scene('In October 2001', label=L3, icon=I); img(s, 'x35a_flight2', '*Lockheed won*', 'In October 2001, Lockheed won', note=('October 2001', None))
img(s, 'f35_usaf', 'X-35 led to the *F-35*', 'and its X-35 led to the F-35')
s = scene("Boeing's jet became", label=L3, icon=I); img(s, 'x32_tail', 'Now a *museum piece*', "Boeing's jet became a museum piece")
s = scene("The smile didn't", label=L3, icon=I); text(s, "The smile *didn't make the cut*", "The smile didn't make the cut")

# ---------------- Lavi ----------------
L4 = 'IAI Lavi'; I = flagicon('flag_il')
chapter('The IAI Lavi', 4, label=L4, key='lavi_museum2', tag='Killed by One Vote'); sp('The IAI Lavi')
s = scene('Twelve votes', label=L4, icon=I); text(s, '*12* votes to *11*', "Twelve votes to eleven, that's all it took to kill this jet")
s = scene('The IAI Lavi was', label=L4, icon=I); img(s, 'lavi_museum', "Israel's *own fighter*", "The IAI Lavi was Israel's attempt")
side(s, 'A *frontline* fighter', 'to build its own frontline fighter', icon='img/flag_il.png')
s = scene('It was agile', label=L4, icon=I); img(s, 'lavi_museum2', 'Agile, shaped by *real combat*', 'It was agile, sophisticated, and shaped by real combat experience')
s = scene('It first flew on', label=L4, icon=I); text(s, 'First flight: *31 Dec 1986*', 'It first flew on the last day of 1986')
s = scene('But costs kept', label=L4, icon=I); img(s, 'lavi_museum', 'Costs kept *growing*', 'But costs kept growing')
side(s, 'Relied on *US funding*', 'and the project relied heavily on American funding', icon='1f4b5')
s = scene('Critics in Washington', label=L4, icon=I); img(s, 'lavi_museum2', 'US paying for a *rival*?', 'Critics in Washington asked why the U.S. was paying for a possible rival')
img(s, 'f16_usaf2', 'To its own *F-16*', 'to its own F-16')
s = scene('In August 1987', label=L4, icon=I); side(s, 'August 1987: the cabinet *votes*', "In August 1987, Israel's cabinet voted", icon='1f5f3')
s = scene('With one abstention', label=L4, icon=I); img(s, 'lavi_museum', 'The Lavi is *cancelled*', 'With one abstention, the Lavi was canceled')
s = scene('If just one vote', label=L4, icon=I); text(s, 'One vote could have *changed history*', 'If just one vote had switched sides, history might have been different')
s = scene('If you like the machines', label=L0); side(s, '*Subscribe*', 'If you like the machines that history nearly gave us, subscribe', icon='1f514')
side(s, 'The last one is the *most painful*', 'because the last one is the most painful', icon='1f494')

# ---------------- TSR-2 ----------------
L5 = 'BAC TSR-2'; I = ic('tsr2c_lynes')
chapter('The BACTSR-2', 5, label=L5, cut='tsr2c_lynes', tag='Shot by Its Own Country'); sp('The BACTSR-2')
s = scene("Israel's jet died", label=L5, icon=I); img(s, 'lavi_museum', 'Died in a *meeting*', "Israel's jet died in a meeting")
img(s, 'tsr2c_night', 'Taken out and *shot*', "Britain's was taken out and shot")
s = scene('The BACTSR-2 was', label=L5, icon=I); img(s, 'tsr2c_cosford', 'A *strike aircraft*', 'The BACTSR-2 was a strike aircraft, not a fighter')
side(s, 'Here for its *brutal ending*', 'But its story belongs here because of its brutal ending', icon='1f4a5')
s = scene('It was built to slip', label=L5, icon=I); img(s, 'tsr2c_lynes', 'Beneath *enemy radar*', 'It was built to slip beneath enemy radar at extraordinary speed')
s = scene('It first flew in September', label=L5, icon=I); img(s, 'tsr2_duxford', 'First flight: *Sept 1964*', 'It first flew in September 1964')
side(s, 'Impressed its *test pilots*', 'and impressed its test pilots', icon='1f44d')
s = scene('But costs had soared', label=L5, icon=I); img(s, 'tsr2c_night', 'Costs *soared*', 'But costs had soared')
side(s, 'New government wanted *savings*', 'and a new government wanted savings', icon='1f3db')
s = scene('In April 1965', label=L5, icon=I); text(s, '*Cancelled*: April 1965', 'In April 1965, it was canceled')
s = scene('Only one had', label=L5, icon=I); text(s, 'Only *one* ever flew', 'Only one had ever flown')
s = scene('That aircraft was taken', label=L5, icon=I); img(s, 'tsr2_nose', 'Used as a *target*', 'That aircraft was taken to a weapons range and shot at')
side(s, 'To study *battle damage*', 'to study how much damage a modern jet could take', icon='1f3af')
s = scene('Years later', label=L5, icon=I); text(s, 'What remained was *scrapped*', 'Years later, what remained was scrapped')
s = scene('Britain planned', label=L5, icon=I); img(s, 'f111_sdasm', 'Plan B: the *F-111*', 'Britain planned to buy the American F-111 instead')
side(s, 'Then cancelled *that too*', 'Then it canceled that too', icon='1f6ab')

# ---------------- YF-23 ----------------
L6 = 'Northrop YF-23'; I = ic('yf23_flight')
chapter('The Northrop YF-23', 6, label=L6, cut='yf23_flight', tag='Almost the F-22'); sp('The Northrop YF-23')
s = scene('This next jet looked', label=L6, icon=I); img(s, 'yf23_flight', 'Recovered from *the future*', 'This next jet looked less like an aircraft than something recovered from the future')
s = scene('The Northrop YF-23 was', label=L6, icon=I); img(s, 'yf23_museum', '*Almost* became the F-22', 'The Northrop YF-23 was the fighter that almost became the F-22')
s = scene('Its V-shaped', label=L6, icon=I); img(s, 'yf23_exhaust', '*V-tail* & shielded exhausts', 'Its V-shaped tail and shielded exhausts')
side(s, 'Harder to *detect*', 'helped make it harder to detect', icon='1f440')
s = scene('In 1990', label=L6, icon=I); img(s, 'yf23_museum', 'Northrop *YF-23*', 'In 1990, it went up against', note=('1990', None))
img(s, 'yf22_sdasm', 'vs Lockheed *YF-22*', "Lockheed's YF-22")
s = scene('The YF-23 is widely', label=L6, icon=I); img(s, 'yf23_flight', 'Faster & *stealthier*?', 'The YF-23 is widely thought to have been faster and stealthier')
side(s, 'Still *debated*', "though that's still debated", icon='1f914')
s = scene('But Lockheed put on', label=L6, icon=I); img(s, 'yf22_missile', 'Lockheed: the *better show*', 'But Lockheed put on the better show, firing missiles and pulling dramatic maneuvers')
side(s, 'More *confidence* in its team', 'The Air Force also had more confidence in its team', icon='1f91d')
s = scene('In April 1991', label=L6, icon=I); img(s, 'f22_usaf', 'The *YF-22 won*', 'In April 1991, the YF-22 won', note=('April 1991', None))
s = scene('Both YF-23s', label=L6, icon=I); img(s, 'yf23_museum', 'Both *survive* today', 'Both YF-23s survive today')
s = scene("It's arguably", label=L6, icon=I); text(s, "The best fighter America *never bought*?", "It's arguably the best fighter America never bought, and people are still arguing")

# ---------------- Avro Arrow ----------------
L7 = 'Avro Arrow'; I = ic('arrowc_side')
chapter('The Avro Arrow', 7, label=L7, cut='arrowc_side', tag='A National Wound'); sp('The Avro Arrow')
s = scene('You can still visit', label=L7, icon=I); img(s, 'yf23_museum', 'YF-23s: *both survive*', 'You can still visit both YF-23s')
img(s, 'arrowc_rear', 'Arrow: *no complete original*', 'but no complete original of our last jet survives')
s = scene('The Avro Arrow, not', label=L7, icon=I); img(s, 'arrowc_out', 'Not just a *cancelled* aircraft', 'The Avro Arrow, not just a cancelled aircraft')
side(s, 'A *national wound*', 'but a national wound that never quite healed', icon='1f494')
s = scene('On October 4', label=L7, icon=I); img(s, 'arrowc_side', 'Canada reveals the *Arrow*', 'On October 4, 1957, Canada revealed one of the most advanced interceptors of its era', note=('4 October 1957', None))
img(s, 'sputnik', '*Sputnik*, the same day', 'By brutal coincidence, the Soviet Union launched Sputnik that same day')
s = scene("Sputnik didn't", label=L7, icon=I); img(s, 'tu95c_sdasm', 'From *bombers*', "Sputnik didn't kill the Arrow, but it symbolized the threat already closing in")
img(s, 'atlas_launch2', 'To *missiles*', 'bombers were giving way to missiles')
s = scene('The Arrow first flew', label=L7, icon=I); img(s, 'arrowc_nose', 'First flight: *March 1958*', 'The Arrow first flew in March 1958')
side(s, 'Nearly *Mach 2*', 'and approached twice the speed of sound', icon='1f680')
s = scene('But costs were rising', label=L7, icon=I); img(s, 'arrowc_hangar', 'Costs *rising*', 'But costs were rising')
side(s, '*No* foreign buyers', 'and foreign buyers never came', icon='1f6ab')
s = scene('Then came February', label=L7, icon=I); text(s, '*20 February 1959*', 'Then came February 20, 1959')
s = scene('Black Friday', label=L7, icon=I); text(s, '*Black Friday*', 'Black Friday')
s = scene('The program was cancelled', label=L7, icon=I); img(s, 'arrowc_out', 'Program *cancelled*', 'The program was cancelled')
side(s, '~*14,000* jobs lost', 'and around 14,000 Avro and Orinda workers lost their jobs', icon='1f477')
s = scene('Next came the order', label=L7, icon=I); text(s, 'Then: the order to *destroy it*', 'Next came the order to destroy it')
s = scene('The aircraft were cut', label=L7, icon=I); img(s, 'arrowc_rear', 'Aircraft *cut apart*', 'The aircraft were cut apart')
side(s, 'Drawings & tooling *destroyed*', 'drawings and tooling were destroyed too', icon='2702')
s = scene("But they couldn't", label=L7, icon=I); text(s, "Couldn't destroy the *talent*", "But they couldn't destroy the talent")
s = scene('Many former Avro', label=L7, icon=I); img(s, 'apollo_launch', 'Avro engineers joined *NASA*', "Many former Avro engineers joined NASA and contributed to America's space program")
img(s, 'apollo11', 'Including *Apollo*', 'including Apollo')
s = scene('Canada lost', label=L7, icon=I); img(s, 'arrowc_side', 'Canada lost its *greatest jet*', 'Canada lost arguably its greatest jet')
side(s, 'America gained its *people*', 'America gained many of the people who built it', icon='img/flag_us.png')

# ---------------- outro ----------------
SC.append(Scene(peek('Eight jets, seven')[0] - LEAD, 'hub', idx=None)); sp('Eight jets, seven of them flew')
s = scene('some were brilliant', label=L0); text(s, "Brilliance *couldn't save them*", "some were brilliant, but brilliance couldn't save them")
s = scene('A fighter must', label=L0); text(s, 'Budgets, elections, politics... *before any enemy*', 'A fighter must survive budgets, elections, and politics before it ever meets an enemy')
s = scene('So which one', label=L0); side(s, 'Which would you *bring back*?', 'So which one would you bring back, tell me in the comments', icon='1f4ac')
s = scene('And to meet a jet', label=L0); img(s, 'sr71_flight', 'A jet that *made it*', 'And to meet a jet that did make it')
img(s, 'sr71_museum', 'Why it *leaked fuel*', 'find out why the SR-71 Blackbird leaked fuel on the ground')
s = scene("It's on your screen", label=None); text(s, '*Watch next*', "It's on your screen now")
END = 418.0
def frame(t):
    i = max(k for k in range(len(SC)) if SC[k].t0 <= t) if t >= SC[0].t0 else 0
    sc = SC[i]
    if sc.kind == 'intro': return render_intro(sc, t)
    if sc.kind == 'hub': return render_hub(HUB, sc.kw['idx'], sc.t0, t)
    return render_content(sc, t, sc.kw.get('label'), sc.kw.get('icon'))

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2:  # stills
        for tt in sys.argv[2:]: frame(float(tt)).save(f'{J}/qa/s2_{tt}.png')
        sys.exit()
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-nostdin', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', f'{J}/audio/vo.mp3', '-filter_complex', '[1:a]atrim=0:%f,loudnorm=I=-14:TP=-1.5:LRA=11,apad[a]' % END,
                           '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '192k', '-t', str(END), '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for f in range(int(END * FPS)): ff.stdin.write(frame(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print('done')
