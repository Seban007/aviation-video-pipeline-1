"""Circle-grid thumbnails: white bg, heavy black+violet headline, cut-outs in bright filled circles, bold labels."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
from scipy import ndimage
R = '/tmp/claude-0/s/068610786061/scratchpad'
FT = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'; FL = f'{R}/fonts/ComicRelief-Bold.ttf'
VIOLET = (150, 40, 255); BLK = (10, 10, 10)
FILLS = [(255, 214, 10), (0, 200, 255), (255, 70, 120), (120, 230, 90), (255, 140, 30), (175, 120, 255), (40, 120, 255), (255, 105, 220),
         (0, 215, 170), (255, 60, 60), (200, 200, 205), (90, 225, 235), (255, 190, 60)]
SS = 2; W, H = 1280 * SS, 720 * SS

def text_img(txt, f, fill, sx=1.0):
    b = f.getbbox(txt); im = Image.new('RGBA', (b[2] + 30, b[3] + 30), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((15 - b[0], 15 - b[1]), txt, font=f, fill=fill); im = im.crop(im.split()[3].getbbox())
    return im.resize((int(im.size[0] * sx), im.size[1]), Image.LANCZOS) if sx != 1 else im

def load(path, keep_big=True):
    im = Image.open(path).convert('RGBA'); al = np.array(im.split()[3])
    if keep_big:
        lab, n = ndimage.label(al > 60)
        if n > 1:
            big = np.argmax(ndimage.sum(np.ones_like(al), lab, range(1, n + 1))) + 1
            keep = ndimage.binary_dilation(lab == big, iterations=3); al = np.where(keep, al, 0).astype(np.uint8)
        al = np.where(al > 30, al, 0).astype(np.uint8); im.putalpha(Image.fromarray(al))
    return im.crop(Image.fromarray(al).point(lambda v: 255 if v > 60 else 0).getbbox())

def circle(d, fill, item):
    """returns (image, offset): canvas is larger than the circle so planes can break out of it"""
    path, mode = item[0], (item[2] if len(item) > 2 else 'cut')
    pad = int(d * 0.12); D = d + 2 * pad
    c = Image.new('RGBA', (D, D), (0, 0, 0, 0)); m = Image.new('L', (D, D), 0); ImageDraw.Draw(m).ellipse((pad + 4, pad + 4, pad + d - 5, pad + d - 5), fill=255)
    if mode == 'photo':
        ph = ImageOps.fit(Image.open(path).convert('RGB'), (D, D), Image.LANCZOS); c.paste(ph, (0, 0), m)
        ImageDraw.Draw(c).ellipse((pad + 3, pad + 3, pad + d - 4, pad + d - 4), outline=BLK + (255,), width=6 * SS); return c, pad
    c.paste(Image.new('RGBA', (D, D), fill + (255,)), (0, 0), m)
    ImageDraw.Draw(c).ellipse((pad + 3, pad + 3, pad + d - 4, pad + d - 4), outline=BLK + (255,), width=6 * SS)
    im = load(path); ar = im.size[0] / im.size[1]
    s = min(d * (1.16 if ar > 2.2 else 0.98) / im.size[0], d * 0.80 / im.size[1])
    im = im.resize((max(1, int(im.size[0] * s)), max(1, int(im.size[1] * s))), Image.LANCZOS)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].point(lambda v: int(v * 0.32)))
    x, y = (D - im.size[0]) // 2, (D - im.size[1]) // 2
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5 * SS)), (x + 6 * SS, y + 9 * SS)); c.alpha_composite(im, (x, y))
    return c, pad

def make(black, violet, items, out, rows=None):
    n = len(items); rows = rows or ([4, 4] if n == 8 else [5, 5] if n == 10 else [5, 4, 4])
    c = Image.new('RGBA', (W, H), 'white')
    ft = ImageFont.truetype(FT, 96 * SS); a = text_img(black, ft, BLK, 1.08); b = text_img(violet, ft, VIOLET, 1.08); gap = 28 * SS
    tw = a.size[0] + gap + b.size[0]
    if tw > W * 0.94:
        k = W * 0.94 / tw; a = a.resize((int(a.size[0] * k), int(a.size[1] * k))); b = b.resize((int(b.size[0] * k), int(b.size[1] * k))); gap = int(gap * k)
    x0 = (W - a.size[0] - gap - b.size[0]) // 2; y0 = 30 * SS
    c.alpha_composite(a, (x0, y0)); c.alpha_composite(b, (x0 + a.size[0] + gap, y0 + a.size[1] - b.size[1]))
    top = y0 + a.size[1] + 26 * SS; avail = H - top - 14 * SS; rh = avail / len(rows)
    fl = ImageFont.truetype(FL, (30 if len(rows) == 2 else 24) * SS)
    i = 0
    for r, cnt in enumerate(rows):
        cw = W / max(rows); d = int(min(cw * 0.74, rh * 0.72)); xoff = (W - cw * cnt) / 2
        for j in range(cnt):
            it = items[i]; cx = xoff + cw * j + cw / 2; y = int(top + rh * r)
            ci, pd = circle(d, FILLS[i % len(FILLS)], it); c.alpha_composite(ci, (int(cx - d / 2 - pd), y - pd))
            lb = text_img(it[1], fl, BLK)
            if lb.size[0] > cw * 0.96: lb = lb.resize((int(cw * 0.96), int(lb.size[1] * cw * 0.96 / lb.size[0])), Image.LANCZOS)
            c.alpha_composite(lb, (int(cx - lb.size[0] / 2), int(y + d + 8 * SS)))
            i += 1
    c.convert('RGB').resize((1280, 720), Image.LANCZOS).save(out, quality=95)

G, Wg, N, J, T = (f'{R}/{x}' for x in ('giants', 'wings', 'nuc', 'jets', 'types'))
SETS = {
 'passenger': ('PASSENGER', 'PLANES', [(f'{T}/cut/isl_ill.png', 'Commuter'), (f'{T}/tcut/sea_caravan.png', 'Seaplane'), (f'{T}/tcut/atr_fly.png', 'Turboprop'), (f'{T}/tcut/e175_fly.png', 'Regional Jet'),
    (f'{T}/tcut/a320_lh.png', 'Narrow-Body'), (f'{T}/tcut/a321_fly.png', 'Long-Range Narrow'), (f'{T}/tcut/dc10_aa.png', 'Three-Engine'), (f'{T}/tcut/b777_ua.png', 'Wide-Body'), (f'{T}/tcut/b747_qantas.png', 'Jumbo'),
    (f'{T}/tcut/a3501000.png', 'Ultra-Long-Range'), (f'{T}/tcut/global_fly.png', 'Private Jet'), (f'{T}/cut/conc_icon.png', 'Supersonic'), (f'{T}/tcut/x48b.png', 'Blended Wing')], '/home/user/Passenger_Plane_Types_Thumbnail_Circles.jpg'),
 'giants': ('GIANT', 'AIRCRAFT', [(f'{G}/cut/goose_model.png', 'Spruce Goose'), (f'{G}/cut/ant20_escort.png', 'ANT-20'), (f'{G}/cut/km.png', 'Sea Monster'), (f'{G}/cut/sg_fly.png', 'Super Guppy'),
    (f'{G}/cut/a380_fly.png', 'A380'), (f'{G}/cut/strato.png', 'Stratolaunch'), (f'{G}/cut/hind_ill.png', 'Hindenburg'), (f'{G}/cut/an225_fly.png', 'An-225')], '/home/user/Eight_Giants_Thumbnail_Circles.jpg'),
 'jets': ('CANCELLED', 'JETS', [(f'{J}/cut/xf108_bw.png', 'XF-108 Rapier'), (f'{J}/cut/mig_ill_side.png', 'MiG 1.44'), (f'{J}/cut/f20_flight.png', 'F-20 Tigershark'), (f'{J}/cut/x32_side.png', 'Boeing X-32'),
    (f'{J}/cut/lavi_thumb.png', 'IAI Lavi'), (f'{J}/cut/tsr2c_lynes.png', 'BAC TSR-2'), (f'{J}/cut/yf23_flight.png', 'Northrop YF-23'), (f'{J}/cut/arrowc_side.png', 'Avro Arrow')], '/home/user/Eight_Jets_Thumbnail_Circles.jpg'),
 'wings': ('STRANGE', 'WINGS', [(f'{Wg}/cut/b777.png', 'Swept'), (f'{Wg}/cut/conc_flight.png', 'Delta'), (f'{Wg}/cut/c2_fold_clean.png', 'Folding'), (f'{R}/tcirc/f14_below.png', 'Swing'),
    (f'{Wg}/cut/b2_below.png', 'Flying Wing'), (f'{Wg}/cut/x29_flight.png', 'Forward-Swept'), (f'{Wg}/cut/ring_real.png', 'Ring'), (f'{Wg}/cut/ad1_sdasm.png', 'Oblique')], '/home/user/Strange_Wings_Thumbnail_Circles.jpg'),
 'nuclear': ('NUCLEAR', 'MACHINES', [(f'{N}/cut/nb36_flight.png', 'Bomber'), (f'{R}/tcirc/naut_home.png', 'Submarine'), (f'{N}/cut/ent_sea.png', 'Carrier'), (f'{N}/cut/lenin_clean.png', 'Icebreaker'), (f'{N}/cut/nucleon.png', 'Car'),
    (f'{N}/cut/slam.png', 'Missile'), (f'{R}/tcirc/nerva_draw.png', 'Rocket'), (f'{N}/cut/kosmos.png', 'Satellite'), (f'{N}/img/pace_hand.jpg', 'Pacemaker', 'photo'), (f'{N}/cut/voy_art.png', 'Voyager 1')], '/home/user/Nuclear_Machines_Thumbnail_Circles.jpg'),
}
if __name__ == '__main__':
    for k in (sys.argv[1:] or SETS):
        bl, vi, it, out = SETS[k]; make(bl, vi, it, out); print(k, out)
