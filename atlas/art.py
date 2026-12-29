"""Infamous Atlas sprites: photo cutouts, evidence cards, stylised drawings. usage: art.py <work dir>"""
import sys, os, numpy as np, cv2, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageChops
W = sys.argv[1]; O = W+'/spr'; os.makedirs(O, exist_ok=True)
TYPE = W+'/assets/SpecialElite-Regular.ttf'
BONE, INK, RED, PAPER = (232, 226, 212), (24, 24, 26), (193, 18, 31), (222, 214, 196)
F = lambda s: ImageFont.truetype(TYPE, s)
rng = np.random.default_rng(3)

def grade(im, lo=2, hi=98, gamma=1.0):
    g = np.asarray(im.convert('L')).astype(float); a, b = np.percentile(g, [lo, hi])
    g = np.clip((g-a)/(b-a), 0, 1)**gamma
    g = 14+g*222
    return Image.fromarray(np.stack([g, g*.985, g*.95], -1).astype('uint8'))

def shadow(im, r=18, off=(10, 14), a=.6, pad=50):
    c = Image.new('RGBA', (im.width+2*pad, im.height+2*pad)); al = Image.new('L', c.size); al.paste(im.getchannel('A'), (pad+off[0], pad+off[1]))
    c.putalpha(al.filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v*a))); c.alpha_composite(im, (pad, pad)); return c

def paper(w, h, col=PAPER, amp=7):
    n = cv2.resize(rng.normal(0, 1, (h//24+2, w//24+2)).astype('float32'), (w, h), interpolation=cv2.INTER_CUBIC)*amp+rng.normal(0, 3, (h, w))
    return Image.fromarray(np.clip(np.array(col)[None, None]+n[..., None], 0, 255).astype('uint8')).convert('RGBA')

def card(im, b=16, foot=0, text=None, size=34):
    p = paper(im.width+2*b, im.height+2*b+foot); p.paste(im.convert('RGB'), (b, b)); d = ImageDraw.Draw(p)
    if text: d.text((p.width/2, im.height+b+foot/2+6), text, font=F(size), fill=INK, anchor='mm')
    return p

def save(n, im): im.save(f'{O}/{n}.png'); print(n, im.size)

def cut(im, n, h, edge=7, body=None):
    from rembg import remove, new_session
    global S
    if 'S' not in globals(): S = new_session('u2net')
    al = remove(im, session=S, only_mask=True).convert('L')
    a = (np.asarray(al) > 110).astype('uint8'); k, l, st, _ = cv2.connectedComponentsWithStats(a)
    a = (l == 1+st[1:, 4].argmax()).astype('uint8')*255
    if body:                                                           # hand-placed shoulder outline, fractions of the photo
        m0 = Image.fromarray(a); ImageDraw.Draw(m0).polygon([(x*im.width, y*im.height) for x, y in body], fill=255); a = np.asarray(m0)
    a = Image.fromarray(a).filter(ImageFilter.GaussianBlur(3)).point(lambda v: 255 if v > 150 else int(max(0, v-90)*4.2))
    g = grade(im).convert('RGBA'); g.putalpha(a); g = g.crop(a.getbbox()); s = h/g.height; g = g.resize((int(g.width*s), h), Image.LANCZOS)
    pad = edge*3; c = Image.new('RGBA', (g.width+2*pad, g.height+2*pad)); m = Image.new('L', c.size); m.paste(g.getchannel('A'), (pad, pad))
    o = m.filter(ImageFilter.MaxFilter(edge*2+1)).filter(ImageFilter.GaussianBlur(1.2)); e = paper(*c.size, col=BONE, amp=4); e.putalpha(o); c.alpha_composite(e); c.alpha_composite(g, (pad, pad))
    save(n, shadow(c))

def ill(w, h, bg=(200, 193, 176)):  # 2x supersampled drawing board
    im = paper(w*2, h*2, bg, 6); return im, ImageDraw.Draw(im)
def done(n, im, text=None, foot=0, tag=True):
    im = im.resize((im.width//2, im.height//2), Image.LANCZOS)
    if tag: ImageDraw.Draw(im).text((im.width-10, im.height-6), 'ILLUSTRATION', font=F(17), fill=(90, 84, 74), anchor='rs')
    save(n, shadow(card(im, 14, foot, text)))

# ---------- photographs ----------
I = W+'/img/'
m = Image.open(I+'mug24.jpg').convert('RGB'); w, h = m.size
cut(m.crop((int(w*.50), 0, w, h)).resize((1500, int(1500*h/(w*.5)))), 'front', 900)
cut(Image.open(I+'mug.jpg').convert('RGB').resize((1300, int(1300*4220/2594))), 'suit', 900, body=[(0, .868), (.07, .838), (.14, .806), (.22, .768), (.272, .735), (.29, .66), (.86, .66), (.855, .717), (.93, .765), (1, .80), (1, 1), (0, 1)])
save('mugcard', shadow(card(grade(m).resize((800, int(800*h/w)), Image.LANCZOS), 16, 52, 'INDIANA PRISON RECORD, 1924')))
def photo(n, f, box, wd, text, **k):
    im = Image.open(I+f).convert('RGB'); W_, H_ = im.size; im = im.crop((int(box[0]*W_), int(box[1]*H_), int(box[2]*W_), int(box[3]*H_)))
    im = grade(im, **k).resize((wd, int(wd*im.height/im.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2)); save(n, shadow(card(im, 16, 54, text)))
photo('lodge', 'bohemia.jpg', (0.01, 0.01, .99, .97), 980, 'LITTLE BOHEMIA LODGE  /  FBI PHOTO')
photo('biograph', 'biograph.jpg', (0.01, 0.01, .99, .97), 980, 'THE BIOGRAPH, CHICAGO, 1934  /  FBI PHOTO')
photo('hotel', 'congress.jpg', (.1, .0, .84, .90), 760, 'HOTEL CONGRESS, TUCSON (TODAY)')
fa = Image.open(I+'faces.jpg').convert('RGB'); fa = grade(fa.crop((int(fa.width*.02), int(fa.height*.04), int(fa.width*.98), int(fa.height*.96))))
pg = paper(720, 900); d = ImageDraw.Draw(pg); d.text((360, 70), 'WANTED MEN', font=F(76), fill=INK, anchor='mm'); d.line((40, 122, 680, 122), fill=INK, width=4)
fa = fa.resize((640, int(640*fa.height/fa.width)), Image.LANCZOS); pg.paste(fa, (40, 145)); y = 145+fa.height+30
while y < 850:
    for x0 in (40, 370): d.rectangle((x0, y, x0+310-int(rng.integers(0, 60)), y+7), fill=(150, 143, 128))
    y += 22
d.text((708, 893), 'PAGE IS AN ILLUSTRATION / PHOTOS: FBI', font=F(17), fill=(90, 84, 74), anchor='rs'); save('magazine', shadow(pg))

# ---------- drawings ----------
G1, G2, G3 = (38, 38, 40), (92, 90, 86), (150, 145, 134)
im, d = ill(620, 560)                                    # jail
d.rectangle((0, 960, 1240, 1120), fill=G3); d.rectangle((170, 330, 1070, 980), fill=G2); d.polygon([(130, 330), (620, 130), (1110, 330)], fill=G1); d.rectangle((150, 320, 1090, 352), fill=G1)
for r in (430, 650):
    for x in (240, 420, 710, 890):
        d.rectangle((x, r, x+110, r+140), fill=(20, 20, 22))
        for b in range(4): d.line((x+14+b*27, r, x+14+b*27, r+140), fill=(176, 170, 156), width=7)
d.rectangle((550, 740, 690, 980), fill=(20, 20, 22)); d.text((620, 262), 'COUNTY JAIL', font=F(62), fill=BONE, anchor='mm'); done('jail', im)

def gun(real=False):
    im = Image.new('RGBA', (1500, 920)); d = ImageDraw.Draw(im)
    body = [(110, 190), (1330, 190), (1390, 250), (1390, 380), (1240, 400), (1290, 480), (1370, 800), (1330, 850), (1090, 850), (1050, 800), (985, 480), (930, 420), (110, 400)]
    d.polygon(body, fill=(255,)*3+(255,)); d.rounded_rectangle((760, 390, 1010, 590), 60, fill=(255,)*4); d.rounded_rectangle((800, 425, 965, 550), 40, fill=(0, 0, 0, 0)); d.polygon([(960, 425), (1000, 425), (1010, 560), (965, 550)], fill=(255,)*4)
    d.rectangle((130, 160, 180, 192), fill=(255,)*4); d.rectangle((1240, 150, 1330, 192), fill=(255,)*4)
    a = im.getchannel('A').filter(ImageFilter.GaussianBlur(4)).point(lambda v: 0 if v < 110 else min(255, (v-110)*6))
    yy, xx = np.mgrid[0:920, 0:1500].astype('float32'); n = cv2.resize(rng.normal(0, 1, (24, 9)).astype('float32'), (1500, 920), interpolation=cv2.INTER_CUBIC)
    if real: v = 52+34*np.exp(-((yy-225)/22)**2)+8*n
    else: v = 142+20*np.sin(yy/7.5+n*3.2+xx/420)+14*n
    dist = cv2.distanceTransform((np.asarray(a) > 128).astype('uint8'), cv2.DIST_L2, 5); v = v*(.55+.45*np.clip(dist/26, 0, 1))
    rgb = np.stack([v*(1 if real else 1.08), v*(1 if real else .96), v*(1.02 if real else .78)], -1)
    g = Image.fromarray(np.clip(rgb, 0, 255).astype('uint8')).convert('RGBA'); g.putalpha(a); d = ImageDraw.Draw(g)
    for x in range(1190, 1330, 22): d.line((x, 215, x, 370), fill=(20, 18, 16, 130), width=6)
    return g
gw, gr = gun(), gun(True); save('gun', shadow(gw.resize((900, 552), Image.LANCZOS), 22, (14, 22)))
def gcard(n, pic, text):
    im, d = ill(440, 400); im.alpha_composite(pic, (int(440-pic.width/2), int(370-pic.height/2))); done(n, im, text, 62)
kn = gw.resize((720, 442)); t = Image.new('RGBA', (800, 640)); t.alpha_composite(kn, (30, 30)); d = ImageDraw.Draw(t)
d.polygon([(330, 610), (640, 500), (700, 520), (660, 560), (350, 640)], fill=(188, 184, 172)); d.polygon([(120, 610), (330, 580), (350, 640), (150, 640)], fill=(60, 46, 36))
for k in range(5): d.arc((60+k*70, 480+k%2*30, 130+k*70, 540+k%2*30), 20, 300, fill=(150, 124, 92), width=9)
gcard('c_carved', t, 'CARVED IT HIMSELF?')
t = Image.new('RGBA', (800, 640)); d = ImageDraw.Draw(t); d.rectangle((40, 470, 760, 520), fill=(96, 78, 60)); d.rectangle((90, 520, 140, 640), fill=(70, 56, 44)); d.rectangle((660, 520, 710, 640), fill=(70, 56, 44)); t.alpha_composite(gw.resize((480, 294)), (70, 180))
d.rectangle((590, 210, 720, 270), fill=G1); d.rectangle((640, 270, 668, 470), fill=(120, 98, 74)); gcard('c_supplied', t, 'MADE BY A WOODWORKER?')
gcard('c_real', gr.resize((760, 466)), 'A REAL GUN?')

im, d = ill(640, 520); d.rectangle((0, 900, 1280, 1040), fill=G3); d.rectangle((140, 170, 1140, 920), fill=G2)   # grocery
d.rectangle((140, 170, 1140, 330), fill=G1); d.text((640, 254), 'GROCERIES', font=F(110), fill=BONE, anchor='mm')
for k in range(10): d.polygon([(140+k*100, 330), (240+k*100, 330), (232+k*100, 440), (132+k*100, 440)], fill=BONE if k % 2 else (60, 58, 56))
for x in (190, 800): d.rectangle((x, 480, x+290, 780), fill=(26, 26, 28)); [d.ellipse((x+20+k*52, 690, x+70+k*52, 740), fill=G3) for k in range(5)]
d.rectangle((550, 480, 730, 920), fill=(20, 20, 22)); d.ellipse((690, 690, 710, 710), fill=BONE); done('shop', im)

b = Image.new('RGBA', (1100, 1080)); d = ImageDraw.Draw(b)                # prison bars
for x in range(40, 1100, 125):
    for k in range(34): v = int(40+95*math.sin(math.pi*k/33)); d.line((x+k, 0, x+k, 1080), fill=(v, v, int(v*.97), 255))
for y in (150, 860): d.rectangle((0, y, 1100, y+34), fill=(58, 58, 57, 255)); d.line((0, y+8, 1100, y+8), fill=(120, 119, 114, 255), width=4)
save('bars', b)
for mth in ('MAY', 'JUNE', 'JULY', 'AUGUST', 'SEPTEMBER'):
    p = paper(520, 560); d = ImageDraw.Draw(p); d.rectangle((0, 0, 520, 120), fill=INK); d.text((260, 66), '1933', font=F(72), fill=BONE, anchor='mm'); d.text((260, 330), mth, font=F(84 if len(mth) < 8 else 74), fill=RED if mth in ('MAY', 'SEPTEMBER') else INK, anchor='mm')
    for x in (130, 390): d.ellipse((x-12, 18, x+12, 42), fill=(120, 116, 106))
    d.line((40, 420, 480, 420), fill=G3, width=3); save('cal_'+mth, shadow(p))

def plan(w, h):
    im = Image.new('RGBA', (w*2, h*2), (26, 32, 38, 255)); d = ImageDraw.Draw(im)
    for x in range(0, w*2, 80): d.line((x, 0, x, h*2), fill=(36, 43, 50), width=2)
    for y in range(0, h*2, 80): d.line((0, y, w*2, y), fill=(36, 43, 50), width=2)
    return im, d
def pdone(n, im, t):
    d = ImageDraw.Draw(im); d.text((im.width-30, im.height-24), t, font=F(36), fill=(136, 134, 126), anchor='rs'); im = im.resize((im.width//2, im.height//2), Image.LANCZOS)
    c = Image.new('RGBA', (im.width+24, im.height+24), BONE+(255,)); c.paste(im, (12, 12)); save(n, shadow(c))
im, d = plan(1100, 640); L = lambda *a: d.line(a, fill=BONE, width=12)       # jail floor plan, schematic
d.rectangle((120, 120, 2080, 1160), outline=BONE, width=14); L(120, 560, 900, 560); L(1100, 560, 2080, 560); L(1300, 120, 1300, 420); L(1300, 560, 1300, 1160); L(700, 560, 700, 840); L(700, 1000, 700, 1160)
for x in (1500, 1700, 1900): L(x, 120, x, 400)
for x in range(1320, 2070, 28): d.line((x, 400, x, 440), fill=(150, 146, 134), width=5)
d.rectangle((960, 1150, 1120, 1172), fill=(26, 32, 38))
for (x, y, s) in ((1910, 500, 'CELLS'), (400, 340, 'OFFICE'), (980, 900, 'ENTRANCE')): d.text((x, y), s, font=F(54), fill=(170, 166, 152), anchor='mm')
pdone('plan', im, 'SCHEMATIC, NOT TO SCALE')
im, d = plan(1700, 900)                                                    # street plan
B = (58, 64, 70)
d.polygon([(0, 0), (3400, 0), (3400, 1800), (0, 1800)], fill=(40, 47, 54))
DY = 560                                                                   # Lincoln Avenue runs diagonally, theatre on the upper side
A0, E1 = np.array([-60., DY-330]), np.array([2640., 1500.]); E1 /= np.hypot(*E1); NN = np.array([E1[1], -E1[0]])
Q = lambda u, v: tuple(A0+E1*u+NN*v)                                       # u along the avenue, v away from it
d.polygon([Q(-400, 0), Q(4400, 0), Q(4400, -300), Q(-400, -300)], fill=(20, 24, 28))
for u in [u for u in range(-200, 4200, 230) if not 150 < u < 1400]: d.line((*Q(u, -150), *Q(u+120, -150)), fill=(110, 106, 92), width=8)
def bl(u0, u1, v0, v1, s=None, col=B):
    d.polygon([Q(u0, v0), Q(u1, v0), Q(u1, v1), Q(u0, v1)], fill=col, outline=(120, 118, 108))
    if s: lab(s, *Q((u0+u1)/2, (v0+v1)/2), -29.6, 84, BONE)
def lab(s, x, y, r, z=64, c=(176, 170, 154)):
    t = Image.new('RGBA', (1300, 160)); ImageDraw.Draw(t).text((650, 80), s, font=F(z), fill=c, anchor='mm'); t = t.rotate(r, expand=True, resample=Image.BICUBIC); im.alpha_composite(t, (max(0, int(x-t.width/2)), max(0, int(y-t.height/2))))
for u0, u1 in ((-300, 560), (590, 880)): bl(u0, u1, 50, 560)
bl(910, 1560, 50, 560, 'BIOGRAPH', (96, 42, 45))
for u0, u1 in ((1590, 1860), (1890, 2150), (2390, 2720), (2750, 3100), (3130, 3600)): bl(u0, u1, 50, 560)
for u0, u1 in ((-300, 300), (330, 700), (730, 1150), (1180, 1500), (1530, 2000), (2030, 2380), (2410, 2900), (2930, 3500)): bl(u0, u1, -860, -350)
lab('N. LINCOLN AVENUE', *Q(780, -150), -29.6); lab('ALLEY', *Q(2270, 400), 60.4, 58)
print('street px', {k: [round(v/2) for v in Q(*q)] for k, q in dict(door=(1235, 40), corner=(2270, 25), end=(2270, 300), a1=(1000, -120), a2=(1500, -260), a3=(1750, -60)).items()})
pdone('street', im, 'SCHEMATIC, NOT TO SCALE')

def man(hat=True, col=(12, 12, 14), wom=False):
    im = Image.new('RGBA', (440, 1000)); d = ImageDraw.Draw(im); c = col+(255,)
    d.ellipse((160, 90, 280, 240), fill=c); d.rectangle((195, 220, 245, 290), fill=c)
    if wom: d.ellipse((140, 80, 300, 215), fill=c); d.ellipse((120, 60, 310, 130), fill=c); d.polygon([(130, 290), (310, 290), (290, 500), (350, 820), (90, 820), (150, 500)], fill=c); d.rectangle((160, 810, 195, 980), fill=c); d.rectangle((245, 810, 280, 980), fill=c)
    else:
        d.polygon([(195, 270), (245, 270), (350, 320), (370, 660), (320, 670), (310, 420), (320, 720), (120, 720), (130, 420), (120, 670), (70, 660), (90, 320)], fill=c); d.polygon([(125, 700), (215, 700), (205, 985), (130, 985)], fill=c); d.polygon([(225, 700), (315, 700), (310, 985), (235, 985)], fill=c)
        if hat: d.ellipse((105, 110, 335, 165), fill=c); d.rounded_rectangle((155, 40, 285, 140), 30, fill=c)
    return im
def rim(im, s):
    im = im.resize((int(im.width*s), int(im.height*s)), Image.LANCZOS); a = im.getchannel('A'); o = a.filter(ImageFilter.MaxFilter(7)); r = Image.new('RGBA', im.size, BONE+(255,)); r.putalpha(o); r.alpha_composite(im); return r
save('man', shadow(rim(man(), .5)))
im, d = ill(440, 520, (120, 114, 104)); wm = man(wom=True, col=(26, 25, 27)).resize((520, 1180)); im.alpha_composite(wm.crop((0, 0, 520, 900)), (180, 130)); done('sage', im, 'ANNA SAGE', 62)
for n, top, skirt in (('sage_red', (176, 24, 34), (176, 24, 34)), ('sage_orange', (226, 220, 206), (222, 112, 26))):   # legend, then what witnesses reportedly saw
    im, d = ill(440, 520, (120, 114, 104)); wm = man(wom=True, col=(26, 25, 27)); q = ImageDraw.Draw(wm); q.polygon([(130, 290), (310, 290), (290, 500), (150, 500)], fill=top+(255,)); q.polygon([(150, 500), (290, 500), (350, 820), (90, 820)], fill=skirt+(255,))
    wm = wm.resize((520, 1180)); im.alpha_composite(wm.crop((0, 0, 520, 900)), (180, 130)); done(n, im, 'ANNA SAGE', 62)

im = Image.new('RGBA', (1500, 700)); d = ImageDraw.Draw(im); K = (44, 44, 47, 255); H = (92, 90, 88, 255)           # 1930s sedan
d.polygon([(330, 300), (430, 110), (930, 100), (1060, 300)], fill=K); d.rounded_rectangle((180, 290, 1330, 480), 40, fill=K); d.polygon([(1040, 290), (1330, 310), (1350, 470), (1040, 470)], fill=(54, 54, 57, 255))
for x in (330, 1130): d.pieslice((x-190, 300, x+190, 680), 180, 360, fill=(28, 28, 30, 255))
d.rectangle((420, 470, 1040, 505), fill=(28, 28, 30, 255))
for q in ([(455, 285), (505, 150), (640, 146), (640, 285)], [(670, 285), (670, 146), (850, 142), (850, 285)], [(880, 285), (880, 142), (920, 142), (1005, 285)]): d.polygon(q, fill=(170, 172, 168, 255))
for x in (655, 865): d.line((x, 300, x, 465), fill=H, width=5)
d.line((200, 330, 1330, 330), fill=H, width=6); d.ellipse((1300, 320, 1380, 400), fill=BONE+(255,)); d.rounded_rectangle((1370, 440, 1420, 520), 12, fill=H)
for x in (330, 1130): d.ellipse((x-130, 380, x+130, 640), fill=(16, 16, 17, 255)); d.ellipse((x-80, 430, x+80, 590), fill=(150, 146, 134, 255)); d.ellipse((x-24, 486, x+24, 534), fill=(30, 30, 30, 255))
save('car', shadow(rim(im, .5)))

im = Image.new('RGBA', (1920, 520)); d = ImageDraw.Draw(im)                # tree line
for z, col in ((0, (22, 27, 31)), (1, (10, 13, 15))):
    for x in range(-40, 1960, 58):
        x += int(rng.integers(-22, 22)); hh = int(rng.integers(230, 400))-z*70; y0 = 520
        for k in range(5): ww = (k+1)*17+8; yy = y0-hh+k*hh/5.4; d.polygon([(x, yy-26), (x-ww, yy+hh/4.2), (x+ww, yy+hh/4.2)], fill=col+(255,))
        d.rectangle((x-5, y0-50, x+5, y0), fill=col+(255,))
save('trees', im)

def note(n, w, h, L, bar=False):
    p = paper(w, h); d = ImageDraw.Draw(p); d.rectangle((14, 14, w-14, h-14), outline=INK, width=8 if bar else 3)
    for y, s, z, c in L: d.text((w/2, y), s, font=F(z), fill=c, anchor='mm')
    save(n, shadow(p))
note('n_sarber', 760, 330, [(92, 'SHERIFF', 44, INK), (172, 'JESS SARBER', 84, INK), (258, 'KILLED OCTOBER 12, 1933', 40, INK)], True)
note('n_boisneau', 560, 270, [(76, 'EUGENE BOISNEAU', 54, INK), (142, 'LODGE CUSTOMER', 36, INK), (204, 'KILLED APRIL 22, 1934', 34, INK)], True)
note('n_baum', 560, 270, [(76, 'W. CARTER BAUM', 54, INK), (142, 'FEDERAL AGENT', 36, INK), (204, 'KILLED APRIL 22, 1934', 34, INK)], True)
def stamp(n, s, z=110):
    f = F(z); w = int(f.getlength(s))+90; h = z+76; a = Image.new('L', (w, h)); d = ImageDraw.Draw(a); d.rounded_rectangle((6, 6, w-6, h-6), 14, outline=255, width=11); d.text((w/2, h/2+7), s, font=f, fill=255, anchor='mm')
    nz = cv2.resize(rng.normal(0, 1, (h//5, w//5)).astype('float32'), (w, h)); a = Image.fromarray((np.asarray(a)*np.clip(1.25+.42*nz, .25, 1)).astype('uint8'))
    im = Image.new('RGBA', (w, h), (214, 24, 38, 255)); im.putalpha(a); bk = Image.new('RGBA', (w, h), (10, 11, 13, 255)); m = Image.new('L', (w, h)); ImageDraw.Draw(m).rounded_rectangle((6, 6, w-6, h-6), 14, fill=205); bk.putalpha(m); bk.alpha_composite(im); save(n, bk)
stamp('s_disputed', 'DISPUTED'); stamp('s_alleged', 'ALLEGED'); stamp('s_federal', 'FEDERAL CRIME'); stamp('s_caught', 'CAUGHT')

N = 4; P = Image.new('RGBA', (90*N, 130*N)); d = ImageDraw.Draw(P)                # push pin
sh = Image.new('RGBA', P.size); ImageDraw.Draw(sh).ellipse((40*N, 100*N, 84*N, 116*N), fill=(0, 0, 0, 170)); P.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4*N)))
d.line((45*N, 60*N, 45*N, 108*N), fill=(190, 188, 180), width=4*N); d.ellipse((17*N, 12*N, 73*N, 68*N), fill=(150, 10, 22)); d.ellipse((19*N, 12*N, 71*N, 62*N), fill=(204, 22, 36)); d.ellipse((29*N, 20*N, 46*N, 34*N), fill=(255, 150, 150)); save('pin', P.resize((90, 130), Image.LANCZOS))
