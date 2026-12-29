"""Eight Giants: Style Pattern 2 + zoom holds + mixed captions + motion graphics."""
import sys, os, subprocess
sys.path.insert(0, '/tmp/claude-0/s/068610786061/scratchpad/types')
from engine import Cues
from engine3 import *
import engine3, mg, mgn, mgg, mgt
CROP.update({'isl_loganair': (0, 0.25, 1, 1), 'tristar_tail': (0, 0.1, 1, 0.8), 'atr_prop': (0, 0.1, 1, 0.9)})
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
HUB = hub_canvas([('isl_loganair', 'Commuter'), ('mv_close', 'Seaplane'), ('atr_fly', 'Turboprop'), ('e175_fly', 'Regional Jet'), ('a320_lh', 'Narrow-Body'),
                  ('a321_fly', 'Long-Range Narrow'), ('dc10_aa', 'Three-Engine Jet'), ('b777_ua', 'Wide-Body Twin'), ('b747_qantas', 'Jumbo'), ('a3501000', 'Ultra-Long-Range'),
                  ('global_fly', 'Private Jet'), ('conc_ba', 'Supersonic'), ('x48b', 'Blended Wing')], cols=5, scale=0.74, gap=40)
def chapter(ph, idx, tag, first=False, sub=False, black=False):
    s0, e0 = peek(ph)
    if sub:
        ts = prev_end(s0) + 0.1; sc = Scene(ts, 'content', label=None); SC.append(sc)
        sc.add(kind='side', cap='*Subscribe* for more planes', span=(ts + 0.05, ts + 0.5), t=ts + 0.05, icon='1f514', style='fixed')
    elif black:
        SC.append(Scene(prev_end(s0) + 0.45, 'black'))
    else: SC.append(Scene(0.0 if first else max(prev_end(s0) + 0.15, s0 - 1.4), 'hub', idx=None))
    z = max(0.3, s0 - 0.35); SC.append(Scene(z, 'hub', idx=idx, tag=tag)); HOLD[0] = z + ZOOM_T + 3.0
    sp(ph)
def ic(k): return cutout(k, ICON_BOX)
ILL = ('Illustration', None)

NOTE = lambda txt: (txt, None)

# 1 ---------------- Commuter plane
L = 'Commuter Plane'; I = ic('isl_ill')
chapter('the commuter plane', 0, 'The Island Bus', first=True)
s = scene('its fastest recorded', label=L, icon=I); mgi(s, mgt.stopwatch(53, t0=0.2, dur=1.6), 'Fastest flight: just *53 seconds*', 'its fastest recorded time is just 53 seconds')
s = scene('On a normal day', label=L, icon=I); img(s, 'isl_loganair', 'Normally: *a minute or two*', 'On a normal day, it takes a minute or two')
s = scene('It links two', label=L, icon=I); img(s, 'westray_sea', '*Westray* to *Papa Westray*', 'It links two small islands, Westrae and Papa Westrae')
s = scene('less than two miles', label=L, icon=I); mgi(s, mgg.bars3([('Westray to Papa Westray', 1.7 / 2.42, '~1.7 mi', True), ("Heathrow's longest runway", 1.0, '~2.4 mi', False)]), 'Shorter than *a runway*', "less than two miles apart. That's shorter than Heathrow's longest runway")
s = scene('The aircraft is', label=L, icon=I); img(s, 'isl_grass', 'Britten-Norman *Islander*', 'The aircraft is a Briton Norman Islander')
side(s, 'Two propellers, *~8 seats*', 'two propellers and about eight passenger seats', icon='2708')
s = scene("There's no aisle", label=L, icon=I); mgi(s, mgt.seats([1, 1, 1], rows=4, note='No aisle, no toilet'), 'No aisle. *No toilet.*', "There's no aisle and no toilet")
s = scene('You climb in', label=L, icon=I); img(s, 'isl_close', 'In through a side door, *like a car*', 'You climb in through a side door, almost like a car')
side(s, 'Right *behind the pilot*', 'and you may end up sitting right behind the pilot', icon='1f440')
s = scene('It looks basic', label=L, icon=I); text(s, 'Basic, because *it has to be*', 'It looks basic because it has to be')
s = scene('These planes land', label=L, icon=I); img(s, 'papa_sign', 'Short strips: *grass or gravel*', 'These planes land on short strips, sometimes just grass or gravel')
side(s, 'A jet could *never stop* here', 'in places where a jet could never stop', icon='1f6ab')
s = scene("They're simple", label=L, icon=I); img(s, 'isl_grass', 'Simple, tough, *cheap*', "They're simple, tough, and cheap enough to fly with only a few people on board")
s = scene('For a tourist', label=L, icon=I); text(s, 'For a tourist: *a fun story*', "For a tourist, it's a fun story")
s = scene('For the people', label=L, icon=I); img(s, 'westray_land', 'For the islanders: *the bus*', "For the people who live there, it's the bus")
side(s, 'Work, school, *a doctor*', 'It connects them to work, to school, and to a doctor', icon='1f477')

# 2 ---------------- Seaplane
L = 'Seaplane'; I = ic('to_land')
chapter('The Seaplane', 1, 'The Sea Is the Runway')
s = scene('But what if an island', label=L, icon=I); img(s, 'mv_aerial', 'Too small for *even grass*?', 'But what if an island is too small for even a grass strip')
side(s, 'Use *the sea*', 'Then you use the sea', icon='1f4a8')
s = scene('Take a small propeller', label=L, icon=I); img(s, 'to_water', 'Wheels off, *two long floats*', 'Take a small propeller plane, remove the wheels, and fit two long floats')
s = scene('Now every calm', label=L, icon=I); img(s, 'to_land', 'Every calm stretch: *a runway*', 'Now every calm stretch of water is a possible runway')
s = scene('The Maldives has turned', label=L, icon=I); img(s, 'mv_dock', 'The Maldives: *a transport system*', 'The Maldives has turned this into a whole transport system')
s = scene('One airline there', label=L, icon=I); mgi(s, mg.counter(60, 'Twin Otters, one airline', fmt='{:.0f}+'), '', 'One airline there flies more than 60 twin otters')
img(s, 'mv_close', 'Airport *straight to the hotel*', 'carrying tourists from the main airport straight to their hotels')
s = scene('But floats come', label=L, icon=I); img(s, 'mv_takeoff', 'Floats: heavy, *draggy*', "But floats come at a price. They're heavy, they drag through the air")
side(s, 'Salt water *attacks metal*', 'and salt water attacks metal, so these planes need constant care', icon='1f6e0')
s = scene("And water isn't like", label=L, icon=I); text(s, 'Water *moves*', "And water isn't like a runway. It moves")
s = scene('The pilot has to read', label=L, icon=I); img(s, 'mv_cockpit', 'Wind, waves, *boats*', 'The pilot has to read the wind, the waves, and any boats nearby')
s = scene("That's much harder", label=L, icon=I); img(s, 'mv_palm', 'Seaplanes fly *in daylight only*', "That's much harder in the dark, so in the Maldives, seaplanes fly only in daylight")
s = scene('Land there after', label=L, icon=I); img(s, 'mv_view', 'Hotel: *40 minutes* away', 'Land there after sunset, and your hotel may be only 40 minutes away')
side(s, 'Wait for *sunrise*', "You'll still be waiting for sunrise", icon='1f914')

# 3 ---------------- Turboprop
L = 'Turboprop'; I = ic('atr_fly')
chapter('The turboprop', 2, 'A Jet Engine Turning a Propeller')
s = scene('Many passengers see', label=L, icon=I); img(s, 'atr_prop', 'Propellers = *old*?', 'Many passengers see the propellers and think, this plane is old')
s = scene('It may be newer', label=L, icon=I); img(s, 'atr_ground', 'Maybe *newer* than the jet beside it', 'It may be newer than the jet parked beside it')
s = scene('Inside a turboprop', label=L, icon=I); img(s, 'tp_cutaway', 'Inside: *a jet engine*', 'Inside a turboprop is a jet engine')
mgi(s, mgt.clip('guppy_prop'), 'Power turns a *big propeller*', 'but instead of pushing the plane mainly with hot exhaust, it uses its power to turn a large propeller', note=NOTE('NASA Super Guppy turboprops'))
s = scene('At lower speeds', label=L, icon=I); text(s, 'At lower speeds: *brilliantly efficient*', "At lower speeds, that's brilliantly efficient")
s = scene('On short trips', label=L, icon=I); img(s, 'tp_engine', 'Short trips: *far less fuel*', 'On short trips, a turboprop can burn far less fuel than a similar sized jet')
side(s, 'Depends on *plane and route*', 'although the exact saving depends on the aircraft and the route', icon='26fd')
s = scene('The most familiar', label=L, icon=I); img(s, 'atr_fly', 'The *ATR 72*: ~70 seats', 'The most familiar one today is the ATR-72 with around 70 seats')
s = scene("It's slower", label=L, icon=I); mgi(s, mgg.bars3([('ATR 72', 500 / 850, '~500 km/h', True), ('Typical jet', 1.0, '~850 km/h', False)]), 'Slower...', "It's slower, at roughly 500 kilometers an hour")
s = scene('But on a short flight', label=L, icon=I); text(s, 'A jet barely climbs *before coming down*', 'But on a short flight, a jet barely has time to climb before it has to come down again')
s = scene('You might lose', label=L, icon=I); mgi(s, mg.counter(20, 'minutes lost, at most', v0=0, fmt='15-{:.0f}'), '', 'You might lose only 15 or 20 minutes')
s = scene('So why doesn', label=L, icon=I); img(s, 'atr_cockpit', 'So why not *everyone*?', "So why doesn't everyone use them")
side(s, 'Noise, speed... *and us*', 'Partly noise, partly speed on longer routes, and partly us because a lot of passengers trust the look of a jet', icon='1f914')

# 4 ---------------- Regional jet
L = 'Regional Jet'; I = ic('e175_fly')
chapter('The Regional Jet', 3, 'Sized by a Contract')
s = scene('In America, the size', label=L, icon=I); img(s, 'e175_fly', 'Sized by engineers... *and a contract*', 'In America, the size of this plane was decided partly by engineers, and partly by a contract')
s = scene('These jets carry', label=L, icon=I); mgi(s, mg.counter(100, 'passengers', v0=50, fmt='50-{:.0f}'), 'Small cities *to big airports*', 'These jets carry around 50 to 100 people, from smaller cities to big airports')
s = scene('The name on the side', label=L, icon=I); img(s, 'e175_delta', 'Famous name, *different company* flying', 'The name on the side may be a famous airline, but a different company is often flying it')
s = scene('Pilots at the big', label=L, icon=I); side(s, 'Big-airline pilots saw *a danger*', 'Pilots at the big airlines saw a danger', icon='1f440')
side(s, 'Bigger jets = *their jobs* gone?', 'If smaller companies could fly bigger and bigger jets, their own jobs might disappear', icon='1f4c9')
s = scene('So their unions', label=L, icon=I); text(s, 'The limits: *scope clauses*', 'So their unions negotiated limits known as scope clauses')
s = scene("This isn't aviation", label=L, icon=I); side(s, 'Not law: *a deal*', "This isn't aviation law. It's a deal between airlines and their pilots", icon='1f91d')
s = scene('And at the three', label=L, icon=I); mgi(s, mg.counter(76, 'seats: the usual limit'), '', 'And at the three largest traditional American airlines, the usual limit became 76 seats')
s = scene("That's why an Embraer", label=L, icon=I); img(s, 'e175_gate', 'E175: often *exactly 76*', "That's why an Embraer E175, which can hold more, often flies with exactly 76")
s = scene('For the pilots', label=L, icon=I); side(s, 'Pilots: careers *protected*', "For the pilots, it protected careers they'd spent decades building", icon='1f44d')
side(s, 'Small airlines: *a ceiling*', "For the smaller companies, it was a ceiling they couldn't break through", icon='1f6ab')
s = scene('That one number', label=L, icon=I); text(s, 'One number: *a peace treaty*', 'That one number is a peace treaty')
s = scene('For you, though', label=L, icon=I); mgi(s, mgt.seats([2, 2], note='Two seats each side'), 'The *middle seat* doesn\'t exist', "For you, though, there's good news. Most of these jets have two seats on each side, which means the worst seat in aviation, the middle one, doesn't exist")

# 5 ---------------- Narrow-body
L = 'Narrow-Body'; I = ic('a320_spirit')
chapter('The Narrow Body', 4, 'The Workhorse')
s = scene("If you've flown only", label=L, icon=I); img(s, 'a320_ramp', 'Flown once? *Probably this*', "If you've flown only once in your life, it was probably on one of these")
s = scene('One aisle', label=L, icon=I); mgi(s, mgt.seats([3, 3]), 'One aisle, *three each side*', 'One aisle, usually three seats on each side')
s = scene('This is the Boeing', label=L, icon=I); img(s, 'b737_sw', 'Boeing *737*', 'This is the Boeing 737')
img(s, 'a320_lh', 'Airbus *A320*', 'and the Airbus A320')
s = scene('and together', label=L, icon=I); mgi(s, mg.counter(24000, 'delivered together', fmt='{:,.0f}+'), '', 'and together, more than 24,000 have been delivered')
s = scene('For decades', label=L, icon=I); img(s, 'b737_sw', 'For decades: *737 = No. 1*', 'For decades, the 737 was number one')
s = scene('Then, in October', label=L, icon=I); img(s, 'a320_spirit', 'Oct 2025: *A320 family passed it*', 'Then, in October 2025, the A320 family finally passed it')
s = scene('But why do they stop', label=L, icon=I); text(s, 'Why stop at *six across*?', 'But why do they stop at six seats across? Why not seven or eight')
s = scene('Imagine sitting', label=L, icon=I); mgi(s, mgt.seats([4, 3], mark='window', cross=True), '*Three people* between you and the aisle', 'Imagine sitting by the window in an emergency with three people between you and the aisle')
s = scene("Safety rules don't", label=L, icon=I); mgi(s, mgt.seats([3, 3], mark='middle'), 'One aisle: *3 each side is the limit*', "Safety rules don't allow it. On a plane with one aisle, three seats on each side is the limit")
s = scene('Add one more', label=L, icon=I); mgi(s, mgt.seats([2, 4, 2], rows=4), 'One more = *a second aisle*', 'Add one more and you need a second aisle, which means a wider, heavier aircraft')
s = scene('So six became', label=L, icon=I); img(s, 'a320_lh', 'Six: *the sweet spot*', 'So six became the sweet spot. As many people as possible in the slimmest body possible')
s = scene('And these planes work', label=L, icon=I); mgi(s, mgt.daychain(5), '4-5 cities *in a day*', 'And these planes work hard. One might fly to four or five cities in a day, often spending less than an hour on the ground')
s = scene('An airliner only', label=L, icon=I); img(s, 'b737_belly', 'Only makes money *when moving*', "An airliner only makes money when it's moving")

# 6 ---------------- Long-range narrow-body
L = 'Long-Range Narrow-Body'; I = ic('a321_fly')
chapter('The Long Range Narrow Body', 5, 'Small Plane, Big Ocean')
s = scene('Same single aisle', label=L, icon=I); mgi(s, mgt.seats([3, 3]), 'Same aisle, same six...', 'Same single aisle, same six seats across')
side(s, '...*across an ocean*', "But now you're crossing an ocean in it", icon='1f4a8')
s = scene('This is the Airbus', label=L, icon=I); img(s, 'a321_fly', 'Airbus *A321XLR*', 'This is the Airbus A321XLR', note=NOTE('A321neo family'))
side(s, 'XLR = *Extra Long Range*', 'The letters stand for extra long range', icon='1f3af')
s = scene('Airbus says it can fly', label=L, icon=I); mgi(s, mg.counter(8700, 'range, says Airbus', fmt='{:,.0f}', suffix=' km'), '', 'Airbus says it can fly up to 8,700 kilometers')
s = scene('The secret is under', label=L, icon=I); mgi(s, mgt.tank(), 'The secret: *under the floor*', 'The secret is under the floor. Behind the main wheels, Airbus built in an extra fuel tank that holds almost 13,000 liters')
s = scene('In November 2024', label=L, icon=I); img(s, 'iberia', 'Nov 2024: *Iberia*', 'In November 2024, the Spanish airline Iberia')
mgi(s, mgt.route([(0.85, 0.5, 'Madrid'), (0.15, 0.4, 'Boston')], [(0, 1, 'red', 'nonstop')]), 'Madrid to *Boston*', 'used one to fly passengers from Madrid to Boston')
s = scene('Now, why would', label=L, icon=I); text(s, 'Why a *small plane* for a long trip?', 'Now, why would anyone want a small plane for such a long trip')
s = scene('Because of empty', label=L, icon=I); side(s, 'Because of *empty seats*', 'Because of empty seats', icon='1f4b8')
s = scene('Imagine two cities', label=L, icon=I); mgi(s, mgg.bars3([('Daily demand', 150 / 400, '150 people', True), ('Giant jet seats', 1.0, '~400', False)]), 'A giant plane *loses money*', 'Imagine two cities where only 150 people want to travel each day. A giant plane would lose money')
s = scene('This one can make', label=L, icon=I); img(s, 'a321_nose', 'This one *makes it work*', 'This one can make it work')
side(s, 'New *direct* flights', 'So you may get a direct flight that never existed before', icon='2708')
s = scene('The catch is', label=L, icon=I); mgi(s, mgt.route([(0.85, 0.5, 'Madrid'), (0.15, 0.4, 'Boston')], [(0, 1, 'red', '~8 hours')], t0=-9), '~8 hours, *one aisle*', 'The catch is spending around eight hours in a narrow cabin, with one aisle')
side(s, 'One *very popular* set of toilets', 'and one very popular set of toilets', icon='1f635')

# 7 ---------------- Three-engine jet
L = 'Three-Engine Jet'; I = ic('dc10_aa')
chapter('The Three Engine Jet', 6, 'The Compromise')
s = scene('Today, two engines', label=L, icon=I); mgi(s, mgt.clip('b777_ocean'), 'Today: *two engines*, any ocean', 'Today, two engines can take you across an ocean', note=NOTE("NASA's Boeing 777"))
s = scene('There was a time', label=L, icon=I); text(s, 'Once, almost *unthinkable*', 'There was a time when that was almost unthinkable')
s = scene('and it gave us', label=L, icon=I); img(s, 'dc10_aa', 'The *three-engine* jet', 'and it gave us the three engine jet')
img(s, 'tristar_tail', 'An engine *in the tail*', 'It had an engine in its tail')
s = scene('and one of the biggest', label=L, icon=I); text(s, 'Because of *a rule*', 'and one of the biggest reasons was a rule about flying over the ocean')
s = scene('In the 1950s', label=L, icon=I); side(s, '1950s: engines *failed more*', 'In the 1950s, engines failed far more often', icon='1f525')
s = scene('So American rules', label=L, icon=I); mgi(s, mgt.etops(60), 'Two engines: *within 60 min*', 'So American rules kept planes with two engines within about 60 minutes of an airport. Over the Atlantic, that could mean long detours')
s = scene('Four engines solved', label=L, icon=I); mgi(s, mgt.clip('dc8_to'), 'Four engines: *lots of fuel*', 'Four engines solved the problem, but they burned a lot of fuel', note=NOTE('NASA DC-8, a four-engine jet'))
mgi(s, mgg.bars3([('Four engines', 1.0, 'lots of fuel', False), ('Three engines', 0.75, 'the compromise', True), ('Two engines', 0.5, 'detours', False)]), 'Three: *the compromise*', 'Three was the compromise')
s = scene('Enough engines', label=L, icon=I); text(s, 'No paying to feed *a fourth*', 'Enough engines to cross the ocean without paying to feed a fourth')
s = scene('In 1964', label=L, icon=I); mgi(s, mg.timeline([('1950s', '60-min rule'), ('1964', 'trijets freed'), ('1985', '767: 120 min')], dur=0.6), '1964: trijets *freed*', 'In 1964, three engine planes were freed from the 60-minute rule')
s = scene('Then came the great', label=L, icon=I); img(s, 'dc10_klm', '*DC-10*', 'Then came the great wide-body trijets, the DC-10')
img(s, 'tristar_fly', 'Lockheed *TriStar*', 'and the Lockheed TriStar')
s = scene('But that middle', label=L, icon=I); img(s, 'tristar_tail', 'High in the tail: *hard to fix*', 'But that middle engine was awkward. It sat high in the tail, where it was harder to reach and repair')
s = scene('Meanwhile, engines', label=L, icon=I); text(s, 'Engines got *remarkably reliable*', 'Meanwhile, engines were becoming remarkably reliable, and the rules slowly caught up')
s = scene('In 1985', label=L, icon=I); mgi(s, mgt.etops(120, direct=True), '1985: a 767 gets *120 min*', 'In 1985, a two engine Boeing 767 crossed the Atlantic with permission to fly up to 120 minutes from an airport')
s = scene('The third engine', label=L, icon=I); img(s, 'dc10_aa', 'The third engine: *no reason left*', 'The third engine had lost its reason to exist')
s = scene('Today, trijets', label=L, icon=I); text(s, 'Trijets: *almost gone*', 'Today, trijets have almost completely disappeared from passenger service')

# 8 ---------------- Wide-body twin
L = 'Wide-Body Twin'; I = ic('b777x')
chapter('The Wide Body Twin', 7, 'Two Engines, Any Ocean')
s = scene("You're over the middle", label=L, icon=I); mgi(s, mgt.clip('b777_cloud'), 'Mid-Pacific, *two engines*', "You're over the middle of the Pacific, hours from land, with only two engines", note=NOTE("NASA's Boeing 777"))
side(s, 'One of the *safest* ways to travel', "And it's one of the safest ways to travel ever invented", icon='1f44d')
s = scene('This family includes', label=L, icon=I); img(s, 'b777x', 'Boeing *777*', 'This family includes the Boeing 777')
img(s, 'b787_lot', '*787* Dreamliner', 'the 787 Dreamliner')
s = scene('and the Airbus A350', label=L, icon=I); img(s, 'a350_side', 'Airbus *A350*', 'and the Airbus A350')
s = scene('Two aisles', label=L, icon=I); mgi(s, mgt.seats([3, 3, 3], rows=4), 'Two aisles, *250-400 people*', "Two aisles, roughly 250 to 400 people, and most of the world's long routes")
s = scene('The engines are enormous', label=L, icon=I); img(s, 'ge90', 'The engines: *enormous*', 'The engines are enormous')
s = scene('On the largest 777', label=L, icon=I); mgi(s, mgt.engine_vs_body(), 'As wide as *a 737 body*', 'On the largest 777 flying today, each one with its outer casing, is about as wide as the body of a Boeing 737')
s = scene('But the cleverest', label=L, icon=I); text(s, "You can't see it. *You feel it.*", "But the cleverest change is one you can't see. You can only feel it")
s = scene('At cruising height', label=L, icon=I); side(s, 'Cabin air: *thinner* than home', 'At cruising height, the air in a cabin is thinner than at home', icon='1f4a8')
s = scene('Many older planes', label=L, icon=I); mgi(s, mgt.mountains(), 'Feels like *a mountain*', 'Many older planes were designed so it could feel like standing on a mountain up to 8,000 feet high')
s = scene('The 787 has a strong', label=L, icon=I); img(s, 'b787_lot', 'Composite body: *~6,000 ft*', 'The 787 has a strong body made largely from composite materials, so its limit is around 6,000 feet')
s = scene('In research backed', label=L, icon=I); side(s, 'Passengers *felt better*', 'In research backed by Boeing, passengers felt better at that lower level', icon='1f44d')
s = scene('And beneath your feet', label=L, icon=I); img(s, 'cargo_load', 'Below: *another business*', "And beneath your feet, there's another business")
side(s, 'Flowers, phones, *medicine*, fish', "While you're watching a film, the space below may be carrying flowers, phones, medicine, or fresh fish", icon='1f4b0')

# 9 ---------------- Jumbo
L = 'Jumbo Jet'; I = ic('b747_qantas')
chapter('The Jumbo', 8, 'A Hump Built for Boxes')
s = scene('The Boeing 747 has', label=L, icon=I); img(s, 'b747_qantas', 'The most *famous shape*', 'The Boeing 747 has the most famous shape in aviation')
side(s, 'The hump? *Boxes.*', 'and that hump on top is there because of boxes', icon='1f914')
s = scene('In the 1960s', label=L, icon=I); img(s, 'b747_sdasm', '1960s: *Joe Sutter*', 'In the 1960s, an engineer named Joe Sutter was given the job of building the biggest airliner in the world')
s = scene('But at the time', label=L, icon=I); img(s, 'conc_af', 'The future: *supersonic*?', 'But at the time, many people believed the future was supersonic')
side(s, '*Out of date* in a few years?', 'His giant might be out of date within a few years', icon='1f4c9')
s = scene('So Boeing planned', label=L, icon=I); text(s, 'Plan B: *carry cargo*', 'So Boeing planned ahead. If passengers left the 747 behind, it could still carry cargo')
s = scene('To load large cargo', label=L, icon=I); img(s, 'b747f_nose', 'The *nose opens*', 'To load large cargo, you want the nose to open')
img(s, 'b747f_nose2', 'Cockpit moved *upstairs*', "To open the nose, you have to move the cockpit out of the way, so they put it upstairs")
s = scene('The space behind', label=L, icon=I); img(s, 'b747_lounge', 'Behind it: *a lounge*', 'The space behind it became a lounge and later more seats')
s = scene('The supersonic future', label=L, icon=I); text(s, "Supersonic didn't take over. *Sutter's plane did.*", "The supersonic future never took over. Sutter's plane did")
s = scene('It opened long', label=L, icon=I); mgi(s, mgt.clip('sca_to'), 'Long-haul for *millions*', 'It opened long distance travel to millions of people', note=NOTE("NASA's 747, carrying a Space Shuttle"))
mgi(s, mg.timeline([('1969', 'first'), ('2023', 'last')], dur=0.7), '*50+ years* in production', 'and it stayed in production for more than 50 years. The last one was delivered in 2023')
s = scene('Airbus went even', label=L, icon=I); img(s, 'a380_fly', 'Airbus *A380*', 'Airbus went even further with the A380')
img(s, 'a380_stairs', '*Two full decks*', 'with two full decks from front to back')
s = scene('But both had', label=L, icon=I); side(s, 'Four engines *to feed*', 'But both had the same weakness. Four engines to feed', icon='26fd')
side(s, 'Hundreds of seats *to fill*', 'and hundreds of seats to fill', icon='1f4b8')
s = scene('In the end', label=L, icon=I); mgi(s, mgt.clip('b777_close'), 'Beaten by *the wide-body twin*', "In the end, the giants weren't beaten by something bigger. They were beaten by the wide-body twin", note=NOTE("NASA's Boeing 777"))

# 10 ---------------- Ultra-long-range
L = 'Ultra-Long-Range Jet'; I = ic('a3501000')
chapter('The Ultra Long Range Jet', 9, 'Fewer Seats, Further')
s = scene('The Jumbo tried', label=L, icon=I); text(s, 'Jumbo: *more people*', 'The Jumbo tried to carry more people')
s = scene('The next plane', label=L, icon=I); text(s, 'This one: *fewer*, to go further', 'The next plane does the opposite. It carries fewer so it can go further')
s = scene('During the Second', label=L, icon=I); img(s, 'catalina', 'WWII: Qantas *secret missions*', 'During the Second World War, Qantas flew secret missions')
mgi(s, mgt.sunrise2(), 'The sun rose *twice*', 'so long that the people on board saw the sun rise twice')
s = scene('They became known', label=L, icon=I); text(s, 'The *Double Sunrise* flights', 'They became known as the Double Sunrise Flights')
s = scene('Now, Qantas is bringing', label=L, icon=I); side(s, 'The name *returns*', 'Now, Qantas is bringing that name back', icon='1f680')
s = scene('Project Sunrise is', label=L, icon=I); mgi(s, mgt.route([(0.88, 0.75, 'Sydney'), (0.12, 0.3, 'London')], [(0, 1, 'red', 'nonstop')], dur=1.8), 'Project Sunrise: *nonstop*', 'Project Sunrise is its plan to fly from Sydney to London without stopping')
s = scene('The plane is the', label=L, icon=I); img(s, 'a3501000', 'Airbus *A350-1000ULR*', 'The plane is the Airbus A350-1000ULR', note=NOTE('A350-1000'))
s = scene('It first flew', label=L, icon=I); mgi(s, mg.timeline([('Jun 2026', 'first flight'), ('Apr 2027', 'first delivery'), ('Oct 2027', 'passengers')], dur=1.2, pad=0.17), 'The plan', 'It first flew in June 2026. The first delivery is due in April 2027, with passenger flights planned for that October')
s = scene('Airbus says it can stay', label=L, icon=I); mgi(s, mg.counter(22, 'in the air, says Airbus', fmt='{:.0f}', suffix=' h'), '', 'Airbus says it can stay in the air for up to 22 hours')
s = scene('You might expect', label=L, icon=I); text(s, 'Packed? *No.*', 'You might expect a plane like that to be packed')
s = scene('But Qantas is fitting', label=L, icon=I); mgi(s, mgg.bars3([('Project Sunrise A350', 238 / 400, '238 seats', True), ('Typical A350-1000', 1.0, '350+ seats', False)]), 'Only *238 seats*', 'But Qantas is fitting only 238 seats, far fewer than a normal A350 of the same size')
s = scene('The reason is weight', label=L, icon=I); mgi(s, mgt.fuel_spiral(), 'Fuel is *heavy*', 'The reason is weight. To fly further, you need more fuel. But fuel is heavy, so you burn extra fuel just to carry the fuel')
s = scene('Every seat you', label=L, icon=I); img(s, 'a3501000_b', 'Every seat removed: *further*', 'Every seat you remove helps the plane go further')
s = scene('The aircraft can handle', label=L, icon=I); text(s, 'The plane can do 22 hours. *Can you?*', 'The aircraft can handle 22 hours. The real question is whether you can')

# 11 ---------------- Private jet
L = 'Private Jet'; I = ic('global_climb')
chapter('The Private Jet', 10, 'Leaves When You Do')
s = scene('The most expensive', label=L, icon=I); img(s, 'global_door', 'The priciest way to *skip a queue*', 'The most expensive way to avoid a queue')
s = scene('The smallest carry', label=L, icon=I); img(s, 'bizjet', 'Smallest: *about four*', 'The smallest carry about four people')
side(s, 'Largest: *bedroom, shower*', 'The largest have a bedroom, a shower, and enough range to cross half the planet', icon='1f4b0')
s = scene('At the top is', label=L, icon=I); img(s, 'global_fly', 'Bombardier *Global 8000*', 'At the top is the Bombardier Global 8000', note=NOTE('Global family'))
mgi(s, mg.counter(80, 'price (around)', fmt='${:.0f}M'), '', 'It costs around $80 million')
s = scene("and it's the fastest", label=L, icon=I); img(s, 'global_climb', 'Fastest *purpose-built* business jet', "and it's the fastest purpose-built business jet in the world, with a top speed just below the speed of sound")
s = scene("But speed isn't", label=L, icon=I); text(s, 'Not speed. *Control.*', "But speed isn't really what people are paying for. It's control")
s = scene('A private jet leaves', label=L, icon=I); side(s, 'Leaves *when you\'re ready*', "A private jet leaves when you're ready", icon='2708')
side(s, '*Thousands* of small airports', 'and it can use thousands of smaller airports that airlines never visit', icon='1f3db')
s = scene("There's a strange side", label=L, icon=I); mgi(s, mgt.route([(0.15, 0.55, 'Drop-off'), (0.5, 0.35, 'Here'), (0.85, 0.55, 'Next client')], [(0, 1, 'red', 'passenger'), (1, 2, 'dash', 'empty')], dur=1.2), 'The *empty* flight', "There's a strange side to it, too. After dropping someone off, the jet often has to fly somewhere else to collect the next customer")
s = scene('So one of the most', label=L, icon=I); img(s, 'global_fly', 'Across a continent, *nobody in the back*', 'So one of the most luxurious machines ever made can cross a continent with nobody in the back, burning fuel to reach the next person who can afford it', note=NOTE('Global family'))

# 12 ---------------- Supersonic
L = 'Supersonic Airliner'; I = ic('conc_icon')
chapter('The Supersonic Airliner', 11, 'Twice the Speed of Sound')
s = scene('That private jet stops', label=L, icon=I); img(s, 'conc_ba', '*Twice* the speed of sound', 'That private jet stops just short of the speed of sound. This one went twice as fast')
s = scene('In 1996', label=L, icon=I); mgi(s, mgg.bars3([('Concorde, 1996', 2.883 / 7.0, '2 h 52 m 59 s', True), ('Typical airliner', 1.0, '~7 h', False)]), 'New York to London', 'In 1996, Concorde flew from New York to London in 2 hours, 52 minutes, and 59 seconds')
s = scene('No airliner has', label=L, icon=I); text(s, '*Never beaten* by an airliner', 'No airliner has beaten it since')
s = scene('Flying west', label=L, icon=I); img(s, 'conc_tail', 'Land *before* you left (local time)', 'Flying west, you could land in New York at an earlier local time than when you left London')
s = scene('But it carried', label=L, icon=I); img(s, 'conc_seats', 'Only *~100* seats', 'But it carried only about 100 people')
side(s, 'Huge fuel burn, *fortune tickets*', 'and it burned a huge amount of fuel. Tickets cost a fortune', icon='1f4b5')
s = scene('It was also loud', label=L, icon=I); mgi(s, mgt.clip('x59_fly'), 'Loud: *it broke the sound barrier*', 'It was also loud, break the sound barrier', note=NOTE('NASA X-59 supersonic test jet'))
mgi(s, mgt.boom(), 'The *sonic boom*', 'and a boom hits the ground below you')
s = scene('So Concorde saved', label=L, icon=I); img(s, 'conc_nose', 'Full speed: *ocean only*', 'So Concorde saved its full speed for the ocean, and that left very few routes')
s = scene('A fatal crash', label=L, icon=I); mgi(s, mg.timeline([('2000', 'fatal crash'), ('2003', 'retired')], dur=0.6), 'Crash, demand, *costs*', 'A fatal crash in 2000, falling demand, and rising costs all took their toll')
s = scene('In 2003', label=L, icon=I); img(s, 'conc_sunset', '2003: Concorde *retired*', 'In 2003, Concorde retired')
s = scene('Now an American', label=L, icon=I); side(s, '*Boom* wants it back', 'Now an American company called Boom wants to bring Supersonic travel back', icon='1f680')
s = scene('In January 2025', label=L, icon=I); side(s, 'Jan 2025: XB-1 goes *supersonic*', 'In January 2025, its XB-1 broke the sound barrier', icon='1f4a5')
side(s, 'A small test plane, *no passengers*', 'But that was a small test aircraft never meant for passengers', icon='1f6ab')
s = scene('The real airliner', label=L, icon=I); text(s, '*Overture*: not built yet', "The real airliner called Overture is still being developed. The full-size plane hasn't been built")
s = scene('So for now', label=L, icon=I); img(s, 'conc_af', 'Your grandparents were *faster*', "So for now, we're in a strange position. Your grandparents could cross the Atlantic faster than you can")

# 13 ---------------- Blended wing
L = 'Blended Wing'; I = ic('bwb_ill')
chapter('The Blended Wing', 12, 'Goodbye, Tube', black=True)
s = scene('Every plane so far', label=L, icon=I); mgi(s, mgt.tube_bwb(cutout('bwb_ill', (1000, 600)), t0=0.3), 'Goodbye, *tube*', 'Every plane so far has had the same basic shape, a tube with wings attached. This one gets rid of the tube', note=ILL)
s = scene('The body and the wing', label=L, icon=I); img(s, 'x48b', 'Body + wing = *one shape*', 'The body and the wing become one smooth shape', note=NOTE('NASA X-48B, scale test model'))
s = scene('So instead of just', label=L, icon=I); img(s, 'x48b_fly', 'The body *lifts* too', 'So instead of just being carried by the wings, the body helps to lift the plane as well', note=NOTE('NASA X-48B, scale test model'))
s = scene('A company called', label=L, icon=I); img(s, 'bwb_model', '*JetZero*: full-size test plane', 'A company called Jet Zero is building a full-size test aircraft in California', note=NOTE('Concept model, not JetZero'))
side(s, 'First flight goal: *late 2027*', 'It aims to fly it in late 2027', icon='1f3af')
s = scene('The airliner would', label=L, icon=I); mgi(s, mg.counter(250, 'seats (planned)', fmt='~{:.0f}'), '', 'The airliner would carry about 250 people')
mgi(s, mgg.bars3([('Similar plane today', 1.0, '100%', False), ('JetZero target', 0.5, 'up to 50% less', True)]), 'Fuel: *a target*', "and the company's target is to use up to 50% less fuel than similar planes today")
s = scene("That's a target", label=L, icon=I); text(s, 'A target, *not a result*', "That's a target, not a result. It still has to be proven in the air")
s = scene('And there are difficult', label=L, icon=I); img(s, 'x48c', 'Hard questions', 'And there are difficult questions', note=NOTE('NASA X-48C, scale test model'))
side(s, 'Far *from a window*', 'The cabin could be much wider, so many people might sit far from a window', icon='1f440')
s = scene('seats near the edge', label=L, icon=I); side(s, 'Edge seats *feel turns*', 'seats near the edge might feel turns more strongly', icon='1f635')
side(s, 'Everyone must *get out*', 'and everyone still has to be able to get out in an emergency', icon='1f6ab')
s = scene('But for about 70', label=L, icon=I); img(s, 'bwb_dlr', '70 years: *the same look*', 'But for about 70 years, jet airliners have looked almost the same', note=NOTE('Concept model'))
s = scene('This could be the first', label=L, icon=I); img(s, 'x48b', '"Wait... *that\'s a plane*?"', "This could be the first one that makes you stop and ask, wait, that's a plane", note=NOTE('NASA X-48B, scale test model'))

# ---------------- ending
L0 = 'Every Airliner Type'
SC.append(Scene(prev_end(peek('53 seconds between')[0]) + 0.5, 'hub', idx=None))
LINE = [('isl_ill', 10.9, 'Islander'), ('to_land', 15.8, 'Twin Otter'), ('atr_fly', 27.2, 'ATR 72'), ('e175_fly', 31.7, 'E175'), ('global_climb', 33.8, 'Global'), ('a320_spirit', 37.6, 'A320'),
        ('a321_fly', 44.5, 'A321'), ('bwb_ill', 45, 'Blended wing'), ('dc10_aa', 55.5, 'DC-10'), ('conc_icon', 61.7, 'Concorde'), ('b747_qantas', 70.7, '747'), ('a3501000', 73.8, 'A350-1000'), ('b777x', 76.7, '777X')]
s = scene('53 seconds between', label=L0)
a, b = sp('53 seconds between two islands. Up to 22 hours between two sides of the world')
s.add(kind='mg', fn=mgt.lineup([(cutout(k, (700, 350)), Lm, n) for k, Lm, n in LINE]), cap='*53 seconds*... up to *22 hours*', span=(a, b), t=a, box=(1700, 640), note=None, circles=[])
s = scene('No single plane', label=L0); mgi(s, mgt.stopwatch(53, t0=0.1, dur=1.0), 'No single plane *does both*', 'No single plane could do both jobs well')
side(s, "That's why *there are so many*", "That's why there are so many", icon='2708')
s = scene('Every one of them', label=L0); text(s, 'People. Distance. *Cost.*', 'Every one of them is an answer to the same question. How many people, how far, and what will it cost')
s = scene('So here', label=L0); a = peek('So here')[0]
ch = mgt.choice2([(cutout('bwb_ill', (900, 500)), 'Half price, no window'), (photo('window', (900, 560)), 'Full price, window')], [0.4, 1.4])
s.add(kind='mg', fn=ch, cap='Would *you* take it?', span=sp("So here's one for you. If a seat on the blended wing were half the price, but you had no window, would you take it"), t=a, box=SINGLE_BOX, note=None, circles=[])
END = C.w[-1][2] + 1.2
SC.append(Scene(END, 'content', label=None)); SC[-1].add(kind='text', cap='*Watch next*', span=(END + 0.2, END + 0.6), t=END + 0.2)
END += 10.0

STYLES = ['type', 'flow', 'fade', 'type', 'fixed', 'flow', 'type', 'fade', 'flow', 'fixed']
_k = 0
for _s in SC:
    if not any(it.get('cap') for it in _s.items) or any(it.get('style') for it in _s.items): continue
    st = STYLES[_k % len(STYLES)]; _k += 1
    for it in _s.items: it['style'] = st
SC.sort(key=lambda s: s.t0)
BLACK = Image.new('RGB', (W, H), 'black')

def frame(t):
    i = max(k for k in range(len(SC)) if SC[k].t0 <= t) if t >= SC[0].t0 else 0
    sc = SC[i]
    if sc.kind == 'black': return BLACK
    if sc.kind == 'hub': return render_hub(HUB, sc.kw['idx'], sc.t0, t, sc.kw.get('tag'), sc.kw.get('fade', False))
    return render_content(sc, t, sc.kw.get('label'), sc.kw.get('icon'))

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2:
        for tt in sys.argv[2:]: frame(float(tt)).save(f'{J}/qa/s_{tt}.png')
        sys.exit()
    # silence during the black beat after Concorde
    blk = [s.t0 for s in SC if s.kind == 'black'][0]; blk_end = min(s.t0 for s in SC if s.t0 > blk)
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-nostdin', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', f'{J}/audio/vo.mp3', '-filter_complex', "[1:a]atrim=0:%f,volume=enable='between(t,%f,%f)':volume=0,loudnorm=I=-14:TP=-1.5:LRA=11,apad[a]" % (END, blk, blk_end),
                           '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '192k', '-t', str(END), '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for f in range(int(END * FPS)): ff.stdin.write(frame(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print('done', END)
