"""Every Strange Aircraft Wing Explained: Style Pattern 2 + motion graphics."""
import sys, os, subprocess
sys.path.insert(0, '/tmp/claude-0/s/068610786061/scratchpad/wings')
from engine import Cues
from engine3 import *
import mg

C = Cues(f'{J}/words.json')
import engine3; engine3.SPOKEN[:] = [(w[0], w[1]) for w in C.w]
def sp(ph): return C.find(ph)
def peek(ph):
    p = C.p; r = C.find(ph); C.p = p; return r
SC = []
def scene(ph, kind='content', **kw):
    t0 = peek(ph)[0] if isinstance(ph, str) else ph
    if kw.get('label') and kw.get('icon') is None: kw['icon'] = I0
    s = Scene(max(t0 - LEAD, HOLD[0]), kind, **kw); SC.append(s); return s
def _note(note, a):
    return (note[0], a) if note and note[1] is None else note
def img(s, key, cap, span_ph, note=None, circles=()):
    a, b = sp(span_ph); s.add(kind='img', key=key, cap=cap, span=(a, b), t=a, note=_note(note, a), circles=list(circles)); return s
def mgi(s, fn, cap, span_ph, note=None):
    a, b = sp(span_ph); s.add(kind='mg', fn=fn, cap=cap, span=(a, b), t=a, note=_note(note, a), circles=[]); return s
def side(s, cap, span_ph, icon=None, point=False):
    a, b = sp(span_ph); s.add(kind='side', cap=cap, span=(a, b), t=a, icon=icon, point=point); return s
def text(s, cap, span_ph):
    a, b = sp(span_ph); s.add(kind='text', cap=cap, span=(a, b), t=a); return s
def hub_at(ph):
    SC.append(Scene(peek(ph)[0] - LEAD, 'hub', idx=None))

CROP.update({'ad1_museum2': (0.0, 0.0, 1.0, 0.95)})
HUB = hub_canvas([('b777', 'Swept'), ('conc_flight', 'Delta'), ('carrier_fold', 'Folding'), ('f14_spread', 'Swing'),
                  ('b2_below', 'Flying Wing'), ('x29_flight', 'Forward-Swept'), ('ring_real', 'Ring'), ('ad1_sdasm', 'Oblique')])
def prev_end(t):
    e = 0
    for (_, a, b, _) in C.w:
        if b <= t - 0.05: e = b
    return e
HOLD = [0.0]   # content may not start before the zoomed tile has held for 3 s
def chapter(ph, idx, **kw):
    s0, e0 = peek(ph)
    SC.append(Scene(max(prev_end(s0) + 0.15, s0 - 1.4), 'hub', idx=None))
    z = s0 - 0.35; SC.append(Scene(z, 'hub', idx=idx, tag=kw.get('tag')))
    HOLD[0] = z + ZOOM_T + 3.0
def ic(k): return cutout(k, ICON_BOX)
I0 = ic('ad1_sdasm')
STILL = 99   # an animation start time that never arrives = static first pose
DONE = -9    # already finished = static final pose

# ---------------- hook ----------------
L0 = 'Strange Wings'
s = scene("This plane isn't broken", label=L0); mgi(s, mg.oblique(t0=0.6, dur=2.6, a1=45), "This plane *isn't broken*", "This plane isn't broken")
img(s, 'ad1_sdasm', 'NASA turned the wing *on purpose*', 'NASA turned its wings sideways on purpose')
s = scene("It's not the only strange", label=L0); text(s, 'Not the *only* strange one', "It's not the only strange one")
s = scene('one jet wore its wings', label=L0); mgi(s, mg.forward(t0=0.2), 'Wings on *backwards*', 'one jet wore its wings backwards')
img(s, 'f14_below', 'Changed shape *mid-air*', 'one changed shape in midair')
s = scene('and one had no normal', label=L0); mgi(s, mg.ring(phase='stand'), 'Just a giant *ring*', 'and one had no normal wings at all, just a giant ring')
hub_at('These are the eight strangest'); sp('These are the eight strangest wing shapes')
s = scene('and the reason each', label=L0); text(s, 'And *why* each one exists', 'and the reason each one exists')
s = scene("We'll start with one", label=L0); img(s, 'b777', "One you've *flown on*", "We'll start with one you've probably flown on")
img(s, 'ad1_museum2', 'One that looks *impossible*', 'and finish with one that looks impossible')

# ---------------- 1. swept ----------------
L = 'Swept Wing'; I = ic('b777')
chapter('Swept Wing', 0, label=L, cut='b777', tag='The Shape We Stopped Noticing'); sp('Swept Wing')
s = scene('Look at almost any', label=L, icon=I); img(s, 'b777', 'Airliner wings *lean back*', "Look at almost any airliner, its wings don't stick straight out, they lean back")
s = scene('Early aircraft had', label=L, icon=I); mgi(s, mg.swept(t0=STILL, label=False), 'Early planes: *straight* wings', 'Early aircraft had mostly straight wings')
side(s, 'Great at *low speed*', 'and at low speed they worked beautifully', icon='2708')
s = scene('But near the speed', label=L, icon=I); side(s, 'Near the speed of sound: *shock waves*', 'But near the speed of sound, air flowing over the wing forms shock waves', icon='1f4a5')
side(s, '*Drag* shoots up', 'Drag chutes up, and the plane has to fight for every extra bit of speed', icon='1f4c9')
s = scene('In 1935', label=L, icon=I); mgi(s, mg.counter(1935, 'Adolf Busemann', v0=1935, fmt='{:.0f}'), '', 'In 1935, German engineer Adolf Buzemann')
mgi(s, mg.swept(t0=0.3), 'Solution: *angle the wing*', 'presented a solution. Angle the wing')
s = scene('The air then behaves', label=L, icon=I); mgi(s, mg.swept(t0=DONE), 'Delays the *trouble*', 'The air then behaves as if the wing is meeting it more slowly, which delays the trouble')
s = scene('Few people paid', label=L, icon=I); text(s, 'Few people *paid attention*', 'Few people paid attention')
s = scene('Then in 1945', label=L, icon=I); side(s, '1945: piles of German *swept-wing data*', 'Then in 1945, American experts entered a German research center and found piles of swept wing data', icon='1f4c4' if os.path.exists(f'{J}/emo_user/1f4c4.png') else '1f3db')
s = scene("Boeing's George", label=L, icon=I); img(s, 'b47_jato', "Boeing's new bomber: *B-47*", "Boeing's George Scherer quickly wrote home, and Boeing's new jet bomber, the B-47")
img(s, 'b47_color', 'Got *swept* wings', 'got swept wings')
s = scene('That basic shape', label=L, icon=I); img(s, 'b777', 'Still on airliners *today*', 'That basic shape is still on airliners today')
s = scene('The strangest wing of its time', label=L, icon=I); text(s, 'Strangest wing → *most normal* wing', 'The strangest wing of its time became the most normal wing in the world')

# ---------------- 2. delta ----------------
L = 'Delta Wing'; I = ic('conc_flight')
chapter('Delta Wing', 1, label=L, cut='conc_flight', tag="Concorde's Triangle"); sp('Delta Wing')
s = scene('But what if you sweep', label=L, icon=I); mgi(s, mg.delta(), 'Sweep it into a *triangle*', 'But what if you sweep the wing so far back that it becomes a triangle')
s = scene('You get the delta', label=L, icon=I); img(s, 'conc_below', 'The *delta wing*', 'You get the delta wing')
img(s, 'conc_flight', 'Finest example: *Concorde*', 'and its most beautiful example is Concorde')
s = scene('A slim triangle', label=L, icon=I); img(s, 'conc_flight', 'Excellent at *supersonic* speed', 'A slim triangle is excellent at supersonic speed')
side(s, 'Strong, with room for *fuel*', "It's also strong with plenty of room for fuel", icon='26fd')
s = scene('The problem is flying', label=L, icon=I); text(s, 'The problem: flying *slowly*', 'The problem is flying slowly')
s = scene('Concorde had no ordinary', label=L, icon=I); img(s, 'conc_wing', '*No* ordinary landing flaps', 'Concorde had no ordinary landing flaps')
s = scene('Instead, it raised', label=L, icon=I); img(s, 'conc_landing', 'Nose raised *high*', 'Instead, it raised its nose high')
mgi(s, mg.delta(vortex_at=0.3), 'Two *spirals* of air', 'and the wing created two powerful spirals of air above it')
s = scene('Those spirals pulled', label=L, icon=I); mgi(s, mg.delta(vortex_at=DONE), 'Spirals pull it *upward*', 'Those spirals pulled the aircraft upward')
s = scene('But with the nose', label=L, icon=I); img(s, 'conc_landing', "Pilots *couldn't see* the runway", "But with the nose that high, the pilots couldn't see the runway properly")
s = scene('So engineers made', label=L, icon=I); img(s, 'conc_nose', 'So the nose *bends down*', 'So engineers made the nose bend down')
s = scene('That famous drooping', label=L, icon=I); img(s, 'conc_ground', "Not for *style*", "That famous drooping nose wasn't there for style")
side(s, 'The *wing* made it necessary', 'The wing made it necessary', point=True)

# ---------------- 3. folding ----------------
L = 'Folding Wing'; I = ic('c2_fold_clean')
chapter('Folding Wing', 2, label=L, cut='c2_fold_clean', tag='Built to Live on a Ship'); sp('Folding Wing')
s = scene('Concorde needed a long', label=L, icon=I); img(s, 'conc_landing', 'Concorde: a *long runway*', 'Concorde needed a long runway')
img(s, 'carrier_fold', 'Next: lives on a *ship*', 'Our next wing has to live on a ship')
s = scene('The folding wing solves', label=L, icon=I); img(s, 'e2_fold', 'Carriers are *crowded*', 'The folding wing solves a simple problem. Aircraft carriers are crowded')
mgi(s, mg.fold(), 'Fold them: *more planes*', 'Fold the wings, and you can fit more planes on board')
s = scene('The danger is just', label=L, icon=I); mgi(s, mg.fold(t0=0.6, reverse=True), 'Someone must *unfold* them', 'The danger is just as simple. Someone has to remember to unfold them')
s = scene('In August 1960', label=L, icon=I); img(s, 'f8_catapult', 'F-8 *Crusader* from Naples', 'In August 1960, a U.S. Navy pilot took off from Naples in an F-8 Crusader', note=('August 1960', None))
s = scene('The controls felt', label=L, icon=I); img(s, 'f8_412', 'Controls felt *strange*', 'The controls felt strange')
side(s, 'Wings still *folded*!', 'Then he realized why. The outer parts of his wings were still folded up', icon='1f635')
s = scene('Most people would', label=L, icon=I); text(s, 'Should have *fallen out of the sky*', 'Most people would expect that jet to fall out of the sky')
s = scene('But he climbed', label=L, icon=I); mgi(s, mg.counter(5000, 'feet'), 'Climbed, dumped fuel, *landed safely*', 'But he climbed to around 5,000 feet, dumped fuel, turned back, and landed safely')
s = scene("And he wasn't", label=L, icon=I); img(s, 'f8_sdasm', '*Several* Crusaders did it', "And he wasn't the only one. Several Crusaders are recorded as having flown with their wings folded")
s = scene('It was a brilliant way', label=L, icon=I); img(s, 'carrier_fold', 'Brilliant for *saving space*', 'It was a brilliant way to save space')
side(s, 'Terrible to *forget*', 'and a terrible thing to forget', icon='1f6ab')

# ---------------- 4. swing ----------------
L = 'Swing Wing'; I = ic('f14_above')
chapter('Swing Wing', 3, label=L, cut='f14_above', tag='Two Aircraft in One'); sp('Swing Wing')
s = scene('That jet changed shape', label=L, icon=I); img(s, 'f8_412', 'Changed shape by *accident*', 'That jet changed shape by accident')
img(s, 'f14_below', 'This one: *on purpose*', 'This one did it on purpose')
s = scene('The Swing Wing tries', label=L, icon=I); text(s, "Aviation's *oldest argument*", "The Swing Wing tries to solve aviation's oldest argument")
s = scene('Straight wings are better', label=L, icon=I); mgi(s, mg.swept(t0=STILL, label=False), 'Straight: *slow flight*', 'Straight wings are better for slow flight')
mgi(s, mg.swept(t0=0.2), 'Swept: *high speed*', 'Swept wings are better for high speed')
s = scene('so why not', label=L, icon=I); text(s, 'Why not *both*?', 'so why not of both')
s = scene('The F-14 Tomcat', label=L, icon=I); img(s, 'f14_spread', 'Wings *spread* for landing', 'The F-14 Tomcat could spread its wings wide for landing on a carrier')
mgi(s, mg.swing(t0=0.1), '*Swept back* for speed', 'then pull them back to race past the speed of sound')
s = scene('A computer moved', label=L, icon=I); img(s, 'f14_above', 'A *computer* chose the angle', "A computer moved them automatically, using the jet's speed and altitude to choose the angle")
s = scene('It looked incredible', label=L, icon=I); img(s, 'f14_launch', 'Looked *incredible*', 'It looked incredible')
side(s, 'Heavy pivots & *maintenance*', 'but those moving wings needed huge pivots, heavy machinery, and a lot of maintenance', icon='1f6e0')
s = scene('Over time, better', label=L, icon=I); text(s, 'Simpler answers: better *engines, wings & computers*', 'Over time, better engines, smarter wing designs, and computer controls gave engineers simpler answers')
s = scene('New fighters stopped', label=L, icon=I); img(s, 'f14d', 'New fighters *dropped* swing wings', 'New fighters stopped using Swing Wings')
s = scene('The Tomcat could become', label=L, icon=I); mgi(s, mg.swing(t0=0.2, dur=2.0), '*Two* aircraft in one', 'The Tomcat could become two different aircraft')
side(s, 'Carrying the machinery for *both*', 'The price was carrying the machinery for both', icon='1f4b8')
s = scene('If you like strange', label=L0); side(s, '*Subscribe*', 'If you like strange machines with a real reason behind them, subscribe', icon='1f514')
side(s, 'From here, wings *stop making sense*', 'Because from here, the wings stopped making sense', icon='1f914')

# ---------------- 5. flying wing ----------------
L = 'Flying Wing'; I = ic('b2_below')
chapter('Flying Wing', 4, label=L, cut='b2_below', tag='Forty Years Early'); sp('Flying Wing')
s = scene('What if you removed', label=L, icon=I); mgi(s, mg.flying(t0=0.8, dur=2.0), 'Keep *only the wing*', 'What if you removed the body, removed the tail, and kept only the wing')
s = scene('That was the dream', label=L, icon=I); img(s, 'jack_northrop', 'The dream of *Jack Northrop*', 'That was the dream of Jack Northrop')
side(s, 'Body & tail: drag, *little lift*', "A normal plane's body and tail create drag, but usually very little lift", icon='1f4c9')
s = scene('so he wanted', label=L, icon=I); mgi(s, mg.flying(t0=DONE), 'Almost *entirely wing*', 'so he wanted an aircraft that was almost entirely wing')
s = scene('In the 1940s', label=L, icon=I); img(s, 'yb49_flight', 'Northrop *YB-49* jet bomber', 'In the 1940s, his company built the YB-49, a jet-powered flying wing bomber', note=('1940s', None))
s = scene('It looked like it had', label=L, icon=I); img(s, 'yb49_takeoff', 'From *the future*', 'It looked like it had arrived from the future')
s = scene('But it was difficult', label=L, icon=I); img(s, 'yb49_flight2', 'Hard to keep *steady*', 'But it was difficult to keep steady')
side(s, 'A fatal crash, then *cancelled*', 'one crashed and killed its crew and the program was cancelled', icon='1f6ab')
s = scene("Northrop's dream", label=L, icon=I); text(s, 'The dream seemed *finished*', "Northrop's dream seemed finished")
s = scene('Then came stealth', label=L, icon=I); text(s, 'Then came *stealth*', 'Then came stealth')
s = scene('With no tall', label=L, icon=I); img(s, 'b2_below', 'No tall tail to *reflect radar*', 'With no tall tail to reflect radar, the flying wing suddenly made perfect sense')
side(s, '*Computers* keep it steady', 'and computers could now keep it steady')
s = scene('The result was', label=L, icon=I); img(s, 'b2_sunset', 'The *B-2 Spirit*', 'The result was the B-2 Spirit')
s = scene('Its wingspan', label=L, icon=I); mgi(s, mg.counter(172, 'feet wingspan'), '', 'Its wingspan is 172 feet')
img(s, 'yb49_flight', 'Same as the *YB-49*', 'the same as the YB-49')
s = scene('Near the end', label=L, icon=I); img(s, 'jack_northrop', 'Reportedly shown the *secret bomber*', 'Near the end of his life, Jack Northrop was reportedly shown a model of the secret new bomber')
s = scene("His idea wasn't", label=L, icon=I); mgi(s, mg.timeline([('1947', 'YB-49'), ('1989', 'B-2')]), '*40 years* early', "His idea wasn't wrong, it was 40 years early")

# ---------------- 6. forward-swept ----------------
L = 'Forward-Swept Wing'; I = ic('x29_flight')
chapter('Forward Swept Wing', 5, label=L, cut='x29_flight', tag='Wings on Backwards'); sp('Forward Swept Wing')
s = scene('The flying wing removed', label=L, icon=I); img(s, 'b2_below', 'Removed *almost everything*', 'The flying wing removed almost everything')
mgi(s, mg.forward(t0=0.3), 'Kept everything, *backwards*', 'This next plane kept everything, but seemed to put it on backwards')
s = scene('The Grumman X-29', label=L, icon=I); img(s, 'x29_flight', 'Grumman *X-29*', 'The Grumman X-29 first flew in December 1984', note=('December 1984', None))
img(s, 'x29_below', 'Wings point *forward*', 'Its wings pointed forward')
s = scene('There was a good reason', label=L, icon=I); mgi(s, mg.flow(False), 'Normal: air drifts *out*', 'There was a good reason. On a normal swept wing, air drifts out towards the tips and the tips can lose lift first')
mgi(s, mg.flow(True), 'Forward: air drifts *in*', 'On a forward-swept wing, air drifts inward instead')
s = scene('That helps the pilot', label=L, icon=I); img(s, 'x29_flight', 'Control at *steep angles*', 'That helps the pilot keep control at steep angles')
s = scene('But there was a frightening', label=L, icon=I); text(s, 'A *frightening* problem', 'But there was a frightening problem')
s = scene('As speed increased', label=L, icon=I); side(s, 'Air *twists* the wings up', 'As speed increased, the air tried to twist the wings upward', icon='1f4a8')
side(s, 'More twist, more lift, *more twist*', 'More twist meant more lift and more lift meant more twist', icon='1f525')
s = scene('until an ordinary wing', label=L, icon=I); side(s, 'Could *tear itself apart*', 'until an ordinary wing could tear itself apart', icon='1f4a5')
s = scene('So engineers used', label=L, icon=I); img(s, 'x29_museum', 'Layers of *carbon fibre*', 'So engineers used layers of carbon fiber arranged to resist that twist')
s = scene('The aircraft was also', label=L, icon=I); img(s, 'x29_below', 'Naturally *unstable*', 'The aircraft was also naturally unstable')
side(s, '*Computers* corrected it constantly', 'Computers had to correct it constantly just to keep it flying')
s = scene('The X-29 worked', label=L, icon=I); img(s, 'x29_flight', 'First forward-swept jet *supersonic* in level flight', 'The X-29 worked. It even became the first forward-swept aircraft to break the sound barrier in level flight')
s = scene('But the benefits', label=L, icon=I); text(s, 'Benefits *not big enough*', "But the benefits weren't big enough to change fighter design")
s = scene('It proved that', label=L, icon=I); text(s, 'Backwards wings *could* work. We just didn\'t *need* them.', "It proved that backwards wings could work. It just didn't prove that we needed them")

# ---------------- 7. ring ----------------
L = 'Ring Wing'; I = ic('ring_real')
chapter('Ring Wing', 6, label=L, cut='ring_real', tag='A Wing With No Direction'); sp('Ring Wing')
s = scene("The X-29's wings", label=L, icon=I); img(s, 'x29_flight', 'Pointed the *wrong way*', "The X-29's wings pointed the wrong way")
mgi(s, mg.ring(phase='stand'), '*No direction* at all', "This aircraft's wing had no direction at all")
s = scene('It was the', label=L, icon=I); img(s, 'ring_real', 'SNECMA *Coléoptère*, France, 1950s', 'It was the SNEC Macaulay Optaire, built in France in the 1950s')
s = scene('Its wing was a complete', label=L, icon=I); mgi(s, mg.ring(phase='stand'), 'A ring, *like a barrel*', 'Its wing was a complete ring wrapped around the body like a barrel')
s = scene('The plan was extraordinary', label=L, icon=I); mgi(s, mg.ring(t0=1.0, phase='rise'), 'Take off *straight up*', 'The plan was extraordinary. It would stand on its tail, take off straight up like a rocket')
mgi(s, mg.ring(t0=0.2, phase='tilt'), 'Tilt over, *fly like a plane*', 'tilt over, and fly like a plane')
s = scene('No runway', label=L, icon=I); text(s, '*No runway* needed', 'No runway needed')
s = scene('In May 1959', label=L, icon=I); mgi(s, mg.ring(t0=1.5, phase='rise'), 'Rose, hovered, *landed*', 'In May 1959, it made its first free flight. It rose, it hovered, and it landed', note=('May 1959', None))
s = scene('Then came the hard', label=L, icon=I); text(s, 'Then came the *hard part*', 'Then came the hard part')
s = scene('On July 25', label=L, icon=I); mgi(s, mg.ring(t0=2.5, phase='tilt'), 'Tilting... then *spinning*', 'On July 25, on its ninth flight, pilot Auguste Morell began tilting towards normal flight. The aircraft started to spin and swing', note=('25 July 1959', None))
side(s, 'Too low to *judge his position*', "He was low, and he couldn't clearly judge his position", icon='1f635')
s = scene('He ejected', label=L, icon=I); text(s, 'Pilot *ejected* and survived', 'He ejected and survived with serious injuries')
s = scene('The only', label=L, icon=I); text(s, 'The only one: *destroyed*', 'The only Xaulay Optaire was destroyed, and the program ended with it')
s = scene('It learned how to stand', label=L, icon=I); mgi(s, mg.ring(t0=0.3, phase='rise'), 'Learned to *stand* & *hover*', 'It learned how to stand and how to hover')
side(s, 'Never became a *plane*', 'It never learned how to become a plane', icon='1f6ab')

# ---------------- 8. oblique ----------------
L = 'Oblique Wing'; I = ic('ad1_sdasm')
chapter('Oblique Wing', 7, label=L, cut='ad1_sdasm', tag='The Wing That Turns'); sp('Oblique Wing')
s = scene('And that brings us', label=L, icon=I); text(s, 'Back to *where we started*', 'And that brings us back to where we started')
s = scene('The NASA AD-1', label=L, icon=I); img(s, 'ad1_museum2', 'The *NASA AD-1*', 'The NASA AD-1')
s = scene('At takeoff', label=L, icon=I); mgi(s, mg.oblique(t0=STILL, label=False), 'One *straight* wing', 'At takeoff, it looks almost normal, one small jet with one straight wing')
s = scene('Then in flight', label=L, icon=I); mgi(s, mg.oblique(t0=0.4, dur=2.2), 'The *whole wing* turns', 'Then in flight, the entire wing turns. One side points forward, the other side points back')
s = scene('Remember the swing', label=L, icon=I); mgi(s, mg.swing(t0=STILL, label=False), 'Swing wing: *two* pivots', 'Remember the swing wing? It needed two heavy pivots')
mgi(s, mg.oblique(t0=DONE, a1=45, label=False), 'Oblique wing: *one* pivot', 'This needed only one right in the middle')
s = scene('The wing could sit', label=L, icon=I); mgi(s, mg.oblique(t0=0.8, dur=2.4), 'Straight for slow, *turned* for fast', 'The wing could sit straight for slow flight, then turn to cut drag at high speed')
s = scene('The idea came', label=L, icon=I); text(s, "The idea: NASA's *Robert T. Jones*", 'The idea came from NASA engineer Robert T. Jones')
s = scene('His studies suggested', label=L, icon=I); mgi(s, mg.bars([('Ordinary wings', 100, False), ('Oblique wing', 50, True)], t0=0.8), 'Supersonic airliner: *half the fuel*', 'His studies suggested that a supersonic airliner with this wing might use half as much fuel as one with ordinary wings')
s = scene('The AD-1 itself', label=L, icon=I); img(s, 'ad1_sdasm', 'Small, slow, *just a test*', 'The AD-1 itself was small and slow, built only to test the idea')
s = scene('It first flew in December', label=L, icon=I); img(s, 'ad1_museum', 'First flight: *December 1979*', 'It first flew in December 1979')
s = scene('Little by little', label=L, icon=I); mgi(s, mg.oblique(t0=0.5, dur=3.5), 'A full *60°*', 'Little by little, the team turned the wing further, until in April 1981, it reached a full 60 degrees', note=('April 1981', None))
s = scene('It worked but', label=L, icon=I); img(s, 'ad1_sdasm', 'Unpleasant at *extreme angles*', 'It worked but at extreme angles, it became unpleasant to fly')
s = scene('After 79 flights', label=L, icon=I); mgi(s, mg.counter(79, 'flights'), '*No* airliner ever used it', 'After 79 flights, the tests ended and no airliner ever used it')
s = scene("But here's the twist", label=L, icon=I); text(s, "But here's the *twist*", "But here's the twist")
s = scene('In 1945, Robert', label=L, icon=I); mgi(s, mg.swept(t0=0.4), '1945: Jones explained *swept wings*', 'In 1945, Robert T. Jones had worked out the advantage of swept wings on his own')
side(s, '*Without* the German research', 'without the German research')
s = scene('So the man behind', label=L, icon=I); img(s, 'ad1_sdasm', 'The *strangest* wing...', 'So the man behind the strangest wing on this list')
img(s, 'b777', '...explained the *most ordinary*', 'also helped explain the most ordinary one')

# ---------------- ending ----------------
hub_at('Eight wings'); sp('Eight wings, some changed aviation forever')
s = scene('But none of them', label=L0); text(s, 'Not strange *for the sake of it*', 'But none of them were strange for the sake of it')
s = scene('Everyone was a serious', label=L0); text(s, 'Serious answers to *difficult questions*', 'Everyone was a serious answer to a difficult question')
s = scene('And remember, the wing', label=L0); img(s, 'b777', 'Your airliner wing once looked *strange* too', 'And remember, the wing outside your airliner window once looked strange too')
s = scene('So which one', label=L0); side(s, 'Which would you be *brave enough* to fly?', 'So which one would you be brave enough to fly? Tell me in the comments', icon='1f4ac')
END = C.w[-1][2] + 1.0
SC.append(Scene(END, 'content', label=None)); SC[-1].add(kind='text', cap='*Watch next*', span=(END + 0.2, END + 0.6), t=END + 0.2)
END += 10.0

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
    if sc.kind == 'intro': return render_intro(sc, t)
    if sc.kind == 'hub': return render_hub(HUB, sc.kw['idx'], sc.t0, t, sc.kw.get('tag'))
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
