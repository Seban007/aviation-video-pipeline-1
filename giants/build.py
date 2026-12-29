"""Eight Giants: Style Pattern 2 + zoom holds + mixed captions + motion graphics."""
import sys, os, subprocess
sys.path.insert(0, '/tmp/claude-0/s/068610786061/scratchpad/giants')
from engine import Cues
from engine3 import *
import engine3, mg, mgn, mgg
CROP.update({'hind_ny': (0, 0, 1, 0.86), 'hind_side': (0.2, 0, 1, 0.8), 'goose_log': (0.05, 0.1, 0.95, 0.9)})
C = Cues(f'{J}/words.json'); engine3.SPOKEN[:] = [(w[0], w[1]) for w in C.w]
def sp(ph): return C.find(ph)
def peek(ph):
    p = C.p; r = C.find(ph); C.p = p; return r
SC = []; HOLD = [0.0]
def scene(ph, kind='content', **kw):
    t0 = peek(ph)[0] if isinstance(ph, str) else ph
    s = Scene(max(t0 - LEAD, HOLD[0]), kind, **kw); SC.append(s); return s
def _note(note, a): return (note[0], a) if note and note[1] is None else note
def img(s, key, cap, span_ph, note=None):
    a, b = sp(span_ph); s.add(kind='img', key=key, cap=cap, span=(a, b), t=a, note=_note(note, a), circles=[]); return s
def mgi(s, fn, cap, span_ph, note=None):
    a, b = sp(span_ph); s.add(kind='mg', fn=fn, cap=cap, span=(a, b), t=a, note=_note(note, a), circles=[]); return s
def side(s, cap, span_ph, icon=None, point=False):
    if icon and not os.path.exists(f'{J}/emo_user/{icon}.png'): icon = None
    a, b = sp(span_ph); s.add(kind='side', cap=cap, span=(a, b), t=a, icon=icon, point=point); return s
def text(s, cap, span_ph):
    a, b = sp(span_ph); s.add(kind='text', cap=cap, span=(a, b), t=a); return s
def prev_end(t):
    e = 0
    for (_, a, b, _) in C.w:
        if b <= t - 0.05: e = b
    return e
HUB = hub_canvas([('goose_water', 'Spruce Goose'), ('ant20_escort', 'ANT-20'), ('km', 'Sea Monster'), ('sg_fly', 'Super Guppy'),
                  ('a380_fly', 'A380'), ('strato', 'Stratolaunch'), ('hind_ny', 'Hindenburg'), ('an225_fly', 'An-225')], cols=4)
def chapter(ph, idx, tag, first=False, sub=False):
    s0, e0 = peek(ph)
    if sub:
        ts = prev_end(s0) + 0.1; sc = Scene(ts, 'content', label=None); SC.append(sc)
        sc.add(kind='side', cap='*Subscribe* for more giants', span=(ts + 0.05, ts + 0.5), t=ts + 0.05, icon='1f514', style='fixed')
        SC.append(Scene(s0 - 0.5, 'hub', idx=None))
    else: SC.append(Scene(0.0 if first else max(prev_end(s0) + 0.15, s0 - 1.4), 'hub', idx=None))
    z = max(0.3, s0 - 0.35); SC.append(Scene(z, 'hub', idx=idx, tag=tag)); HOLD[0] = z + ZOOM_T + 3.0
    sp(ph)
def ic(k): return cutout(k, ICON_BOX)
ILL = ('Illustration', None)

# 1 ---------------- Spruce Goose
L = 'Spruce Goose'; I = ic('goose_model')
chapter('Spruce Goose', 0, 'The Wooden Giant', first=True)
sp('The biggest wooden plane ever built')
s = scene('It flew once', label=L, icon=I); img(s, 'goose_water', 'It flew *once*', 'It flew once for about a mile')
side(s, 'And *never again*', 'and never again', icon='1f6ab')
s = scene('It began with a crisis', label=L, icon=I); text(s, 'It began with a *crisis*', 'It began with a crisis')
s = scene('In 1942', label=L, icon=I); mgi(s, mgg.atlantic(t0=0.2, dur=2.6), '1942: U-boats *sinking ships*', 'In 1942, German submarines were sinking Allied ships across the Atlantic')
s = scene('America needed', label=L, icon=I); mgi(s, mgg.atlantic(t0=-9, dur=2.6), 'Move troops *without touching water*', 'America needed to move soldiers and equipment without touching the water, so why not fly over it in something enormous')
s = scene('The job went', label=L, icon=I); img(s, 'hughes', '*Howard Hughes*', 'The job went to Howard Hughes')
img(s, 'hughes_cockpit', 'Billionaire, filmmaker, *pilot*', 'billionaire, filmmaker, and record-breaking pilot')
s = scene('but metal was needed', label=L, icon=I); side(s, 'Metal needed *for the war*', 'but metal was needed for the war', icon='1f6e0')
img(s, 'goose_wood', 'Built mostly from *wood*', 'so his giant would be built mostly from wood')
s = scene('Its wings stretched', label=L, icon=I); mgi(s, mgg.bars3([('Spruce Goose wingspan', 1.0, '320 ft', True), ('Football field', 0.94, '300 ft', False)]), '*Longer* than a football field', 'Its wings stretched 320 feet longer than a football field')
s = scene('It had eight engines', label=L, icon=I); img(s, 'goose_engines', '*Eight* engines', 'It had eight engines')
img(s, 'goose_hold', 'Room for *hundreds* of soldiers', 'and room for hundreds of soldiers')
s = scene('And then the war ended', label=L, icon=I); text(s, 'The war ended *before it was finished*', 'And then the war ended before the plane was finished')
s = scene('Critics mocked it', label=L, icon=I); img(s, 'goose_dock', 'Critics *mocked* it', 'Critics mocked it')
side(s, '"The *Spruce Goose*"', 'They called it the Spruce Goose, which Hughes hated', icon='1f635')
s = scene('It was made almost', label=L, icon=I); img(s, 'goose_wood', 'Actually made from *birch*', 'It was made almost entirely from birch')
s = scene('And in 1947', label=L, icon=I); img(s, 'hughes', '1947: called before *the Senate*', 'And in 1947, he was called before the Senate')
side(s, 'Where did *the money* go?', 'to explain where the money had gone', icon='1f4b8')
s = scene('Hughes answered', label=L, icon=I); text(s, 'Hughes answered *his own way*', 'Hughes answered in his own way')
s = scene('On November 2nd', label=L, icon=I); img(s, 'goose_water', 'November 2: a *"simple" test*', 'On November 2nd, he took the aircraft out for what was supposed to be a simple test on the water', note=('1947', None))
s = scene('Then, without warning', label=L, icon=I); mgi(s, mgg.hop(t0=0.3, dur=4.0), 'And the giant *lifted off*', 'Then, without warning, he pushed it faster, and the giant lifted off')
s = scene('It stayed just above', label=L, icon=I); mgi(s, mgg.hop(t0=-9), 'Less than *a minute*', 'It stayed just above the waves for less than a minute')
s = scene('Then he set it down', label=L, icon=I); img(s, 'goose_log', 'The flight log: *one flight*', 'Then he set it down, and it never flew again')
s = scene('But Hughes kept it', label=L, icon=I); img(s, 'goose_museum', 'Kept *ready to fly*', 'But Hughes kept it in a climate-controlled hangar, ready to fly')
mgi(s, mg.timeline([('1947', 'flew'), ('1976', 'died')]), 'Almost *30 years*', 'until he died in 1976, almost 30 years')
s = scene("He'd made his point", label=L, icon=I); img(s, 'goose_cockpit', 'He just never stopped *guarding it*', "He'd made his point, he just never stopped guarding it")

# 2 ---------------- ANT-20
L = 'Tupolev ANT-20'; I = ic('ant20_escort')
chapter('Tupolev ANT-20', 1, 'The Flying Propaganda Machine')
s = scene('Hughes built a giant', label=L, icon=I); img(s, 'goose_water', 'One giant to *win a war*', 'Hughes built a giant to win a war')
img(s, 'ant20_air', 'One to *win minds*', 'The Soviet Union built one to win mines')
s = scene('In 1934', label=L, icon=I); img(s, 'ant20_ground', '1934: one of the *largest* in the world', 'In 1934, it was one of the largest aircraft in the world')
s = scene('Eight engines', label=L, icon=I); img(s, 'ant20_escort', 'Eight engines: *"Maxim Gorky"*', 'Eight engines and a name taken from a famous writer, Maxim Gorky')
s = scene("This wasn't a bomber", label=L, icon=I); text(s, 'Not a bomber. Not an airliner.', "This wasn't a bomber or an airliner")
s = scene('It was a flying propaganda', label=L, icon=I); img(s, 'ant20_bis', 'A flying *propaganda machine*', 'It was a flying propaganda machine')
s = scene('On board were', label=L, icon=I); side(s, 'Printing press, photo lab, *library*', 'On board were a printing press, a photo lab, a library', icon='1f4ac')
side(s, 'And a *film projector*', 'and a film projector', icon='1f440')
s = scene('It even had', label=L, icon=I); img(s, 'ant20_air', '"The *Voice from the Sky*"', 'It even had a powerful radio system called the Voice from the Sky')
s = scene('Imagine living', label=L, icon=I); text(s, 'A small town, *the 1930s*', 'Imagine living in a small town in the 1930s')
s = scene('You may never', label=L, icon=I); side(s, 'Never seen *an aeroplane*', 'You may never have seen an aeroplane', icon='1f914')
s = scene('Then this appears', label=L, icon=I); img(s, 'ant20_escort', 'Then it *starts talking*', 'Then this appears above your house, and it starts talking')
s = scene('On May 18', label=L, icon=I); img(s, 'ant20_ground', 'May 18, 1935: *over Moscow*', 'On May 18, 1935, it flew over Moscow with workers and their families on board', note=('1935', None))
s = scene('Small aircraft flew', label=L, icon=I); img(s, 'ant20_escort', 'Escorts made it look *bigger*', 'Small aircraft flew beside it, which made it look even bigger')
s = scene('In one of them', label=L, icon=I); side(s, 'Pilot *Nikolai Blagin*', 'In one of them was a pilot named Nikolai Blogen', icon='2708')
s = scene('He began looping', label=L, icon=I); mgi(s, mgg.loops(cutout('ant20_escort', (1400, 800)), t0=0.4, per=1.15), 'Looping around *the wing*', "He began looping around the giant's wings. Once twice on the third loop he hit it")
s = scene('The aircraft broke apart', label=L, icon=I); text(s, 'It broke apart *over the city*', 'The aircraft broke apart and fell onto the neighborhood below')
s = scene('Around 45 people', label=L, icon=I); mgi(s, mg.counter(45, 'people killed', fmt='~{:.0f}'), '', 'Around 45 people were killed, including Blogen')
s = scene('A plane built to show', label=L, icon=I); img(s, 'ant20_air', 'Destroyed by something *a fraction of its size*', 'A plane built to show the power of a nation was destroyed in seconds by something a fraction of its size')

# 3 ---------------- Caspian Sea Monster
L = 'Caspian Sea Monster'; I = ic('km')
chapter('Caspian Sea Monster', 2, 'The KM Ekranoplan')
s = scene('The Soviet machine', label=L, icon=I); img(s, 'km', 'What American spies *couldn\'t explain*', "The Soviet machine that American spies couldn't explain", note=ILL)
s = scene('In the 1960s', label=L, icon=I); side(s, '1960s: a US *spy satellite*', 'In the 1960s, a U.S. spy satellite photographed something strange by the Caspian Sea', icon='1f440')
s = scene('It was about 92', label=L, icon=I); mgi(s, mg.counter(92, 'metres long', suffix=' m'), '', 'It was about 92 meters long')
s = scene('It had wings', label=L, icon=I); img(s, 'km', 'Wings *far too short*', 'It had wings, but they were far too short for something that size', note=ILL)
s = scene('It looked like a plane', label=L, icon=I); text(s, "It *shouldn't* have been able to fly", "It looked like a plane, but by every normal rule, it shouldn't have been able to fly properly")
s = scene('And in a way', label=L, icon=I); text(s, "And in a way, *it couldn't*", "And in a way, it couldn't")
s = scene('Its real name', label=L, icon=I); img(s, 'km_model', 'The *KM*: an ekranoplan', 'Its real name was the KM, and it was an equino plan', note=('Model', None))
s = scene('When a wing moves', label=L, icon=I); mgi(s, mgg.ground_effect(t0=0.4), 'Close to the surface: *a cushion*', 'When a wing moves very close to the surface, the air beneath it acts almost like a cushion. That gives extra lift with less drag')
s = scene("So the KM didn't", label=L, icon=I); side(s, 'Not *30,000 feet*', "So the KM didn't cruise at 30,000 feet", icon='1f6ab')
img(s, 'km', 'A few metres up, *10 jet engines*', 'It raced just a few meters above the water, powered by 10 jet engines', note=ILL)
s = scene('Think about what', label=L, icon=I); text(s, 'Think about it *in a war*', 'Think about what that could mean in a war')
s = scene('Something faster', label=L, icon=I); img(s, 'km_museum', 'Fast, heavy, *under the radar*', 'Something faster than any warship, carrying a huge load and low enough to hide from many radars', note=('Model', None))
s = scene('But flying that low', label=L, icon=I); text(s, 'No room for *mistakes*', 'But flying that low leaves no room for mistakes')
s = scene('In 1980', label=L, icon=I); side(s, '1980: it *crashed*', 'In 1980, after years of testing, it crashed', icon='1f4a5')
side(s, '*Pilot error*', 'Pilot error was blamed', icon='1f914')
s = scene('The wreck was too heavy', label=L, icon=I); img(s, 'km', 'Too heavy to *recover*', 'The wreck was too heavy to recover, so it was left there, floating', note=ILL)
s = scene('For about a week', label=L, icon=I); text(s, 'For a week, it *refused to sink*', 'For about a week, the monster refused to sink')
s = scene('Then it slipped', label=L, icon=I); text(s, "It's *still down there*", "Then it slipped beneath the sea it was named after, and it's still down there")

# 4 ---------------- Super Guppy
L = 'Super Guppy'; I = ic('sg_fly')
chapter('Super Guppy', 3, "NASA's Moon Mover")
s = scene('The plane that looks', label=L, icon=I); img(s, 'sg_fly', 'It *swallowed* another plane', 'The plane that looks like it swallowed another plane')
s = scene('While the Soviets', label=L, icon=I); img(s, 'saturn_roll', 'America was *going to the Moon*', 'While the Soviets were hiding a monster, America was trying to reach the moon')
side(s, 'NASA had a *delivery problem*', 'and NASA had a delivery problem', icon='1f914')
s = scene('Its rocket parts', label=L, icon=I); img(s, 'pg_saturn', 'Too wide for planes, *too big for roads*', 'Its rocket parts were too wide for ordinary aircraft, and too big for many roads')
s = scene('Sending them by ship', label=L, icon=I); side(s, 'By ship: *painfully slow*', 'Sending them by ship was painfully slow', icon='1f4c9')
s = scene('Then a pilot named', label=L, icon=I); text(s, '*Jack Conroy* had an idea', 'Then a pilot named Jack Conroy had an idea that sounded like a joke')
s = scene('Take an old Boeing', label=L, icon=I); img(s, 'pg_print', 'A Stratocruiser + *a giant bubble*', 'Take an old Boeing Stratocruiser and build a gigantic bubble on top')
s = scene('People said', label=L, icon=I); img(s, 'pg_front', '"A *pregnant fish*"', 'People said it looked like a pregnant fish')
s = scene('The name stuck', label=L, icon=I); img(s, 'pg_ground', 'The *Pregnant Guppy*', 'The name stuck. The first one became the Pregnant Guppy')
s = scene('But in 1962', label=L, icon=I); img(s, 'pg_1962', 'But in *1962*, it flew', 'But in 1962, it flew')
s = scene('Then came an even', label=L, icon=I); img(s, 'sg_color', 'Even bigger: *Super Guppy*', 'Then came an even bigger version, the Super Guppy')
img(s, 'sg_open', 'The whole nose *swung open*', 'Its entire nose swung open like a door so rocket sections could slide straight in')
s = scene('It carried a stage', label=L, icon=I); img(s, 'sg_sivb', 'A stage of the *Saturn V*', 'It carried a stage of the Saturn V, the rocket that sent astronauts to the moon')
s = scene('Rocket engineer', label=L, icon=I); img(s, 'vonbraun', '*Wernher von Braun*', 'Rocket engineer Werner von Braun is reported to have called the Guppy')
side(s, '"The single most *important* piece"', 'the single most important piece of equipment in getting them there', icon='1f3af')
s = scene('You might think', label=L, icon=I); img(s, 'sg_nasa', 'NASA *still has one*', 'You might think a plane this strange would be long gone, but NASA still has one')
s = scene('In 2023', label=L, icon=I); img(s, 'sg_heat2019', '2023: the *Artemis I* heat shield', "In 2023, it carried the heat shield from Artemis 1, the first flight of America's new moon program")

# 5 ---------------- A380
L = 'Airbus A380'; I = ic('a380_fly')
chapter('Airbus A380', 4, 'Too Big to Fill')
s = scene('The giant that everybody', label=L, icon=I); img(s, 'a380_emir', 'Everybody loved it...', 'The giant that everybody loved')
side(s, '...*except the airlines*', 'except the airlines', point=True)
s = scene('Every machine so far', label=L, icon=I); text(s, 'This one, *you may have flown on*', 'Every machine so far was rare or secret. This one you may have flown on')
s = scene('In the 1990s', label=L, icon=I); side(s, '1990s: *crowded airports*', 'In the 1990s, Airbus looked at the future and saw crowded airports', icon='1f440')
side(s, 'More passengers, *no more space*', 'More passengers but no more space', icon='1f914')
s = scene('The answer seemed', label=L, icon=I); text(s, 'Build a *bigger plane*', 'The answer seemed obvious. Build a bigger plane')
s = scene('And they did', label=L, icon=I); img(s, 'a380_stairs', '*Two full decks*', 'And they did two full decks from nose to tail')
img(s, 'a380_front', 'Four engines, *500+ seats*', 'Four engines. Room for more than 500 people')
s = scene('Some airlines even', label=L, icon=I); img(s, 'a380_upper', 'Even *showers and a bar*', 'Some airlines even fitted showers and a bar')
s = scene('Passengers adored it', label=L, icon=I); img(s, 'a380_cabin', 'Quiet, smooth, *spacious*', 'Passengers adored it. It was quiet, smooth, and spacious')
s = scene('But airlines had', label=L, icon=I); text(s, 'Airlines asked: *can we fill it?*', 'But airlines had a different question. Can we fill it')
s = scene('A full A380', label=L, icon=I); side(s, 'Full: *makes money*', 'A full A380 can make money', icon='1f4b0')
side(s, 'Half empty: *burns it*', 'A half empty one burns through it', icon='1f525')
s = scene('And while Airbus', label=L, icon=I); img(s, 'a380_trail', 'Smaller jets got *better*', 'And while Airbus was building its giant, smaller jets were getting better')
s = scene('Planes with two engines', label=L, icon=I); side(s, 'Two engines, *straight to your city*', 'Planes with two engines could fly huge distances straight to the city you wanted without stopping at a crowded airport first', icon='2708')
s = scene('Airbus once predicted', label=L, icon=I); mgi(s, mgg.bars3([('Airbus prediction', 1.0, '~1,500', False), ('Actually built', 251 / 1500, '251', True)]), 'Predicted vs *built*', 'Airbus once predicted a market for around 1,500 giant aircraft. In the end, it built 251')
s = scene('The last one', label=L, icon=I); img(s, 'a380_ground', 'Last delivered: *December 2021*', 'The last one was delivered in December 2021')
img(s, 'a380_emir', 'Almost half: *Emirates*', 'and almost half of them went to a single airline, Emirates')

# 6 ---------------- Stratolaunch
L = 'Stratolaunch'; I = ic('strato')
chapter('Stratolaunch', 5, 'The Widest Wings Ever')
s = scene('The plane that looks', label=L, icon=I); img(s, 'strato', 'Two planes *holding hands*', 'The plane that looks like two planes holding hands', note=ILL)
s = scene('It has two separate', label=L, icon=I); side(s, 'Two bodies, *six engines*, one wing', 'It has two separate bodies, six engines, and one enormous wing', icon='2708')
s = scene('From tip to tip', label=L, icon=I); mgi(s, mgg.bars3([('Stratolaunch', 1.0, '385 ft', True), ('Spruce Goose', 320 / 385, '320 ft', False), ('Airbus A380', 262 / 385, '262 ft', False)]), 'The *widest* wings ever flown', 'From tip to tip, that wing is about 385 feet wider than the Spruce Goose. Wider than any other plane that has ever flown')
s = scene('It was the dream', label=L, icon=I); text(s, 'The dream of *Paul Allen*', 'It was the dream of Paul Allen, one of the founders of Microsoft')
s = scene('His idea was', label=L, icon=I); side(s, 'Carry a rocket, *drop it*', 'His idea was to carry a rocket up into thin air, drop it', icon='1f680')
side(s, 'It fires *into space*', 'and let it fire itself into space', icon='1f4a5')
s = scene('But Allen died', label=L, icon=I); text(s, 'Allen died *October 2018*', 'But Allen died in October 2018')
s = scene('He never saw', label=L, icon=I); text(s, 'He never *saw it fly*', 'He never saw it fly')
s = scene('Six months later', label=L, icon=I); img(s, 'strato', 'April 13, 2019: *it flew*', 'Six months later, on April 13, 2019, it finally took off', note=ILL)
s = scene('The flight was a success', label=L, icon=I); side(s, 'A *success*...', 'The flight was a success', icon='1f44d')
side(s, '...but *up for sale*', "but most of the company's workers were already gone and soon the whole thing was up for sale", icon='1f4c9')
s = scene('It looked like the Spruce', label=L, icon=I); img(s, 'goose_water', 'One flight, *then silence*?', 'It looked like the Spruce Goose all over again, one flight and then silence')
s = scene('But a new owner', label=L, icon=I); text(s, 'A new owner, *a new mission*', 'But a new owner gave it a new mission')
s = scene('Today, it carries', label=L, icon=I); mgi(s, mgg.drop(cutout('strato', (900, 500)), t0=0.3), 'Drops *robotic aircraft*', 'Today, it carries small robotic aircraft into the sky and drops them. They fire their engines and fly at more than five times the speed of sound')
s = scene('The Spruce Goose never', label=L, icon=I); img(s, 'goose_dock', 'The Goose: *no second chance*', 'The Spruce Goose never got a second chance')
img(s, 'strato', 'This one *did*', 'This one did', note=ILL)

# 7 ---------------- Hindenburg
L = 'Hindenburg'; I = ic('hind_ill')
chapter('Hindenburg', 6, 'Floating on Hydrogen')
s = scene('One of the largest', label=L, icon=I); img(s, 'hind_ny', 'One of the *largest things* ever flown', 'One of the largest things that has ever flown')
s = scene('It was 245', label=L, icon=I); mgi(s, mgg.lengths(t0=0.3), 'Longer than *three jumbo jets*', 'It was 245 meters long. You could park three jumbo jets nose to tail and it would still be longer')
s = scene("And it wasn't held up", label=L, icon=I); img(s, 'hind_gondola', 'No wings: *it floated*', "And it wasn't held up by wings. It floated")
s = scene('In 1936', label=L, icon=I); img(s, 'hind_ny', '1936: the *elegant* way across', 'In 1936, it was the most elegant way to cross the Atlantic')
s = scene('Passengers slept', label=L, icon=I); img(s, 'hind_cutaway', 'Cabins, a *dining room*', 'Passengers slept in private cabins, ate in a dining room')
img(s, 'hind_lounge', 'Large *slanted windows*', 'and watched the ocean through large slanted windows')
s = scene('The fastest ships', label=L, icon=I); mgi(s, mgg.bars3([('Fastest ships', 1.0, '~4 days', False), ('Hindenburg', 0.62, '2-3 days', True)]), 'Across the Atlantic', 'The fastest ships took around four days. The Hindenburg could do it in two or three')
s = scene('It even had a smoking', label=L, icon=I); img(s, 'hind_dining', 'It even had a *smoking room*', 'It even had a smoking room, which sounds unbelievable when you remember what was above it')
s = scene('200,000 cubic', label=L, icon=I); mgi(s, mg.counter(200000, 'cubic metres of hydrogen', size_px=150), '', '200,000 cubic meters of hydrogen')
side(s, 'One of the most *flammable* gases', 'one of the most flammable gases on Earth', icon='1f525')
s = scene('It had been designed', label=L, icon=I); side(s, 'Designed for *helium*', "It had been designed for helium, which doesn't burn", icon='1f6e0')
side(s, 'America *banned its export*', 'But America controlled the supply and had banned its export', icon='1f6ab')
s = scene('On May 6th', label=L, icon=I); img(s, 'hind_side', 'May 6, 1937: *New Jersey*', 'On May 6th, 1937, the Hindenburg arrived in New Jersey with 97 people on board', note=('1937', None))
s = scene('As it came into land', label=L, icon=I); img(s, 'hind_fire', 'Flames *near the tail*', 'As it came into land, flames appeared near the tail')
mgi(s, mgg.burn(t0=0.2, dur=1.8), '', 'In little more than half a minute, it was gone')
s = scene('36 people died', label=L, icon=I); img(s, 'hind_fire2', '*36* people died', '36 people died, including one man on the ground')
mgi(s, mg.counter(62, 'survived'), '', 'And somehow, 62 people on board survived')
s = scene('Other air disasters', label=L, icon=I); text(s, 'This one was *filmed*', 'Other air disasters have killed more, but this one was filmed')
s = scene('The world watched', label=L, icon=I); img(s, 'hind_fire', 'The world watched it *again and again*', 'The world watched it burn again and again')
s = scene('The age of the giant', label=L, icon=I); text(s, 'The age of the *giant airship* ended', 'The age of the giant airship ended that evening, too')

# 8 ---------------- An-225
L = 'Antonov An-225'; I = ic('an225_fly')
chapter('Antonov An-225', 7, 'Mriya: The Dream', sub=True)
s = scene('Only one was ever', label=L, icon=I); img(s, 'an225_fly', 'Only *one* was ever finished', 'Only one was ever finished')
s = scene('Its name was', label=L, icon=I); img(s, 'an225_front', '*Mriya* = "dream"', 'Its name was Maria. In Ukrainian, it means dream')
s = scene('It was created', label=L, icon=I); img(s, 'buran', 'Built to carry *the Soviet shuttle*', 'It was created in the 1980s for one extraordinary job, to carry the Soviet space shuttle on its back')
s = scene('It had six engines', label=L, icon=I); img(s, 'an225_wheels', 'Six engines, *32 wheels*', 'It had six engines, 32 wheels')
mgi(s, mg.counter(640, 'at take-off', suffix=' t'), '', 'and it could weigh 640 tons at takeoff')
s = scene('That made it', label=L, icon=I); img(s, 'an225_wide', 'The *heaviest aircraft* ever built', 'That made it the heaviest aircraft ever built')
s = scene('It first flew', label=L, icon=I); mgi(s, mg.timeline([('1988', 'first flight'), ('1994', 'grounded'), ('2001', 'back'), ('2022', 'destroyed')], dur=0.8), '', 'It first flew in December 1988')
s = scene('Then the Soviet Union', label=L, icon=I); img(s, 'buran', 'Shuttle programme *died*', 'Then the Soviet Union collapsed and the shuttle program died with it')
s = scene('The biggest plane', label=L, icon=I); text(s, '*Nothing left* to carry', 'The biggest plane in the world had nothing left to carry')
s = scene('In 1994', label=L, icon=I); img(s, 'an225_side', '1994: *grounded*', 'In 1994, its flight stopped. For years, it just sat there')
side(s, 'Nearly *scrap*', 'It could easily have ended as scrap', icon='1f494')
s = scene('But in 2001', label=L, icon=I); img(s, 'an225_fly', '2001: *brought back*', 'But in 2001, its Ukrainian owners brought it back')
s = scene('And the world discovered', label=L, icon=I); text(s, 'The world *needed a giant*', 'And the world discovered it needed a giant after all')
s = scene('That same year', label=L, icon=I); mgi(s, mg.counter(250, 'of cargo in one flight', fmt='{:.0f}+', suffix=' t'), '', 'That same year, it lifted more than 250 tons of cargo in one flight')
img(s, 'an225_nose', 'Including *five battle tanks*', 'including five battle tanks')
s = scene('Later, it carried', label=L, icon=I); img(s, 'an225_load', 'A generator as heavy as *a blue whale*', 'Later, it carried a single power station generator that weighed about as much as a blue whale')
s = scene('And wherever it landed', label=L, icon=I); img(s, 'an225_crowd', 'Crowds came *just to watch*', 'And wherever it landed, crowds came out just to watch')
s = scene('Then came February', label=L, icon=I); text(s, 'February 2022: *Russia invaded Ukraine*', 'Then came February 2022. Russia invaded Ukraine')
s = scene('One of the first', label=L, icon=I); img(s, 'an225_side', 'Parked at *Hostomel*', 'One of the first battles was at Hostomel, the airport where Maria was parked')
s = scene('When the fighting', label=L, icon=I); img(s, 'an225_wreck', 'The *broken* Mriya', 'When the fighting ended, photographs showed the hangar torn open. And underneath it, the broken nose of the only AN-225 in the world')
s = scene('A second one', label=L, icon=I); side(s, 'A second one: *never finished*', 'A second one was started decades ago, but never finished', icon='1f477')
s = scene('People have promised', label=L, icon=I); side(s, 'Rebuild? *A fortune*', 'People have promised to rebuild the dream. But it would cost a fortune', icon='1f4b5')
side(s, 'Nobody knows *when, or if*', 'and while the war goes on, nobody can say when or if it will happen', icon='1f914')
s = scene('For more than 30', label=L, icon=I); img(s, 'an225_fly', 'When nothing else was *big enough*', 'For more than 30 years, it was the plane people called when nothing else was big enough')
s = scene('And now, nothing', label=L, icon=I); text(s, 'Now nothing is big enough *to replace it*', 'And now, nothing is big enough to replace it')

# ---------------- ending
L0 = 'Eight Giants'
SC.append(Scene(peek('Eight Giants')[0] - LEAD, 'hub', idx=None)); sp('Eight Giants')
s = scene('One flew for less', label=L0); img(s, 'goose_water', 'One flew for *under a minute*', 'One flew for less than a minute')
img(s, 'ant20_air', 'One destroyed by *a tiny plane*', 'One was destroyed by a plane a fraction of its size')
s = scene('and one is still lying', label=L0); img(s, 'km', 'One is still *on the sea floor*', 'and one is still lying at the bottom of the sea', note=ILL)
s = scene('They all looked', label=L0); text(s, 'Too big to fly. *Every one did.*', 'They all looked too big to fly, and every one of them did')
s = scene('For most, the hard', label=L0); text(s, 'The hard part: *a world that needed them*', "For most, the hard part wasn't leaving the ground. It was finding a world that still needed them")
s = scene('So if you could', label=L0); a = peek('So if you could')[0]
ch = mgn.choice3([(cutout('goose_model', (900, 500)), 'Spruce Goose'), (cutout('hind_ill', (900, 500)), 'Hindenburg'), (cutout('an225_fly', (900, 500)), 'An-225')], [0.3, 0.9, 1.5])
s.add(kind='mg', fn=ch, cap='Which one would *you* bring back?', span=sp('So if you could bring one of them back for a single flight with you on board, which one would it be'), t=a, box=SINGLE_BOX, note=None, circles=[])
END = C.w[-1][2] + 1.2
SC.append(Scene(END, 'content', label=None)); SC[-1].add(kind='text', cap='*Watch next*', span=(END + 0.2, END + 0.6), t=END + 0.2)
END += 10.0


STYLES = ['type', 'flow', 'fade', 'type', 'fixed', 'flow', 'type', 'fade', 'flow', 'fixed']
_k = 0
for _s in SC:
    if not any(it.get('cap') for it in _s.items) or any(it.get('style') for it in _s.items): continue
    st = STYLES[_k % len(STYLES)]; _k += 1
    for it in _s.items: it['style'] = st

def frame(t):
    i = max(k for k in range(len(SC)) if SC[k].t0 <= t) if t >= SC[0].t0 else 0
    sc = SC[i]
    if sc.kind == 'hub': return render_hub(HUB, sc.kw['idx'], sc.t0, t, sc.kw.get('tag'), sc.kw.get('fade', False))
    return render_content(sc, t, sc.kw.get('label'), sc.kw.get('icon'))

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2:
        for tt in sys.argv[2:]: frame(float(tt)).save(f'{J}/qa/s_{tt}.png')
        sys.exit()
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-nostdin', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', f'{J}/audio/vo.mp3', '-filter_complex', '[1:a]atrim=0:%f,loudnorm=I=-14:TP=-1.5:LRA=11,apad[a]' % END,
                           '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '192k', '-t', str(END), '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for f in range(int(END * FPS)): ff.stdin.write(frame(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print('done', END)
