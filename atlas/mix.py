"""Original score + synthesised effects (no samples, nothing to license). usage: mix.py <work> [voice wav prefix]"""
import sys, wave, numpy as np, os
from scipy.signal import butter, sosfilt, fftconvolve
W = sys.argv[1]; SR = 48000; DUR = 180.0; N = int(SR*DUR); R = np.random.default_rng(5); tt = np.arange(N)/SR
bp = lambda x, lo, hi, o=2: sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
lp = lambda x, f, o=2: sosfilt(butter(o, f, fs=SR, output='sos'), x)
env = lambda pts: np.interp(tt, *zip(*pts))
n_ = lambda d: R.normal(0, 1, int(SR*d)); T = lambda d: np.arange(int(SR*d))/SR
# --- effects
def pinhit(): t = T(.5); return .9*np.sin(2*np.pi*(70*t+30*(1-np.exp(-t*40))/40))*np.exp(-t*16)+.5*bp(n_(.5), 1800, 5200)*np.exp(-t*140)+.25*np.sin(2*np.pi*410*t)*np.exp(-t*50)
def stampfx(): t = T(.8); return 1.2*np.sin(2*np.pi*(48*t+40*(1-np.exp(-t*30))/30))*np.exp(-t*9)+.8*lp(n_(.8), 900)*np.exp(-t*45)
def key(): t = T(.09); return (bp(n_(.09), 1600, 6500)*np.exp(-t*110)+.35*np.sin(2*np.pi*R.uniform(160, 230)*t)*np.exp(-t*70))*R.uniform(.7, 1)
def slide_(): t = T(.5); return bp(n_(.5), 500, 4200)*np.sin(np.pi*np.clip(t/.5, 0, 1))**2*.8
def flip(): t = T(.28); return bp(n_(.28), 1200, 8000)*np.sin(np.pi*t/.28)**1.2*.7
def pull(d): t = T(d); f = 150+130*t/d; ph = 2*np.pi*np.cumsum(f)/SR; return (bp(n_(d), 700, 2600)*.35+.16*np.sin(ph)*(1+.5*np.sin(2*np.pi*23*t)))*np.sin(np.pi*t/d)**.6
def boom(d=3.5): t = T(d); return 1.5*np.sin(2*np.pi*(34*t+46*(1-np.exp(-t*7))/7))*np.exp(-t*1.5)+.35*lp(n_(d), 220)*np.exp(-t*3)
def clang(): t = T(1.6); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f, a, k in ((212, .5, 4), (547, .4, 5), (903, .3, 7), (1481, .2, 9), (2230, .12, 12)))+.6*lp(n_(1.6), 1500)*np.exp(-t*50)
def bell(): t = T(1.2); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*6) for f, a in ((2093, .3), (3136, .16), (4410, .08)))
def heart(): t = T(.6); b = lambda o, a: a*np.sin(2*np.pi*(44*(t-o)+22*(1-np.exp(-np.clip(t-o, 0, 9)*25))/25))*np.exp(-np.clip(t-o, 0, 9)*17)*(t >= o); return b(0, 1.3)+b(.23, .9)
def wood(): t = T(.3); return (np.sin(2*np.pi*620*t)*.6+np.sin(2*np.pi*1130*t)*.3)*np.exp(-t*38)
def click(): t = T(.12); return bp(n_(.12), 900, 3500)*np.exp(-t*70)+.4*np.sin(2*np.pi*300*t)*np.exp(-t*60)
def rise(d): t = T(d); return bp(n_(d), 200, 1800)*(t/d)**2.4*.6
fx = np.zeros((N, 2)); 
def at(s, x, g=1., pan=0.):
    i = int(s*SR); x = x[:max(0, N-i)]; fx[i:i+len(x), 0] += x*g*(1-max(0, pan)); fx[i:i+len(x), 1] += x*g*(1+min(0, pan))
for t in (1.18, 25.18, 43.45, 45.35, 60.55, 72.45, 117.35, 146.55, 81.7, 82.85, 84.9, 21.18): at(t, pinhit(), .75, .2)
for t in (12.62, 67.12, 78.42): at(t, stampfx(), .8, .2)
at(110.12, stampfx(), .9)
def typ(a, n, cps=22, g=.17):
    for k in range(n):
        if R.random() < .82: at(a+k/cps, key(), g, -.35)
for a, s in ((1.2, 'CROWN POINT, INDIANA'), (9.3, 'THE WOODEN GUN'), (16.8, 'JOHN DILLINGER'), (25.9, 'SEPTEMBER 1924'), (33.6, '10 TO 20 YEARS'), (38.2, 'PAROLED: MAY 1933'), (41.8, 'LOCKED UP AGAIN: OHIO'), (48.0, 'LIMA JAIL, OCT 12'), (60.7, 'TUCSON, JANUARY 1934'), (66.9, 'ARRESTED JAN 25, 1934'), (72.7, 'BACK TO CROWN POINT'), (77.4, 'HAND-CARVED?'), (86.2, 'CARVED? SUPPLIED? REAL?'), (92.6, 'WHAT DO YOU THINK?'), (104.6, "THE SHERIFF'S FORD"), (116.2, 'APRIL 22, 1934'), (126.6, 'DILLINGER ESCAPES'), (130.8, 'JUNE 22, 1934'), (140.0, 'FACING DEPORTATION'), (145.0, 'REWARD: $5,000'), (152.4, 'BIOGRAPH THEATER, CHICAGO'), (165.5, 'PAID, THEN DEPORTED'), (168.8, 'THE WOMAN IN RED'), (171.1, 'THE WOMAN IN ORANGE?'), (175.6, 'JOHN DILLINGER, 1924-1934')): typ(a, len(s))
typ(131.2, 66, 17, .2); typ(160.9, 13, 11, .3)
for t in (2.6, 8.9, 16.5, 27.2, 33.2, 37.8, 47.6, 60.9, 64.8, 72.6, 77.0, 81.1, 82.2, 84.3, 102.7, 118.0, 122.8, 124.6, 130.3, 139.6, 151.6, 156.0, 165.2): at(t-.05, slide_(), .28, .25)
for t in (40.3, 40.75, 41.2, 41.65, 64.9): at(t, flip(), .4, .3)
for t, d in ((18.4, 2.5), (22.0, 1.9), (41.9, 1.4), (43.9, 1.3), (57.6, 2.6), (69.7, 2.5), (82.9, .8), (85.0, .8), (106.3, 3.2), (115.0, 2.1), (126.2, 2.1), (142.6, 1.0), (145.0, 1.2)): at(t, pull(d), .5)
at(27.6, bell(), .35, .3); at(27.85, bell(), .25, .3); at(34.85, clang(), .5, .2); at(9.6, wood(), .5, .2); at(9.95, wood(), .35, .2); at(17.0, boom(), .5); at(0.9, boom(3), .45); at(108.3, boom(), .95); at(106.8, rise(1.5), .5); at(145.4, click(), .5); at(145.62, click(), .4)
at(165.1, pinhit(), .4); at(178.9, pinhit(), .6)
e = T(5.6); en = (np.sin(2*np.pi*58*e+3*np.sin(2*np.pi*14.5*e))*.5+np.sin(2*np.pi*87*e+.6*n_(5.6).cumsum()/900)*.3+lp(n_(5.6), 260)*.8)*np.interp(e, [0, .5, 4, 5.6], [0, 1, .8, 0]); at(104.9, en, .42)
f = T(4.2); fire = lp(n_(4.2), 500)*.35*(1+.5*np.sin(2*np.pi*1.7*f)); cr = (R.random(len(f)) < 14/SR)*R.uniform(.5, 1.5, len(f)); fire += fftconvolve(cr, bp(n_(.02), 1500, 7000)*np.exp(-T(.02)*260))[:len(f)]*1.1; at(61.6, fire*np.interp(f, [0, .7, 3.4, 4.2], [0, 1, 1, 0]), .5)
w = T(13.2); wind = bp(n_(13.2), 180, 700)*(.6+.4*np.sin(2*np.pi*.21*w))*np.interp(w, [0, 1.5, 11, 13.2], [0, 1, 1, 0]); at(116.8, wind, .5)
for k in range(9): at(155.0+k*.62, heart(), .75*(1-.02*k))
for t in (159.25, 159.52, 159.86): at(t, boom(1.0), .42)          # three muffled low hits, not gunshot sounds
# --- score: slow D-minor drone, pads, pulse
hz = lambda m: 440*2**((m-69)/12)
def pad(m, det=.12, cut=900):
    o = np.zeros((N, 2))
    for ch in (0, 1):
        for k, d in enumerate((-det, 0, det)):
            ph = 2*np.pi*hz(m+d*(1 if ch else -1)*.5+d*.5)*tt+k*2+ch; o[:, ch] += np.sin(ph)+.38*np.sin(2*ph+.4)+.17*np.sin(3*ph)
    return np.stack([lp(o[:, c], cut) for c in (0, 1)], 1)/4
drone = (pad(26, .06, 300)*1.1+pad(38, .08, 420)*.5)*(1+.18*np.sin(2*np.pi*tt/9.3))[:, None]
mus = drone*.42*env([(0, 0), (.8, 1), (52.0, 1), (52.25, .06), (57, .12), (58.4, 1), (92, .8), (103, .8), (104, 1), (124.2, 1), (124.6, .1), (129.6, .15), (130.5, 1), (160.1, 1.1), (160.35, 0), (164.6, 0), (166, .9), (175, 1), (179.8, 0), (180, 0)])[:, None]
CH = [(0, (50, 53, 57)), (12.5, (50, 53, 58)), (25, (50, 55, 58)), (37, (48, 53, 57)), (47, (50, 53, 57)), (58.4, (46, 53, 58)), (70, (50, 53, 57)), (81, (45, 52, 57)), (92, (50, 53, 57)), (103, (46, 50, 58)), (115, (43, 50, 58)), (130, (50, 53, 57)), (139, (46, 53, 58)), (151, (45, 52, 55)), (165, (50, 53, 57)), (175, (50, 57, 62)), (180.1, ())]
pe = env([(0, 0), (3, .5), (46, .6), (51.8, .5), (52.1, 0), (57.5, .05), (60, .6), (92, .4), (103, .4), (106, .7), (124.2, .6), (124.5, 0), (129.8, .05), (132, .6), (151, .7), (160.1, .9), (160.3, 0), (164.6, 0), (167, .6), (176, .9), (179.6, 0), (180, 0)])
for (a, notes), (b, _) in zip(CH[:-1], CH[1:]):
    i, j = int(max(0, a-1)*SR), int(min(DUR, b+1)*SR); g = np.interp(tt[i:j], [a-1, a+1.2, b-1, b+1], [0 if a else 0, 1, 1, 0])*pe[i:j]
    for m in notes:
        for ch in (0, 1):
            x = sum(np.sin(2*np.pi*hz(m+12+d)*tt[i:j]+k+ch*1.3)+.25*np.sin(4*np.pi*hz(m+12+d)*tt[i:j]) for k, d in enumerate((-.07, .06))); mus[i:j, ch] += x*g*.028*(1+.3*np.sin(2*np.pi*tt[i:j]/(5+m % 3)+ch*2))
def pulse(a, b, bpm, g):
    st = 60/bpm/2; k = 0; s = a
    while s < b:
        t = T(.32); m = 38 if k % 8 not in (6, 7) else 41; x = (np.sin(2*np.pi*hz(m)*t)+.5*np.sin(4*np.pi*hz(m)*t)+.25*np.sin(6*np.pi*hz(m)*t))*np.exp(-t*13)*np.clip(t*300, 0, 1)*(1 if k % 4 == 0 else .6); i = int(s*SR); v = g*np.interp(s, [a, a+2, b-1, b], [.3, 1, 1, .5]); mus[i:i+len(x)] += (x*v)[:, None][:max(0, N-i)]; k += 1; s += st
pulse(18, 25, 92, .16); pulse(58.6, 69.6, 92, .13); pulse(72.6, 81, 84, .17); pulse(105, 115, 104, .19); pulse(117.4, 124, 92, .15); pulse(141, 151, 84, .13)
# --- small room for depth
ir = np.stack([R.normal(0, 1, int(SR*1.5))*np.exp(-T(1.5)*5.2) for _ in (0, 1)], 1); ir = np.stack([bp(ir[:, c], 200, 4500) for c in (0, 1)], 1); ir /= np.sqrt((ir**2).sum(0))
fx = fx+np.stack([fftconvolve(fx[:, c], ir[:, c])[:N] for c in (0, 1)], 1)*.22
# --- guide voice
vo = np.zeros(N); sys.path.insert(0, W+'/src'); from script import SC
from scipy.signal import resample_poly
for i, a, b, s in SC:
    p = f'{W}/out/g{i}.wav'
    if not s or not os.path.exists(p): continue
    q = wave.open(p); x = np.frombuffer(q.readframes(-1), np.int16)/32768; x = resample_poly(x, SR, q.getframerate()); k = int((a+.3)*SR); vo[k:k+len(x)] += x
vo = sosfilt(butter(2, 80, 'high', fs=SR, output='sos'), vo); vo *= .16/np.sqrt((vo[np.abs(vo) > .02]**2).mean())
e = np.sqrt(np.maximum(lp(vo**2, 3), 0)); duck = 1-.45*np.clip(e/.06, 0, 1)
def wr(n, x): 
    x = np.tanh(x*.9)/.9; w = wave.open(f'{W}/out/{n}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1)*32767).astype('<i2').tobytes())
bed = mus*.62+fx*.30
wr('mix_guide', mus*.62*duck[:, None]+fx*.30*(1-.25*(1-duck[:, None])/.45)+vo[:, None]); wr('mix_novoice', bed); print('ok', 20*np.log10(np.sqrt((bed**2).mean())), 20*np.log10(np.sqrt((vo[np.abs(vo) > .02]**2).mean())))
