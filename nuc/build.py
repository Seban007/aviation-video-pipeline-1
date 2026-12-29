"""10 Nuclear-Powered Machines That Sound Made Up: Style Pattern 2 + motion graphics."""
import sys, os, subprocess
sys.path.insert(0, '/tmp/claude-0/s/068610786061/scratchpad/nuc')
from engine import Cues
from engine3 import *
import engine3, mg, mgn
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
    a, b = sp(span_ph); s.add(kind='side', cap=cap, span=(a, b), t=a, icon=icon, point=point); return s
def text(s, cap, span_ph):
    a, b = sp(span_ph); s.add(kind='text', cap=cap, span=(a, b), t=a); return s
def prev_end(t):
    e = 0
    for (_, a, b, _) in C.w:
        if b <= t - 0.05: e = b
    return e
HUB = hub_canvas([('nb36_flight', 'Bomber'), ('naut_sea', 'Submarine'), ('ent_sea', 'Carrier'), ('lenin_ship', 'Icebreaker'), ('nucleon', 'Car'),
                  ('slam', 'Missile'), ('nerva_rail', 'Rocket'), ('kosmos', 'Satellite'), ('pace_hand', 'Pacemaker'), ('voy_art', 'Voyager 1')], cols=5)
def chapter(ph, idx, tag):
    s0, e0 = peek(ph)
    SC.append(Scene(max(prev_end(s0) + 0.15, s0 - 1.4), 'hub', idx=None))
    z = s0 - 0.35; SC.append(Scene(z, 'hub', idx=idx, tag=tag)); HOLD[0] = z + ZOOM_T + 3.0
    sp(ph)
def ic(k): return cutout(k, ICON_BOX)
GO = -9   # animation already finished = static end pose

# 1 ---------------- bomber (opens directly on the aircraft, no title screen)
L = 'Nuclear Bomber'; I = ic('nb36_flight2')
s = scene('Nuclear Bomber', label=L, icon=I); sp('Nuclear Bomber')
img(s, 'nb36_flight', 'A working *nuclear reactor* inside a plane', 'In the 1950s, America put a working nuclear reactor inside a plane')
side(s, 'Switched on *in the air*', 'Then they switched it on in the air', icon='1f4a5')
s = scene('The U.S. Air Force', label=L, icon=I); img(s, 'b36_x', 'A bomber that stays up *for days*', 'The U.S. Air Force dreamed of a bomber that could stay up for days')
s = scene('So it took a giant', label=L, icon=I); img(s, 'b36_x', 'A giant *B-36*', 'So it took a giant B-36')
img(s, 'nb36_nose', 'Renamed the *NB-36H*', 'renamed it the NB-36H, and loaded a reactor on board')
s = scene('But first engineers', label=L, icon=I); text(s, 'Could a crew *survive* in the same plane?', 'But first engineers had to know, could a crew survive sitting in the same plane')
s = scene('So they built', label=L, icon=I); img(s, 'nb36_cockpit', 'A shielded *crew compartment*', 'So they built a crew compartment')
mgi(s, mg.counter(12, 'tons of lead and rubber'), '', 'protected by about 12 tons of lead and rubber')
s = scene('Even its leaded', label=L, icon=I); img(s, 'nb36_nose', 'Windows almost *a foot thick*', 'Even its leaded glass windows were almost a foot thick')
s = scene('Between 1955', label=L, icon=I); img(s, 'nb36_flight2', '1955 to *1957*', 'Between 1955 and 1957')
mgi(s, mg.counter(47, 'flights'), '', 'it flew 47 times')
s = scene('Across all those', label=L, icon=I); mgi(s, mg.counter(89, 'hours of reactor time'), 'A *reported* total', 'Across all those flights, the reactor ran for a reported total of 89 hours')
s = scene("And here's the twist", label=L, icon=I); text(s, "Here's the *twist*", "And here's the twist")
s = scene('The reactor never', label=L, icon=I); img(s, 'nb36_trails', 'The reactor *never* powered the plane', 'The reactor never powered the plane')
side(s, '*Normal engines* did all the work', 'Normal engines did all the work', icon='2708')
s = scene('The reactor was only', label=L, icon=I); img(s, 'nb36_cockpit', 'Only there to *test the shielding*', 'The reactor was only there to test the shielding')
s = scene('In 1961, America', label=L, icon=I); side(s, '1961: programme *cancelled*', 'In 1961, America canceled its nuclear aircraft program', icon='1f6ab')
s = scene('It had proved', label=L, icon=I); img(s, 'nb36_flight', 'It *could* fly a reactor', 'It had proved it could fly a reactor')
side(s, 'It probably *shouldn\'t*', "Then it decided it probably shouldn't", icon='1f914')

# 2 ---------------- submarine
L = 'Nuclear Submarine'; I = ic('naut_illus')
chapter('Nuclear Submarine', 1, 'Under the North Pole')
s = scene('In the sky', label=L, icon=I); img(s, 'nb36_flight2', 'In the sky: *little sense*', 'In the sky, a reactor made little sense')
img(s, 'naut_sea', 'Underwater: *everything changed*', 'Underwater, it changed everything')
s = scene('Early submarines', label=L, icon=I); text(s, "Early subs *couldn't* stay under long", "Early submarines couldn't stay under for long")
s = scene('Their engines needed', label=L, icon=I); side(s, 'Engines need *air*', 'Their engines needed air', icon='1f4a8')
side(s, 'Batteries run *flat*', 'and their batteries ran flat', icon='1f50b' if os.path.exists(f'{J}/emo_user/1f50b.png') else '1f4c9')
s = scene('A reactor needs no air', label=L, icon=I); text(s, 'A reactor needs *no air at all*', 'A reactor needs no air at all')
s = scene('In 1954, the U.S. Navy', label=L, icon=I); img(s, 'naut_surf', '*USS Nautilus*, 1954', 'In 1954, the U.S. Navy commissioned USS Nautilus', note=('1954', None))
img(s, 'naut_sea', "World's first *nuclear submarine*", "the world's first nuclear powered submarine")
s = scene('Four years later', label=L, icon=I); mgi(s, mgn.under_ice(t0=0.4, dur=3.2), 'Under the *North Pole*, 1958', 'Four years later, it slipped beneath the Arctic ice and passed directly under the North Pole')
s = scene("Suddenly, the limit", label=L, icon=I); img(s, 'naut_home', "The limit wasn't *fuel*", "Suddenly, the limit wasn't fuel")
side(s, 'It was *food* and the crew', 'It was food and how long the crew could cope', icon='1f37d' if os.path.exists(f'{J}/emo_user/1f37d.png') else '1f914')

# 3 ---------------- carrier
L = 'Nuclear Aircraft Carrier'; I = ic('ent_sea2')
chapter('Nuclear Aircraft Carrier', 2, 'Eight Reactors, One Ship')
s = scene('If one reactor', label=L, icon=I); img(s, 'naut_sea', 'One reactor for a submarine...', 'If one reactor could do that for a submarine')
img(s, 'ent_sea', 'What could *eight* do?', 'what could eight do')
s = scene('USS Enterprise was', label=L, icon=I); img(s, 'ent_bw', '*USS Enterprise*: first of its kind', 'USS Enterprise was the first carrier of its kind')
mgi(s, mgn.shafts(t0=0.2, step=0.2), '*Two reactors* per shaft', 'with two reactors for each of its four propeller shafts')
s = scene('In 1964, America', label=L, icon=I); img(s, 'ent_emc2', '1964: America *showed it off*', 'In 1964, America showed it off')
s = scene('Enterprise and two', label=L, icon=I); img(s, 'ent_emc2', 'Three nuclear ships *around the world*', 'Enterprise and two other nuclear powered ships sailed around the world')
s = scene('More than 30,000', label=L, icon=I); mgi(s, mgn.globe_route(t0=0.2, dur=2.6), '*No refuelling*', 'More than 30,000 miles in 65 days without refueling')
s = scene('But there was a catch', label=L, icon=I); text(s, 'But there was a *catch*', 'But there was a catch')
s = scene('When Enterprise retired', label=L, icon=I); img(s, 'ent_sea2', 'Removing reactors = *cutting the ship open*', 'When Enterprise retired, removing those reactors meant taking out large sections of the ship')
s = scene('Saving it as a museum', label=L, icon=I); side(s, 'A museum? *Too difficult*', 'Saving it as a museum would have been far too difficult and expensive', icon='1f6ab')
s = scene('The thing that made it', label=L, icon=I); img(s, 'ent_launch', 'What made it *legendary*...', 'The thing that made it legendary')
side(s, '...made it almost *impossible to save*', 'also made it almost impossible to save', point=True)

# 4 ---------------- icebreaker
L = 'Nuclear Icebreaker'; I = ic('lenin_clean')
chapter('Nuclear Icebreaker', 3, 'Power for the Ice')
s = scene('Imagine running out', label=L, icon=I); img(s, 'pole_ice', 'Out of fuel in the *Arctic*?', 'Imagine running out of fuel in the middle of the Arctic')
s = scene('Breaking thick ice', label=L, icon=I); img(s, 'ice_polarstar', 'Enormous power, *day after day*', 'Breaking thick ice takes enormous power day after day')
s = scene('So the Soviet Union', label=L, icon=I); img(s, 'lenin_ship', 'The Soviet icebreaker *Lenin*', 'So the Soviet Union built Lenin')
side(s, 'First nuclear *surface ship*', "the world's first nuclear powered surface ship", icon='1f947' if os.path.exists(f'{J}/emo_user/1f947.png') else None)
s = scene('It joined the Arctic', label=L, icon=I); img(s, 'lenin_deck', 'Joined the Arctic fleet: *1959*', 'It joined the Arctic fleet in 1959')
s = scene('But in 1965', label=L, icon=I); img(s, 'lenin_control', '1965: coolant drained *too early*', 'But in 1965, during refueling, cooling water was drained from one reactor before its used fuel had been taken out', note=('1965', None))
s = scene('The fuel was damaged', label=L, icon=I); side(s, 'Fuel *damaged*', 'The fuel was damaged', icon='1f4a5')
side(s, 'Then a serious *leak*', 'Two years later came a serious leak', icon='2622' if os.path.exists(f'{J}/emo_user/2622.png') else None)
s = scene('In the end', label=L, icon=I); text(s, 'Reactor compartment *removed and replaced*', 'In the end, the damaged reactor compartment was removed and replaced')
s = scene('Still, the idea worked', label=L, icon=I); text(s, 'Still, the idea *worked*', 'Still, the idea worked')
s = scene('In August 1977', label=L, icon=I); img(s, 'pole_bow', 'August 1977: *Arktika*', 'In August 1977, another Soviet icebreaker, Arctica')
img(s, 'pole_wake', 'Through solid ice to the *North Pole*', 'ground its way through solid ice to the North Pole')
s = scene('No surface ship', label=L, icon=I); text(s, 'No surface ship had *ever* been there', 'No surface ship had ever been there before')
s = scene('America tried', label=L, icon=I); img(s, 'sav_sea', "America's nuclear cargo ship: *Savannah*", 'America tried a nuclear cargo ship too called Savannah')
mgi(s, mg.counter(2, 'extra cost every year', fmt='${:.0f}', suffix='M'), '', 'It worked, but being nuclear added almost $2 million a year to its costs')
s = scene('On most oceans', label=L, icon=I); img(s, 'sav_sea', 'Most oceans: *too expensive*', 'On most oceans, nuclear power was too expensive')
img(s, 'pole_bow', 'In the ice: *worth it*', 'In the ice, it was worth it')

# 5 ---------------- car
L = 'Nuclear Car'; I = ic('nucleon')
chapter('Nuclear Car', 4, "Ford's Atomic Dream")
s = scene('Yes, someone', label=L, icon=I); text(s, 'Yes, someone *really* designed one', 'Yes, someone really designed one')
s = scene('In 1958, Ford', label=L, icon=I); img(s, 'nucleon', 'The Ford *Nucleon*, 1958', 'In 1958, Ford revealed a scale model called the Nucleon', note=('Illustration', None))
s = scene('It looked like', label=L, icon=I); img(s, 'nucleon', 'Spaceship meets *pickup truck*', 'It looked like a spaceship crossed with a pickup truck')
side(s, 'Reactor *at the back*', 'with space for a reactor at the back', icon='2622' if os.path.exists(f'{J}/emo_user/2622.png') else None)
s = scene('Ford imagined', label=L, icon=I); mgi(s, mg.counter(5000, 'miles per core'), '', 'Ford imagined around 5,000 miles per core')
side(s, 'Then *swap the core*', "Then you'd pull into a special station and swap it", icon='26fd')
s = scene('There was just one', label=L, icon=I); text(s, 'Just one small problem...', 'There was just one small problem')
s = scene('Everything', label=L, icon=I); text(s, '*Everything*', 'Everything')
s = scene('The shielding would', label=L, icon=I); side(s, 'Shielding *far too heavy*', 'The shielding would have been far too heavy', icon='1f4c9')
side(s, 'A reactor in a *car crash*', 'and nobody wants a reactor in a car crash', icon='1f4a5')
s = scene('The Nucleon never', label=L, icon=I); img(s, 'nucleon', 'Never more than a *model*', 'The Nucleon never went beyond that model')
s = scene('It may be the only car', label=L, icon=I); text(s, 'A fender bender = *radiation emergency*', 'It may be the only car where a fender bender could become a radiation emergency')
# human cost: slower, black-and-white
L2 = 'The Human Cost'
s = scene('But this technology', label=L2); text(s, 'A *real human cost*', 'But this technology had a real human cost')
s = scene('In January 1961', label=L2); img(s, 'inl_aerial_bw', 'January 1961, *Idaho*', 'In January 1961, a small U.S. Army reactor in Idaho surged out of control in an instant', note=('SL-1', None))
s = scene('It killed all three', label=L2); text(s, 'All *three men* were killed', 'It killed all three men working on it')
s = scene('These machines sound', label=L2); text(s, 'These machines sound *unbelievable*', 'These machines sound unbelievable')
t_sub = C.end_of('The danger was real') + 0.25
s = scene('The danger was real', label=L2); text(s, 'The danger was *real*', 'The danger was real')
s = Scene(t_sub, 'content', label=None); SC.append(s); s.add(kind='side', cap='*Subscribe* for more', span=(t_sub + 0.1, t_sub + 0.6), t=t_sub + 0.1, icon='1f514')

# 6 ---------------- missile
L = 'Nuclear Missile'; I = ic('slam')
chapter('Nuclear Missile', 5, 'Project Pluto')
s = scene('Remember the bomber', label=L, icon=I); img(s, 'nb36_flight', 'Remember the *bomber*?', 'Remember the bomber')
img(s, 'nb36_cockpit', 'Shielding because of the *people*', 'It needed heavy shielding because it carried people')
s = scene('So what if you removed', label=L, icon=I); text(s, 'So what if you *removed the people*?', 'So what if you removed the people')
s = scene('That was Project Pluto', label=L, icon=I); img(s, 'slam', '*Project Pluto*', 'That was Project Pluto', note=('Illustration', None))
side(s, 'A *nuclear reactor* for an engine', 'a missile with a nuclear reactor for an engine', icon='2622' if os.path.exists(f'{J}/emo_user/2622.png') else None)
s = scene('The idea was simple', label=L, icon=I); text(s, 'Simple, and *horrifying*', 'The idea was simple and horrifying')
s = scene('Air would rush in', label=L, icon=I); mgi(s, mgn.ramjet(t0=0.1), '', 'Air would rush in at the front, a reactor would heat it, the hot air would blast out of the back')
s = scene('It was meant to fly', label=L, icon=I); mgi(s, mgn.lowfly(t0=0.2, dur=3.0), 'Carrying *nuclear weapons*', 'It was meant to fly at around three times the speed of sound, close to the ground, carrying nuclear weapons')
s = scene('And the air blasting', label=L, icon=I); side(s, 'Its exhaust: *radioactive dust*', 'And the air blasting out behind it could carry radioactive dust', icon='2622' if os.path.exists(f'{J}/emo_user/2622.png') else '1f4a8')
side(s, '...and pieces of its *own fuel*', 'and tiny pieces of its own nuclear fuel', icon='1f631' if os.path.exists(f'{J}/emo_user/1f631.png') else None)
s = scene("This wasn't only", label=L, icon=I); text(s, "This wasn't *only a drawing*", "This wasn't only a drawing")
s = scene('In May 1964', label=L, icon=I); img(s, 'nevada', 'May 1964, *Nevada desert*', 'In May 1964, in the Nevada desert')
mgi(s, mg.counter(5, 'at full power', suffix=' min'), '', 'engineers ran a full-size reactor engine at full power for about five minutes')
s = scene('A roaring nuclear engine', label=L, icon=I); img(s, 'pluto_bldg', 'Bolted to the *ground*', 'A roaring nuclear engine bolted to the ground')
side(s, 'And it *worked*', 'And it worked', point=True)
s = scene('That raised a terrible', label=L, icon=I); text(s, 'Where do you *test-fly* that?', 'That raised a terrible question. Where do you test fly a missile like that')
s = scene('By then, ballistic', label=L, icon=I); text(s, '*Ballistic missiles* already did the job', 'By then, ballistic missiles could already reach the same targets')
s = scene('In July 1964', label=L, icon=I); img(s, 'pluto_site', 'July 1964: *cancelled*', 'In July 1964, Project Pluto was canceled and the missile never flew')
s = scene('Some projects', label=L, icon=I); text(s, 'Frightening because they *fail*...', 'Some projects are frightening because they fail')
text(s, '...this one because it *worked*', 'This one was frightening because it worked')

# 7 ---------------- rocket
L = 'Nuclear Rocket'; I = ic('nerva_draw')
chapter('Nuclear rockets', 6, 'NERVA: Built for Mars')
s = scene('The same basic trick', label=L, icon=I); text(s, 'Same trick, this time for *Mars*', 'The same basic trick, but this time to reach Mars')
s = scene('A normal rocket burns', label=L, icon=I); side(s, 'A normal rocket *burns* its fuel', 'A normal rocket burns its fuel', icon='1f525')
s = scene('A nuclear rocket pushes', label=L, icon=I); mgi(s, mgn.nrocket(t0=0.2), 'Hydrogen through a *hot reactor*', 'A nuclear rocket pushes hydrogen through a hot reactor and the gas shoots out of the back at tremendous speed')
s = scene("America's program", label=L, icon=I); img(s, 'nerva_draw', "America's programme: *NERVA*", "America's program was called NERVA")
mgi(s, mgn.bars2([('Chemical rocket', 0.5, '1x', False), ('NERVA', 1.0, '~2x', True)]), 'Roughly *twice* as efficient', 'and it promised roughly twice the efficiency of a chemical rocket')
s = scene('In 1969, one test', label=L, icon=I); img(s, 'nerva_rail', '1969: tested in *Nevada*', 'In 1969, one test engine')
mgi(s, mg.counter(28, 'starts'), '', 'was started about 28 times in Nevada')
s = scene('The results were', label=L, icon=I); img(s, 'nerva_nozzle', 'Promising for *Mars*', 'The results were promising for future missions to Mars')
s = scene('But America had', label=L, icon=I); text(s, 'Moon race won, *budgets shrinking*', 'But America had already won the race to the moon and budgets were shrinking')
s = scene('In 1973, NERVA', label=L, icon=I); mgi(s, mg.timeline([('1969', '28 starts'), ('1973', 'cancelled')]), '*Never flew*', 'In 1973, NERVA was canceled before it ever flew')
s = scene('The engine was showing', label=L, icon=I); img(s, 'nerva_kiwi', 'The engine *was working*', 'The engine was showing what it could do')
side(s, 'The *money* ran out first', 'The money ran out first', icon='1f4b8')

# 8 ---------------- satellite
L = 'Nuclear Satellite'; I = ic('kosmos')
chapter('Nuclear satellite', 7, 'Kosmos 954 Falls')
s = scene('NERVA never left', label=L, icon=I); img(s, 'nerva_rail', 'NERVA never *left the ground*', 'NERVA never left the ground')
side(s, 'Other reactors *did* reach space', 'but other reactors did reach space', icon='1f680')
s = scene('And one of them', label=L, icon=I); text(s, 'And one *came back*', 'And one of them came back')
s = scene('Cosmos 954', label=L, icon=I); img(s, 'kosmos', 'Soviet spy satellite *Kosmos 954*', 'Cosmos 954 was a Soviet spy satellite', note=('Illustration', None))
s = scene('To power it', label=L, icon=I); mgi(s, mg.counter(50, 'of highly enriched uranium', suffix=' kg'), 'A small *reactor* on board', 'To power it, engineers gave it a small reactor with around 50 kilograms of highly enriched uranium')
s = scene('On January 24th', label=L, icon=I); mgi(s, mgn.fall(t0=0.3, dur=2.6), '24 January 1978: it *fell*', 'On January 24th, 1978, it fell out of orbit and broke apart over northern Canada')
s = scene('scattering radioactive', label=L, icon=I); img(s, 'pole_ice', 'Debris across the *frozen wilderness*', 'scattering radioactive debris across the frozen wilderness')
s = scene('Four days later', label=L, icon=I); side(s, 'A radio call from a *remote cabin*', 'Four days later, a radio message came in from a remote cabin', icon='1f4fb' if os.path.exists(f'{J}/emo_user/1f4fb.png') else '1f4ac')
s = scene('Six men staying', label=L, icon=I); text(s, 'Twisted metal in a *frozen river*', 'Six men staying there had found twisted metal sticking out of a frozen river')
s = scene('It was part of', label=L, icon=I); img(s, 'kosmos', 'Part of the *satellite*', 'It was part of the satellite')
s = scene('The search covered', label=L, icon=I); text(s, 'A search area almost the *size of England*', 'The search covered an area almost the size of England')
s = scene('Yet, according', label=L, icon=I); mgi(s, mg.counter(0.1, 'of the material recovered', fmt='{:.1f}', suffix='%'), 'According to *Canadian authorities*', "Yet, according to Canadian authorities, only about one-tenth of 1% of the satellite's material was recovered")
s = scene('Then Canada did', label=L, icon=I); text(s, 'Then Canada did something *unusual*', 'Then Canada did something unusual')
s = scene('It sent the Soviet', label=L, icon=I); mgi(s, mgn.bars2([('Canada billed', 1.0, 'C$6M+', False), ('Soviets paid', 0.5, 'C$3M', True)], gap=3.0), 'It sent the Soviets *a bill*', 'It sent the Soviet Union a bill for just over 6 million Canadian dollars')
side(s, 'No *legal responsibility* admitted', 'The Soviets eventually paid 3 million, about half, and never admitted legal responsibility', icon='1f6ab')
s = scene('It may be the strangest', label=L, icon=I); text(s, 'The strangest *invoice* of the Cold War', 'It may be the strangest invoice of the Cold War')

# 9 ---------------- pacemaker
L = 'Nuclear Pacemaker'; I = ic('pace_hand')
chapter('Nuclear pacemaker', 8, 'A Nuclear Heartbeat')
s = scene('This one was placed', label=L, icon=I); img(s, 'xray', 'Inside a *human chest*', 'This one was placed inside a human chest')
s = scene('In the 1960s, pacemaker', label=L, icon=I); mgi(s, mgn.bars2([('1960s battery', 2 / 34, '~2 years', False), ('Plutonium', 1.0, '34 years', True)], gap=30), 'Batteries lasted about *two years*', 'In the 1960s, pacemaker batteries lasted only around two years')
side(s, 'Then *surgery* again', 'Then patients needed surgery to replace them', icon='1f6ab')
s = scene('The solution sounds', label=L, icon=I); text(s, 'The solution sounds *insane*', 'The solution sounds insane')
s = scene('Use plutonium', label=L, icon=I); img(s, 'pu_glow', 'Use *plutonium*', 'Use plutonium')
s = scene('But this was not', label=L, icon=I); text(s, 'Not a reactor. *No chain reaction*.', 'But this was not a reactor. Nothing was being split and there was no chain reaction')
s = scene('Plutonium gives off', label=L, icon=I); mgi(s, mgn.decay(t0=0.3), 'Heat → *electricity*', 'Plutonium gives off heat naturally as it decays. The pacemaker simply turned that heat into electricity')
s = scene('The first one was', label=L, icon=I); img(s, 'pace_hand', 'First implant: *Paris, 1970*', 'The first one was implanted in Paris in 1970 in a 58-year-old woman')
s = scene('Another, fitted', label=L, icon=I); mgi(s, mgn.bars2([('1960s battery', 2 / 34, '~2 years', False), ('Plutonium', 1.0, '34 years', True)], gap=0.4, t0=GO), 'Reportedly still working *34 years* later', 'Another, fitted in 1973, was reportedly still working 34 years later')
s = scene('Then long-lasting', label=L, icon=I); side(s, '*Lithium* batteries took over', 'Then long-lasting lithium batteries arrived, and they were far less complicated', icon='1f50b' if os.path.exists(f'{J}/emo_user/1f50b.png') else None)
s = scene('But for some patients', label=L, icon=I); text(s, "Not a weapon. *A heartbeat*.", "But for some patients, nuclear power wasn't a weapon. It was a heartbeat")

# 10 ---------------- Voyager 1
L = 'Voyager 1'; I = ic('voy_art')
chapter('Voyager 1', 9, 'Still Calling Home')
s = scene('Powered by that same', label=L, icon=I); img(s, 'voy_art', 'The *farthest* thing humans have built', 'Powered by that same quiet heat, and farther away than anything else humans have ever built')
s = scene('It left Earth', label=L, icon=I); img(s, 'voy_launch', 'Launched *1977*', 'It left Earth in 1977')
img(s, 'voy_montage', 'Bound for *Jupiter and Saturn*', 'bound for Jupiter and Saturn')
s = scene('Sunlight out there', label=L, icon=I); img(s, 'voy_test', 'Sunlight too weak: *plutonium generators*', 'Sunlight out there was too weak for its needs, so it carried plutonium generators')
s = scene('Not a reactor', label=L, icon=I); text(s, 'Just decaying metal, *giving off heat*', 'Not a reactor. Just decaying metal, slowly giving off heat')
s = scene('It finished its mission', label=L, icon=I); img(s, 'voy_saturn', 'Mission done, *kept going*', 'It finished its mission and kept going')
img(s, 'voy_art', 'Into the space *between the stars*', 'Pass the planets and into the space between the stars')
s = scene('In November 2026', label=L, icon=I); mgi(s, mgn.lightday(t0=0.6, dur=2.6, back=False), 'First to reach *one light-day*', 'In November 2026, it became the first spacecraft to reach one light day from Earth', note=('November 2026', None))
s = scene('Send it a message', label=L, icon=I); mgi(s, mgn.lightday(t0=0.2, dur=2.6, back=True), 'A day there, *a day back*', 'Send it a message at the speed of light, and it takes a full day to arrive. Then you wait another day for the reply')
s = scene('But just days before', label=L, icon=I); text(s, 'Days before: its data went *silent*', 'But just days before that milestone, its data went silent')
s = scene('Only an empty signal', label=L, icon=I); img(s, 'pale_dot', 'Only an *empty signal*', 'Only an empty signal came back')
s = scene('Engineers searched', label=L, icon=I); mgi(s, mg.timeline([('1981', 'old clue'), ('2026', 'the fix')]), 'A clue from *old records*', 'Engineers searched through old records and found a clue from a similar problem in 1981')
s = scene('They corrected', label=L, icon=I); text(s, 'Fixed from *a light-day away*', 'They corrected the settings from a light day away')
s = scene('And in December', label=L, icon=I); img(s, 'voy_art', 'December: *science data returned*', 'And in December, the science data returned')
s = scene('Its power is still', label=L, icon=I); text(s, 'Its power fades *every year*', 'Its power is still fading a little more every year')
s = scene('One day it really', label=L, icon=I); text(s, 'One day it *will* go silent', 'One day it really will go silent')
s = scene("But it won't stop", label=L, icon=I); img(s, 'voy_art', "But it *won't stop*", "But it won't stop. It will keep drifting through the dark long after all of us are gone")

# ---------------- ending
L0 = 'Ten Machines'
SC.append(Scene(peek('Ten machines')[0] - LEAD, 'hub', idx=None)); sp('Ten machines')
s = scene('One could have ended', label=L0); img(s, 'slam', 'One could have *ended cities*', 'One could have ended cities')
img(s, 'pace_hand', 'One kept a *heart beating*', 'One kept a heart beating')
SC.append(Scene(peek('and one is still')[0] - LEAD, 'hub', idx=9, fade=True)); sp('and one is still calling home from a light day away')
s = scene('They all began', label=L0); text(s, 'They all began with the *same idea*', 'They all began with the same idea')
s = scene('Enormous energy', label=L0); img(s, 'pu_glow', 'Enormous energy, *very small*', 'Enormous energy hidden inside something very small')
s = scene('The only difference', label=L0); text(s, 'What we *asked it to do*', 'The only difference was what we asked it to do')
a = peek("So here's your choice")[0]; tb = peek('bomber')[0]; tc = peek('car')[0]; tp = peek('pacemaker')[0]
s = scene("So here's your choice", label=L0)
ch = mgn.choice3([(cutout('nb36_flight2', (900, 500)), 'Bomber'), (cutout('nucleon', (900, 500)), 'Car'), (cutout('pace_hand', (900, 500)), 'Pacemaker')], [tb - a, tc - a, tp - a])
s.add(kind='mg', fn=ch, cap='Which one would you *trust*?', span=sp('Which one would you trust'), t=a, box=SINGLE_BOX, note=None, circles=[])
END = C.w[-1][2] + 1.2
SC.append(Scene(END, 'content', label=None)); SC[-1].add(kind='text', cap='*Watch next*', span=(END + 0.2, END + 0.6), t=END + 0.2)
END += 10.0

tidy(SC, END - 10.0)
# mix caption styles across the video: one style per scene, never the same twice in a row
STYLES = ['type', 'flow', 'fade', 'type', 'fixed', 'flow', 'type', 'fade', 'flow', 'fixed']
_k = 0
for _s in SC:
    if not any(it.get('cap') for it in _s.items): continue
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
