"""Infamous Atlas: John Dillinger 3-minute test. One continuous camera over one dark map; the red string is his route.
usage: film.py <work> still t1 t2 ...   |   film.py <work> seg i n   |   film.py <work> events"""
import sys, os, json, math, subprocess, numpy as np, cv2, functools
from PIL import Image, ImageDraw, ImageFont
from pyproj import Transformer
W = sys.argv[1]; VW, VH, FPS, DUR = 1920, 1080, 30, 180.0
cv2.setNumThreads(1)
CRS = "+proj=lcc +lat_1=33 +lat_2=45 +lat_0=39 +lon_0=-96 +units=km +datum=WGS84"
T_ = Transformer.from_crs(4326, CRS, always_xy=True)
LEV = [('L0', -3000, -2100, 3000, 2100, 1.5), ('L1', 250, -250, 1350, 1000, 6.0), ('L2', 620, 230, 780, 350, 36.0)]
RAS = {}
for n, *_ in LEV: RAS[n] = (np.load(f'{W}/map/{n}.npy', mmap_mode='r'), np.load(f'{W}/map/{n}_half.npy', mmap_mode='r'))
BONE, RED = (232, 226, 212), (214, 26, 40)
BR, BRD, BRL = (31, 18, 193), (14, 8, 96), (88, 74, 236)
cl = lambda x, a=0., b=1.: a if x < a else b if x > b else x
ease = lambda x: (lambda x: x*x*x*(x*(6*x-15)+10))(cl(x))
out = lambda x: 1-(1-cl(x))**3
back = lambda x: (lambda x: 1+2.4*(x-1)**3+1.4*(x-1)**2)(cl(x))
ramp = lambda t, a, d: cl((t-a)/d)

# ---------- places ----------
PL = {k: T_.transform(*v) for k, v in dict(moores=(-86.374, 39.613), dayton=(-84.19, 39.76), lima=(-84.105, 40.74), tucson=(-110.966, 32.222), crown=(-87.365, 41.417),
      line=(-87.527, 41.36), illi=(-87.80, 41.33), chicago=(-87.65, 41.926), bohemia=(-89.88, 46.14), woods=(-90.6, 46.55), usa=(-97., 39.5), ind=(-86.3, 40.0), mid=(-87.2, 42.8), east=(-60, 47)).items()}
# time, place, width km, screen position of the place
CAM = [(0, 'ind', 760, .5, .5), (1.7, 'crown', 250, .34, .60), (8, 'crown', 225, .33, .60), (9.4, 'crown', 330, .2, .6), (16, 'crown', 360, .2, .62), (18.2, 'usa', 4300, .45, .47), (21.6, 'usa', 4150, .45, .47),
       (24.4, 'moores', 420, .27, .56), (33, 'moores', 380, .27, .56), (37, 'moores', 380, .27, .56), (40.8, 'moores', 520, .24, .60), (42.6, 'dayton', 540, .55, .62), (45.6, 'lima', 520, .62, .52), (48, 'lima', 330, .22, .55), (57.6, 'lima', 300, .22, .55),
       (60.4, 'tucson', 1500, .27, .60), (69.6, 'tucson', 1350, .27, .60), (72.4, 'crown', 420, .22, .62), (81, 'crown', 380, .2, .66), (92, 'crown', 360, .5, .66), (103, 'crown', 330, .5, .66), (105.3, 'line', 62, .52, .55), (112.5, 'line', 56, .50, .55),
       (115, 'line', 70, .5, .55), (117.4, 'bohemia', 640, .30, .44), (129.4, 'bohemia', 560, .30, .44), (132, 'mid', 1500, .36, .5), (138.6, 'mid', 1400, .36, .5), (141.2, 'chicago', 900, .34, .56), (150.6, 'chicago', 820, .34, .56), (153, 'chicago', 90, .3, .5), (165, 'chicago', 70, .3, .5),
       (166.2, 'chicago', 300, .30, .52), (172.6, 'chicago', 340, .30, .52), (176.2, 'usa', 4000, .5, .46), (180, 'usa', 3900, .5, .46)]
def cam(t):
    for a, b in zip(CAM[:-1], CAM[1:]):
        if a[0] <= t <= b[0]: break
    u = (t-a[0])/(b[0]-a[0]); u = ease(u) if (a[1] != b[1] or max(a[2], b[2])/min(a[2], b[2]) > 1.35) else u
    def cen(k): s = VW/k[2]; x, y = PL[k[1]]; return x+(VW/2-k[3]*VW)/s, y-(VH/2-k[4]*VH)/s
    (x0, y0), (x1, y1) = cen(a), cen(b); w0, w1 = a[2], b[2]; w = math.exp(math.log(w0)+(math.log(w1)-math.log(w0))*u)
    d = math.hypot(x1-x0, y1-y0)
    v = (w0-w)/(w0-w1) if abs(w0-w1) > .25*max(w0, w1) else u          # pan tied to scale so targets stay on their screen spot
    lift = 1.0
    if d > .9*max(w0, w1): lift = 1+(d*1.25/max(w0, w1)-1)*math.sin(math.pi*u)**2*.8; v = u
    return x0+(x1-x0)*v, y0+(y1-y0)*v, w*max(1, lift)
class Cam:
    def __init__(s, t): s.x, s.y, s.w = cam(t); s.s = VW/s.w
    def pt(s, p): return (p[0]-s.x)*s.s+VW/2, VH/2-(p[1]-s.y)*s.s

yy, xx = np.mgrid[0:VH, 0:VW].astype('float32'); VIG = (1-.50*np.clip(((xx-VW/2)/VW*1.45)**2+((yy-VH/2)/VH*1.35)**2, 0, 1))[..., None].astype('float32')
_r = np.random.default_rng(1); GR = [cv2.GaussianBlur(_r.normal(0, 4, (VH, VW)).astype('float32'), (0, 0), .8)[..., None] for _ in range(6)]
def ground(c):
    im = None
    for i, (n, x0, y0, x1, y1, r) in enumerate(LEV):
        k = [1, cl((c.s-1.5)/1.6), cl((c.s-9)/8)][i]
        if k <= 0: continue
        full, half = RAS[n]; q, rr = (half, r/2) if c.s < r*.55 else (full, r)
        # crop source then warp
        L, T = c.x-c.w/2, c.y+c.w*VH/VW/2; a = c.s/rr
        sx0, sy0 = int(max(0, (L-x0)*rr-4)), int(max(0, (y1-T)*rr-4)); sx1, sy1 = int(min(q.shape[1], (L+c.w-x0)*rr+4)), int(min(q.shape[0], (y1-T+c.w*VH/VW)*rr+4))
        if sx1-sx0 < 4 or sy1-sy0 < 4: continue
        M = np.float32([[a, 0, (sx0/rr+x0-L)*c.s], [0, a, (sy0/rr-(y1-T))*c.s]]); src = np.asarray(q[sy0:sy1, sx0:sx1])
        w = cv2.warpAffine(src, M, (VW, VH), flags=cv2.INTER_AREA if a < .7 else cv2.INTER_LINEAR, borderValue=(23, 18, 14))
        if im is None: im = w.astype('float32'); continue
        m = cv2.warpAffine(np.full(src.shape[:2], 255, 'uint8'), M, (VW, VH)); full_ = m.min() > 250
        m = m.astype('float32')/255 if full_ else cv2.GaussianBlur(cv2.erode(m, np.ones((61, 61), 'uint8')), (0, 0), 18).astype('float32')/255
        im += (w-im)*(m*k)[..., None]
    return im
# ---------- drawing ----------
@functools.lru_cache(None)
def spr(n): a = np.asarray(Image.open(f'{W}/spr/{n}.png').convert('RGBA')).astype('float32'); al = a[..., 3:]/255; return np.dstack([a[..., 2::-1]*al, al*255])
def put(f, s, cx, cy, sc=1., rot=0., al=1., sx=1., anchor=(.5, .5), light=1.):
    if al <= .003 or sc*abs(sx) < .01: return
    if isinstance(s, str): s = spr(s)
    h, w = s.shape[:2]; c, d = math.cos(math.radians(rot)), math.sin(math.radians(rot)); ax, ay = w*anchor[0], h*anchor[1]
    A = np.array([[c*sc*sx, -d*sc], [d*sc*sx, c*sc]]); P = (A@(np.array([[0, w, w, 0], [0, 0, h, h]])-[[ax], [ay]])).T+[cx, cy]
    x0, y0 = np.floor(P.min(0)).astype(int); x1, y1 = np.ceil(P.max(0)).astype(int); x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, VW), min(y1, VH)
    if x1 <= x0 or y1 <= y0: return
    if sc < .55: s = _half(s if not isinstance(s, str) else spr(s)); A = A*2; h2, w2 = s.shape[:2]; ax, ay = w2*anchor[0], h2*anchor[1]
    M = np.float32([[A[0, 0], A[0, 1], cx-x0-A[0, 0]*ax-A[0, 1]*ay], [A[1, 0], A[1, 1], cy-y0-A[1, 0]*ax-A[1, 1]*ay]])
    g = cv2.warpAffine(s, M, (x1-x0, y1-y0), flags=cv2.INTER_LINEAR); R = f[y0:y1, x0:x1]; R *= 1-g[..., 3:]*(al/255); R += g[..., :3]*(al*light)
_hc = {}
def _half(s):
    if id(s) not in _hc: _hc[id(s)] = (s, cv2.resize(s, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
    return _hc[id(s)][1]
FT = lambda z: ImageFont.truetype(f'{W}/assets/SpecialElite-Regular.ttf', z)
def to(im): a = np.asarray(im).astype('float32'); al = a[..., 3:]/255; return np.dstack([a[..., 2::-1]*al, al*255])
@functools.lru_cache(4096)
def txt(s, n, z, red='', strip=True, col=BONE, cur=False):
    f = FT(z); w = int(f.getlength(s))+int(z*1.1); h = int(z*1.75); im = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(im); vis = s[:n]; x0 = z*.55
    if strip: d.rectangle((0, 0, int(min(w, f.getlength(vis)+z*1.1)) if n < len(s) else w, h), fill=(9, 11, 13, 224)); d.rectangle((0, 0, 7, h), fill=(193, 18, 31, 255))
    i = 0
    while i < len(vis):
        j = i+1; r = bool(red) and s.find(red) <= i < s.find(red)+len(red); x = x0+f.getlength(s[:i])
        while j < len(vis) and (bool(red) and s.find(red) <= j < s.find(red)+len(red)) == r: j += 1
        if not strip: d.text((x+2, h*.55+3), vis[i:j], font=f, fill=(0, 0, 0, 210), anchor='lm', stroke_width=4, stroke_fill=(8, 10, 12, 190))
        d.text((x, h*.55), vis[i:j], font=f, fill=RED if r else col, anchor='lm'); i = j
    if cur: x = x0+f.getlength(vis)+4; d.rectangle((x, h*.24, x+z*.42, h*.78), fill=BONE)
    return to(im)
EV = []                                       # (time, sound) collected for the mix
def label(f, t, a, b, s, red='', x=110, y=965, z=66, cps=22, center=False):
    if a <= t < b:
        n = int((t-a)*cps)+1; typing = n < len(s); al = cl((b-t)/.25); sp = txt(s, min(n, len(s)), z, red, True, BONE, typing or (t-a < len(s)/cps+.9 and int(t*3) % 2 == 0 and False))
        put(f, sp, VW/2 if center else x, y, al=al, anchor=(.5 if center else 0, .5))
def tag(f, t, a, b, s, x, y, z=46, red=''):
    if a <= t < b: put(f, txt(s, min(len(s), int((t-a)*26)+1), z, red, False), x, y, al=cl((b-t)/.25), anchor=(0, .5))
def pin(f, c, p, t, a, s=1., b=1e9):
    if t < a or t > b: return
    u = ramp(t, a, .28); x, y = c.pt(p)
    if u >= 1:
        r = ramp(t, a+.28, .7)
        if r < 1: cv2.ellipse(f, (int(x*8), int(y*8)), (int((14+80*out(r))*8), int((7+40*out(r))*8)), 0, 0, 360, tuple(v*(1-r) + 40*r for v in BRL), 3, cv2.LINE_AA, 3)
    put(f, 'pin', x, y-(1-u)**2*420, s*(1+.5*(1-u)), al=cl(u*4)*cl((b-t)/.3), anchor=(.5, .83))
def rope(f, P, prog=1., th=5, al=1.):
    P = np.asarray(P, float); L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    if L[-1] < 1 or prog <= 0: return tuple(P[0])
    e = L[-1]*min(prog, 1); k = np.searchsorted(L, e); k = min(max(k, 1), len(P)-1); u = (e-L[k-1])/max(L[k]-L[k-1], 1e-6); tip = P[k-1]+(P[k]-P[k-1])*u; Q = np.vstack([P[:k], tip])
    Q = np.clip(Q, -30000, 30000); q = lambda o: [np.round((Q+o)*8).astype(np.int32)]
    if al >= .99:
        ov = f[...]; cv2.polylines(f, q((5, 8)), False, (8, 6, 5), th+1, cv2.LINE_AA, 3); cv2.polylines(f, q((0, 0)), False, BRD, th+2, cv2.LINE_AA, 3); cv2.polylines(f, q((0, 0)), False, (38, 26, 208), th, cv2.LINE_AA, 3); cv2.polylines(f, q((-1, -1)), False, BRL, 1, cv2.LINE_AA, 3)
    else:
        g = f.copy(); rope(g, P, prog, th); f += (g-f)*al
    return tuple(tip)
def arc(p, q, sag=.10, n=40):
    p, q = np.array(p, float), np.array(q, float); d = q-p; m = (p+q)/2+np.array([-d[1], d[0]])*sag; u = np.linspace(0, 1, n)[:, None]; return (1-u)**2*p+2*u*(1-u)*m+u*u*q
ROUTE = [('moores', 'dayton', 41.9, 43.3, .12), ('dayton', 'lima', 43.9, 45.2, .12), ('lima', 'tucson', 57.5, 60.2, -.10), ('tucson', 'crown', 69.6, 72.2, -.07), ('crown', 'illi', 106.3, 109.6, .05), ('illi', 'bohemia', 115.0, 117.1, .08), ('bohemia', 'woods', 126.2, 128.4, -.2), ('woods', 'chicago', 145.0, 146.4, -.16)]
def route(f, c, t):
    tip = None
    for a, b, t0, t1, sg in ROUTE:
        if t < t0: break
        tip = rope(f, arc(c.pt(PL[a]), c.pt(PL[b]), sg), ease(ramp(t, t0, t1-t0)), 5, 1 if a == 'crown' else 1-inout(t, 103.6, 116.2, .8)) if a == 'crown' or not 104.4 <= t <= 115.4 else tip
    return tip
def slide(t, a, b, frm, to_, d=.55, dout=.4, off=None):
    """position + alpha + settle rotation for an evidence card"""
    u = back(ramp(t, a, d)); x = frm[0]+(to_[0]-frm[0])*u; y = frm[1]+(to_[1]-frm[1])*u; v = ease(ramp(t, b-dout, dout)); ox, oy = off or (frm[0]-to_[0], frm[1]-to_[1])
    return x+ox*v*.9, y+oy*v*.9, 1-ramp(t, b-.12, .12), (1-cl(u))*9
def show(f, n, t, a, b, to_, frm=(2500, 560), sc=1., rot=0., drift=.012, off=None, **k):
    if a <= t < b: x, y, al, r = slide(t, a, b, frm, to_, off=off); put(f, n, x, y, sc*(1+drift*(t-a)/max(1, b-a)*2), rot+r, al, **k); return x, y
def stamp(f, n, t, a, b, x, y, rot=-7, sc=1.):
    if a <= t < b: u = ramp(t, a, .16); put(f, n, x, y, sc*(1+1.5*(1-u)**2), rot, u*cl((b-t)/.25))
def dim(f, k):
    if k > 0: f *= 1-k
def inout(t, a, b, d=.5): return ease(ramp(t, a, d))*(1-ease(ramp(t, b-d, d)))

def frame(t):
    c = Cam(t); f = ground(c)
    dk = max(.45*inout(t, 8.6, 16.2), .30*inout(t, 25.5, 37), .45*inout(t, 47.6, 58), .35*inout(t, 73, 81), .55*inout(t, 81, 103.2), .30*inout(t, 117.6, 129.6), .60*inout(t, 151.4, 165.4))
    dim(f, dk)
    f *= VIG
    C = c.pt
    # ---- 03 tease: the whole route shoots out, then rewinds
    if 18 <= t < 24.6:
        P = np.vstack([arc(C(PL[a]), C(PL[b]), sg) for a, b, _, _, sg in ROUTE]); u = ease(ramp(t, 18.4, 2.5)) if t < 22 else 1-ease(ramp(t, 22.0, 1.9)); rope(f, P, u, 5)
    if t > 41: route(f, c, t)
    ps = .8 if c.w > 2000 else 1.
    pin(f, c, PL['crown'], t, .9, 1.1, 24); pin(f, c, PL['chicago'], t, 20.9, 1.1, 24)
    for k, a in (('moores', 24.9), ('dayton', 43.2), ('lima', 45.1), ('tucson', 60.3), ('crown', 72.2), ('bohemia', 117.1), ('chicago', 146.3)):
        pin(f, c, PL[k], t, a, ps)
    def by(k, s, a, b, dx=34, dy=-40, **q): x, y = C(PL[k]); tag(f, t, a, b, s, x+dx, y+dy, **q)
    # ---- 01 Crown Point
    show(f, 'jail', t, 2.6, 8.7, (1340, 500), (1340, 1500), 1.18, 2)
    label(f, t, 1.2, 8.0, 'CROWN POINT, INDIANA', 'CROWN POINT')
    # ---- 02 wooden gun
    if 8.9 <= t < 16.3:
        x, y, al, r = slide(t, 8.9, 16.3, (2600, 480), (1090, 470)); turn = math.cos((t-9.6)*.95)*.5+.5 if t > 9.6 else 1.; put(f, 'gun', x, y, 1.08, -6+r+2.5*math.sin((t-8.9)*.8), al, sx=.62+.38*turn, light=.72+.42*turn)
    label(f, t, 9.3, 15.9, 'THE WOODEN GUN', z=58); stamp(f, 's_disputed', t, 12.5, 16.1, 1270, 770)
    # ---- 03 Dillinger
    show(f, 'suit', t, 16.5, 25.3, (1480, 560), (2500, 600), .98, 0)
    label(f, t, 16.8, 24.6, 'JOHN DILLINGER', 'DILLINGER', z=84)
    # ---- 04 Mooresville
    by('moores', 'MOORESVILLE', 27.6, 36.8, -190, 62)
    show(f, 'shop', t, 27.2, 33.5, (1330, 440), (1330, -500), 1.12, -2)
    show(f, 'mugcard', t, 33.2, 38.0, (1330, 470), (2600, 470), 1.06, 1.5)
    if 34.5 <= t < 38.0:
        u = back(ramp(t, 34.5, .6)); al = cl((38.0-t)/.3); g = spr('bars')
        for sgn in (-1, 1):
            h = g[230:890, :550] if sgn < 0 else g[230:890, 550:]; put(f, h, 1330+sgn*(275*1.06*.86+(1-u)*900), 452, 1.06*.86, 1.5, al*.98)
    label(f, t, 25.9, 33.2, 'SEPTEMBER 1924', '1924'); label(f, t, 33.6, 37.2, '10 TO 20 YEARS', '10 TO 20 YEARS')
    # ---- 05 parole and calendar
    M = ['MAY', 'JUNE', 'JULY', 'AUGUST', 'SEPTEMBER']; TT = [38.0, 40.3, 40.75, 41.2, 41.65]
    if 37.8 <= t < 47.3:
        x, y, al, r = slide(t, 37.8, 47.3, (1560, -500), (1560, 400)); i = max(0, sum(t >= q for q in TT)-1); put(f, 'cal_'+M[i], x, y, 1.02, 2+r, al)
        if i and t-TT[i] < .4: u = ramp(t, TT[i], .4); put(f, 'cal_'+M[i-1], x+60*u, y-330*(1-math.cos(u*1.5)), 1.02, 2-24*u, 1-u*u, anchor=(.5, .5))
    label(f, t, 38.2, 41.6, 'PAROLED: MAY 1933', 'MAY 1933'); label(f, t, 41.8, 46.8, 'LOCKED UP AGAIN: OHIO', 'OHIO'); by('dayton', 'DAYTON', 43.4, 47.4, 34, 10); by('lima', 'LIMA', 45.3, 57.4, -170)
    # ---- 06 Lima
    if 47.6 <= t < 53.2:
        x, y, al, r = slide(t, 47.6, 53.2, (1250, 1600), (1250, 470)); put(f, 'plan', x, y, 1.05, r, al); u = ease(ramp(t, 48.9, 2.6))
        for k in range(3): put(f, 'man', x-28*1.05+(k-1)*92, y+(385-250*u)*1.05+(k != 1)*22, .43, 0, al*ramp(t, 48.7+.12*k, .3))
    label(f, t, 48.0, 52.0, 'LIMA JAIL, OCT 12', 'LIMA JAIL')
    show(f, 'n_sarber', t, 52.2, 58.3, (1230, 480), (1230, 1500), 1.15, 0, drift=.02)
    # ---- 07 Tucson
    by('tucson', 'TUCSON', 60.5, 70.2, -20, 62)
    if 60.9 <= t < 65.0:
        p = show(f, 'hotel', t, 60.9, 65.0, (1330, 480), (2600, 480), 1.02, -1.5)
        k = ease(ramp(t, 61.9, .6))*(1-ramp(t, 64.6, .3))
        if k > 0 and p:
            fl = .8+.13*math.sin(t*17)+.09*math.sin(t*29.3+1); g = np.exp(-(((xx-p[0])/430)**2+((yy-p[1]-260)/330)**2))[..., None]; f += g*np.float32([18, 84, 205])*(k*fl*.62)
    if 64.8 <= t < 70.3:
        x, y, al, r = slide(t, 64.8, 70.3, (2600, 500), (1340, 490)); put(f, 'magazine', x, y, .98, 2+r, al); u = ease(ramp(t, 66.0, .6))
        if u > 0 and al > .9: cv2.ellipse(f, (int(x+178), int(y+9)), (88, 104), -8, -70, -70+375*u, (34, 22, 214), 9, cv2.LINE_AA)
    label(f, t, 60.7, 66.8, 'TUCSON, JANUARY 1934', 'TUCSON'); label(f, t, 66.9, 69.9, 'ARRESTED JAN 25, 1934', 'ARRESTED'); stamp(f, 's_caught', t, 67.0, 70.0, 1330, 800, -8)
    # ---- 08 Crown Point gun
    show(f, 'plan', t, 72.6, 77.15, (1270, 470), (1270, -520), 1.02, -1)
    if 73.6 <= t < 76.8:
        o = np.array([1270, 470]); P = np.array([(290, -190), (290, -72), (60, -72), (-50, -72), (-50, 60), (-28, 250), (-28, 330)])*1.02+o; Q = np.vstack([np.linspace(p, q, 12) for p, q in zip(P[:-1], P[1:])]); tip = rope(f, Q, ease(ramp(t, 73.8, 2.6)), 6, cl((76.8-t)/.15)); cv2.circle(f, (int(tip[0]), int(tip[1])), 13, (60, 40, 230), -1, cv2.LINE_AA)
    label(f, t, 72.7, 77.2, 'BACK TO CROWN POINT', 'CROWN POINT', z=58)
    if 77.0 <= t < 81.3: show(f, 'gun', t, 77.0, 81.3, (1240, 450), (2600, 450), 1.12, -5)
    label(f, t, 77.4, 81.1, 'HAND-CARVED?', 'HAND-CARVED?', z=62); stamp(f, 's_alleged', t, 78.3, 81.2, 1390, 730)
    # ---- 09 / 10 three versions
    if 81.0 <= t < 103.4:
        X = [(420, 430), (960, 470), (1500, 430)]; A = [81.1, 82.2, 84.3]; N = ['c_carved', 'c_supplied', 'c_real']; e = ease(ramp(t, 102.7, .6))
        for i in range(3):
            if t < A[i]: continue
            u = back(ramp(t, A[i], .5)); foc = 0
            if t > 92.4: foc = max(0, math.cos(((t-92.6)/3.3-i)*2*math.pi/3))**1.5
            lg = 1 if t < 92 else 1-.42*(1-foc)*ramp(t, 92, .5); mv = 10*math.sin((t+i*2)*.5) if t > 92 else 0
            put(f, N[i], X[i][0], X[i][1]+(1-u)*900+e*1000+mv, 1.02*(1+.05*foc), (-3, 1.5, 3)[i], 1, light=lg)
        for i, (a, b) in enumerate(((82.9, 83.7), (85.0, 85.8))):
            if t > a: p = [X[i][0]+0, X[i][1]-262+e*1000]; q = [X[i+1][0], X[i+1][1]-262+e*1000]; rope(f, arc(p, q, .13), ease(ramp(t, a, b-a)), 5)
        for i in range(3):
            if t >= A[i]+.4: u = ramp(t, A[i]+.4, .22); put(f, 'pin', X[i][0], X[i][1]-258-(1-u)**2*300+e*1000, 1, al=cl(u*4), anchor=(.5, .83))
    label(f, t, 86.2, 92.0, 'CARVED? SUPPLIED? REAL?', z=62, center=True); label(f, t, 92.6, 102.6, 'WHAT DO YOU THINK?', 'YOU', z=78, center=True)
    # ---- 11 the car
    if 105.0 <= t < 115.2:
        fl = max(0, 1-abs(t-108.35)/.55) if t > 107.8 else 0; a = ramp(t, 105.2, .5)*cl((115.2-t)/.4)
        p0, p1 = C(T_.transform(-87.5275, 41.70)), C(T_.transform(-87.531, 41.02)); n = 26
        for k in range(0, n, 2): q0 = [p0[i]+(p1[i]-p0[i])*k/n for i in (0, 1)]; q1 = [p0[i]+(p1[i]-p0[i])*(k+1)/n for i in (0, 1)]; cv2.line(f, tuple(int(cl(v, -9e3, 9e3)) for v in q0), tuple(int(cl(v, -9e3, 9e3)) for v in q1), tuple(cl(v*a+44*(1-a), 0, 255) for v in ((40, 30, 225) if t > 108.2 else (150, 156, 164))), 7+int(9*fl), cv2.LINE_AA)
        x, y = C(T_.transform(-87.53, 41.50)); tag(f, t, 105.6, 114.8, 'ILLINOIS', x-330, y, 50); tag(f, t, 105.6, 114.8, 'INDIANA', x+70, y, 50); by('crown', 'CROWN POINT', 105.6, 114.8, 20, 48, z=42)
        tip = route(f, c, t) if t > 106.3 else C(PL['crown']); u = ramp(t, 105.4, .4)*cl((115.0-t)/.4)
        if tip: put(f, 'car', tip[0], tip[1]-18+2*math.sin(t*22)*(106.3 < t < 109.6), .46, 3, u, sx=-1, anchor=(.5, .82))
        if fl: f += np.float32([12, 6, 70])*fl
        label(f, t, 104.6, 109.9, "THE SHERIFF'S FORD", 'FORD', z=62); stamp(f, 's_federal', t, 110.0, 114.8, 1180, 850, -4, 1.0)
    # ---- 12 Little Bohemia
    if 117 <= t < 130.4: put(f, 'trees', 960, 1080+260*(1-ease(ramp(t, 117.2, 1.2))*(1-ease(ramp(t, 129.6, .7)))), 1.02, anchor=(.5, .86))
    show(f, 'lodge', t, 118.0, 123.0, (1330, 430), (2600, 430), 1.02, 1.5)
    by('bohemia', 'LITTLE BOHEMIA', 117.6, 129.4, -340, 50)
    show(f, 'n_boisneau', t, 122.8, 129.8, (1330, 300), (2500, 300), 1.05, -1.5); show(f, 'n_baum', t, 124.6, 129.8, (1330, 620), (2500, 620), 1.05, 1.2)
    label(f, t, 116.2, 122.6, 'APRIL 22, 1934', 'APRIL 22'); label(f, t, 126.6, 129.8, 'DILLINGER ESCAPES', 'ESCAPES')
    # ---- 13 Public Enemy
    if 130.3 <= t < 139.4:
        x, y, al, r = slide(t, 130.3, 139.4, (1420, 1700), (1420, 500)); put(f, notice(int(max(0, (t-131.2))*17)), x, y, 1, 1.5+r, al)
    label(f, t, 130.8, 138.8, 'JUNE 22, 1934', 'JUNE 22')
    # ---- 14 Anna Sage
    show(f, 'sage', t, 139.6, 151.4, (1230, 440), (2500, 440), 1.08, -1.5)
    if 142.2 <= t < 151.3:
        al = cl((151.2-t)/.3); rope(f, arc((1230, 128), (2000, 40), .08), ease(ramp(t, 142.6, 1.0)), 5, al); tag(f, t, 143.4, 151.0, 'TO ROMANIA', 1575, 185, 46, 'ROMANIA')
        x, y = C(PL['chicago']); rope(f, arc((985, 560), (x, y-10), .12), ease(ramp(t, 145.0, 1.2)), 5, al); by('chicago', 'CHICAGO', 146.4, 150.9, -200, 30, z=40)
    label(f, t, 140.0, 144.8, 'FACING DEPORTATION', 'DEPORTATION'); label(f, t, 145.0, 151.0, 'REWARD: $5,000', '$5,000')
    # ---- 15 Biograph
    show(f, 'biograph', t, 151.6, 156.4, (1000, 455), (1000, -500), 1.12, -1)
    label(f, t, 152.4, 156.2, 'BIOGRAPH THEATER, CHICAGO', 'BIOGRAPH', z=60)
    if 156.0 <= t < 164.2:
        z = 1+.22*ease(ramp(t, 157, 4)); x, y, al, r = slide(t, 156.0, 170, (960, 1700), (960, 500)); ox, oy = -90*(z-1)/.22, -40*(z-1)/.22; put(f, 'street', x+ox, y+oy, z, 0, al)
        K = lambda p: (x+ox+(p[0]+12-862)*z, y+oy+(p[1]+12-462)*z)
        go = ease(ramp(t, 157.3, 1.9)); tip = rope(f, np.vstack([np.linspace(K((517, 403)), K((963, 665)), 30), np.linspace(K((963, 665)), K((1010, 583)), 10)]), go, 7)
        for k, (p, q) in enumerate((((375, 414), (800, 585)), ((558, 599), (890, 655)), ((716, 573), (930, 690)))):
            u = ease(ramp(t, 156.3+.15*k, 2.9)); a, b = K(p), K(q); P = (int(a[0]+(b[0]-a[0])*u), int(a[1]+(b[1]-a[1])*u)); cv2.circle(f, P, 15, (12, 14, 16), -1, cv2.LINE_AA); cv2.circle(f, P, 11, (212, 226, 232), -1, cv2.LINE_AA)
        cv2.circle(f, tuple(int(v) for v in tip), 17, (10, 10, 12), -1, cv2.LINE_AA); cv2.circle(f, tuple(int(v) for v in tip), 13, (40, 28, 224), -1, cv2.LINE_AA)
        dim(f, .9*ease(ramp(t, 160.6, 2.6))) if t > 160.6 else 0
    if 160.8 <= t < 165.4:
        if t >= 164.2: dim(f, .9*(1-ramp(t, 164.6, .7)))
        label(f, t, 160.9, 164.5, 'JULY 22, 1934', '', y=540, z=84, center=True, cps=11)
    # ---- 16 Woman in Red
    if 165.2 <= t < 173.3:
        show(f, 'sage' if t < 168.8 else 'sage_red' if t < 171.2 else 'sage_orange', t, 165.2, 173.3, (1400, 430), (2500, 430), 1.06, 1.5); o = ease(ramp(t, 171.2, .8))
        if t > 168.8: col = tuple(int(a+(b-a)*o) for a, b in zip((214, 26, 40), (240, 128, 28))); s = 'THE WOMAN IN RED' if t < 171.1 else 'THE WOMAN IN ORANGE?'; put(f, txt(s, min(len(s), int((t-(168.8 if t < 171.1 else 171.1))*24)+1), 70, '', True, col), 110, 965, al=cl((173.1-t)/.25), anchor=(0, .5))
    label(f, t, 165.5, 168.6, 'PAID, THEN DEPORTED', 'DEPORTED')
    label(f, t, 175.6, 180.1, 'JOHN DILLINGER, 1924-1934', '1924-1934', z=72, center=True)
    f = f+GR[int(t*FPS/2) % 6]; f *= ramp(t, 0, .35) if t < .35 else 1
    if t > 178.9: f *= 1-ease(ramp(t, 178.9, 1.0))
    return np.clip(f, 0, 255).astype('uint8')
@functools.lru_cache(None)
def notice(n):
    L = [('THE GOVERNMENT NAMES', 40, 90, INK_), ('PUBLIC ENEMY', 82, 180, (193, 18, 31)), ('NUMBER ONE', 82, 270, (193, 18, 31)), ('JOHN HERBERT DILLINGER', 42, 745, INK_), ('JUNE 22, 1934', 42, 805, INK_)]
    rg = np.random.default_rng(9); w, h = 700, 870; g = cv2.resize(rg.normal(0, 1, (38, 31)).astype('float32'), (w, h), interpolation=cv2.INTER_CUBIC)*7+rg.normal(0, 3, (h, w)); p = Image.fromarray(np.clip(np.array((222, 214, 196))[None, None]+g[..., None], 0, 255).astype('uint8')).convert('RGBA'); d = ImageDraw.Draw(p)
    m = Image.open(f'{W}/spr/mugcard.png').crop((66, 66, 866, 616)).convert('RGB').resize((524, 360)); p.paste(m, (88, 335)); d.rectangle((14, 14, w-14, h-14), outline=INK_, width=5)
    for s, z, y, col in L:
        if n > 0: x = w/2-FT(z).getlength(s)/2; d.text((x, y), s[:n], font=FT(z), fill=col, anchor='lm')
        n -= len(s)
    d.text((w-24, h-24), 'ILLUSTRATED NOTICE', font=FT(17), fill=(90, 84, 74), anchor='rs'); c = Image.new('RGBA', (w+100, h+100)); al = Image.new('L', c.size); al.paste(210, (60, 64, w+60, h+64))
    from PIL import ImageFilter; c.putalpha(al.filter(ImageFilter.GaussianBlur(18))); c.alpha_composite(p, (50, 50)); return to(c)
INK_ = (24, 24, 26)
if __name__ == '__main__':
    if sys.argv[2] == 'still':
        for s in sys.argv[3:]: cv2.imwrite(f'{W}/out/still_{float(s):06.2f}.jpg', frame(float(s)), [1, 90])
    if sys.argv[2] == 'seg':
        i, n = int(sys.argv[3]), int(sys.argv[4]); N = int(DUR*FPS); a, b = N*i//n, N*(i+1)//n
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{VW}x{VH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-threads', '1', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', f'{W}/out/seg{i:02d}.mp4'], stdin=subprocess.PIPE)
        for k in range(a, b): p.stdin.write(frame(k/FPS).tobytes())
        p.stdin.close(); sys.exit(p.wait())
