"""4K grid thumbnails: cleaned + enhanced cut-outs (classical processing only, no AI image generation),
black #000000 + electric blue #003BFF headline, bold sans labels, subtle shadows."""
import sys, numpy as np
sys.path.insert(0, '/tmp/claude-0/s/068610786061/scratchpad/circ')
from circ_thumb import SETS, R
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
from scipy import ndimage
FT = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'; FL = '/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf'
BLK = (0, 0, 0); BLUE = (0, 59, 255); W, H = 3840, 2160
ILLUS = ('isl_ill', 'km.png', 'strato', 'hind_ill', 'mig_ill', 'ring_real', 'nucleon', 'slam', 'kosmos', 'voy_art')

def clean(path):
    im = Image.open(path).convert('RGBA'); rgb = np.array(im)[..., :3].astype(float); a = np.array(im)[..., 3].astype(float)
    a = np.clip((a - 40) / 160, 0, 1)                                         # drop haze, firm up the edge ramp
    lab, n = ndimage.label(a > 0.5)
    if n > 1:                                                                 # keep the aircraft (largest part + big pieces)
        sz = ndimage.sum(np.ones_like(a), lab, range(1, n + 1)); keep = np.isin(lab, [i + 1 for i, v in enumerate(sz) if v > 0.06 * sz.max()])
        a = a * ndimage.binary_dilation(keep, iterations=4)
    a = ndimage.grey_erosion(a, size=(2, 2)); a = ndimage.gaussian_filter(a, 0.6)
    core = (a > 0.97).astype(float)                                           # defringe: pull edge colour from the interior
    if core.sum() > 100:
        num = np.stack([ndimage.gaussian_filter(rgb[..., c] * core, 3) for c in range(3)], -1); den = ndimage.gaussian_filter(core, 3)[..., None]
        fill = np.where(den > 1e-3, num / np.maximum(den, 1e-3), rgb); edge = ((a > 0) & (a < 0.97))[..., None]
        rgb = np.where(edge, fill * 0.7 + rgb * 0.3, rgb)
    out = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a * 255]).astype(np.uint8), 'RGBA')
    bb = Image.fromarray((a * 255).astype(np.uint8)).point(lambda v: 255 if v > 30 else 0).getbbox(); return out.crop(bb)

def enhance(im, illus):
    if illus: return im
    rgb, al = im.convert('RGB'), im.split()[3]
    arr = np.array(rgb).astype(float); m = np.array(al) > 200
    if m.sum() > 200:                                                         # gentle levels stretch measured on the aircraft only
        lo, hi = np.percentile(arr[m], 0.7), np.percentile(arr[m], 99.5)
        st = np.clip((arr - lo) * 255 / max(hi - lo, 1), 0, 255); arr = arr * 0.45 + st * 0.55
    if m.sum() > 200:                                                         # consistent grade: neutralise colour casts, even out brightness
        mean = arr[m].mean(0); g = mean.mean()
        if np.ptp(mean) > 4: arr = arr * (1 + 0.6 * (g / np.maximum(mean, 1) - 1))
        lum = arr[m].mean(); arr = arr * (1 + 0.5 * (170 / max(lum, 1) - 1))
        arr = np.clip(arr, 0, 255)
    rgb = Image.fromarray(arr.astype(np.uint8)); rgb = ImageEnhance.Color(rgb).enhance(1.07)
    rgb = rgb.filter(ImageFilter.MedianFilter(3)) if min(im.size) < 260 else rgb
    rgb = rgb.filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=3))
    rgb.putalpha(al); return rgb

def fit(im, bw, bh, illus):
    s = min(bw / im.size[0], bh / im.size[1]); out = im.resize((max(1, int(im.size[0] * s)), max(1, int(im.size[1] * s))), Image.LANCZOS)
    if not illus:
        al = out.split()[3]; rgb = out.convert('RGB').filter(ImageFilter.UnsharpMask(radius=1.0 if s < 1 else 1.4, percent=45 if s < 1 else 60, threshold=2)); rgb.putalpha(al); out = rgb
    return out, s

def text_img(txt, f, fill, sx=1.0):
    b = f.getbbox(txt); im = Image.new('RGBA', (b[2] + 60, b[3] + 60), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((30 - b[0], 30 - b[1]), txt, font=f, fill=fill); im = im.crop(im.split()[3].getbbox())
    return im.resize((int(im.size[0] * sx), im.size[1]), Image.LANCZOS) if sx != 1 else im

def make(black, blue, items, out_png, rows=None, log=None):
    n = len(items); rows = rows or ([3, 3] if n == 6 else [4, 4] if n == 8 else [5, 5] if n == 10 else [5, 4, 4])
    c = Image.new('RGBA', (W, H), (255, 255, 255, 255))
    ft = ImageFont.truetype(FT, 300); a = text_img(black, ft, BLK, 1.2); b = text_img(blue, ft, BLUE, 1.2); gap = 80
    tw = a.size[0] + gap + b.size[0]; k = min(1.0, W * 0.92 / tw, 250 / a.size[1])
    a = a.resize((int(a.size[0] * k), int(a.size[1] * k)), Image.LANCZOS); b = b.resize((int(b.size[0] * k), int(b.size[1] * k)), Image.LANCZOS); gap = int(gap * k)
    x0 = (W - a.size[0] - gap - b.size[0]) // 2; y0 = 80; off = max(8, int(a.size[1] * 0.045))
    for im, x, y in ((a, x0, y0), (b, x0 + a.size[0] + gap, y0 + a.size[1] - b.size[1])):
        P = 30; sh = Image.new('RGBA', (im.size[0] + 2 * P, im.size[1] + 2 * P), (0, 0, 0, 0)); sa = Image.new('L', sh.size, 0)
        sa.paste(im.split()[3].point(lambda v: int(v * 0.30)), (P, P)); sh.putalpha(sa)
        c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)), (x + off - P, y + off - P)); c.alpha_composite(im, (x, y))
    top = y0 + a.size[1] + 40; bottom = H - 40; nr = len(rows)
    fs = 92 if nr == 2 else 72; fl = ImageFont.truetype(FL, fs); lab_h = int(fs * 1.25) + 34
    cw = (W - 120) / max(rows); maxh = (bottom - top) / nr - lab_h - 40
    pre = []
    for it in items:
        illus = any(t in it[0] for t in ILLUS)
        if len(it) > 2 and it[2] == 'photo': pre.append(None); continue
        im = enhance(clean(it[0]), illus); sb = min(cw * 0.92 / im.size[0], maxh / im.size[1])
        pre.append((im, illus, sb, float((np.array(im.split()[3]) > 128).sum()) * sb * sb))
    areas = sorted(p_[3] for p_ in pre if p_); target = areas[len(areas) // 2] * 1.05
    built, i = [], 0
    for cnt in rows:
        row = []
        for j in range(cnt):
            path, name = items[i][0], items[i][1]; illus = any(t in path for t in ILLUS)
            if len(items[i]) > 2 and items[i][2] == 'photo':
                ph = ImageOps.fit(Image.open(path).convert('RGB'), (int(maxh * 0.95), int(maxh * 0.8)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 50, 2)).convert('RGBA')
                mk = Image.new('L', ph.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, ph.size[0] - 1, ph.size[1] - 1), radius=40, fill=255); ph.putalpha(mk); im, sc = ph, 1
            else:
                im0, il, sb, ar = pre[i]; k = min(1.0, (target / ar) ** 0.5) if ar > 0 else 1.0
                im, sc = fit(im0, cw * 0.92 * k, maxh * k, il)
            if log is not None: log.append((name, round(sc, 2)))
            row.append((im, name)); i += 1
        built.append(row)
    heights = [max(im.size[1] for im, _ in row) + lab_h for row in built]
    gapv = max(20, (bottom - top - sum(heights)) / (nr + 1)); y = top + gapv
    for row, hgt in zip(built, heights):
        cnt = len(row); xoff = (W - cw * cnt) / 2; base = y + hgt - lab_h
        for j, (im, name) in enumerate(row):
            cx = xoff + cw * j + cw / 2; al = im.split()[3]
            P = 60; sh = Image.new('RGBA', (im.size[0] + 2 * P, im.size[1] + 2 * P), (0, 0, 0, 0))
            sa = Image.new('L', sh.size, 0); sa.paste(al.point(lambda v: int(v * 0.16)), (P, P)); sh.putalpha(sa)
            c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)), (int(cx - im.size[0] / 2 + 12 - P), int(base - im.size[1] + 22 - P)))
            c.alpha_composite(im, (int(cx - im.size[0] / 2), int(base - im.size[1])))
            lb = text_img(name, fl, BLK)
            if lb.size[0] > cw * 0.95: lb = lb.resize((int(cw * 0.95), int(lb.size[1] * cw * 0.95 / lb.size[0])), Image.LANCZOS)
            c.alpha_composite(lb, (int(cx - lb.size[0] / 2), int(base + 34)))
        y += hgt + gapv
    img = c.convert('RGB'); img.save(out_png, optimize=True)
    jp = out_png.replace('_4K.png', '_YouTube.jpg'); q = 95
    while True:                                                               # YouTube thumbnail upload limit is 2 MB
        img.save(jp, quality=q, subsampling=0); import os
        if os.path.getsize(jp) < 1_950_000 or q <= 80: break
        q -= 3
    return jp, q

NAMES = {'passenger': 'Passenger_Plane_Types', 'giants': 'Eight_Giants', 'jets': 'Eight_Jets', 'wings': 'Strange_Wings', 'nuclear': 'Nuclear_Machines'}
if __name__ == '__main__':
    T = f'{R}/types'
    for k in (sys.argv[1:] or NAMES):
        bl, vi, it, _ = SETS[k]; it = list(it)
        H_ = f'{R}/hq/cut'; G_ = f'{R}/giants'; J_ = f'{R}/jets'
        if k == 'passenger':
            it[0] = (f'{T}/tcut/isl_sky.png', 'Commuter'); it[3] = (f'{H_}/e175_delta.png', 'Regional Jet'); it[7] = (f'{H_}/b777_sq.png', 'Wide-Body'); it[8] = (f'{H_}/b747_qf_side.png', 'Jumbo')
            it[9] = (f'{H_}/a3501000_b.png', 'Ultra-Long-Range'); it[11] = (f'{H_}/conc_af.png', 'Supersonic')
        if k == 'giants':
            it[1] = (f'{H_}/ant20_side.png', 'ANT-20'); it = [it[i] for i in (0, 1, 3, 4, 6, 7)]
        if k == 'wings':
            it[0] = (f'{T}/tcut/a321_fly.png', 'Swept'); it[3] = (f'{R}/tcirc/f14_above.png', 'Swing'); it = [it[i] for i in (0, 1, 3, 4, 5, 7)]
        if k == 'nuclear': it = it[:6]
        log = []; jp, q = make(bl, vi, it, f'/home/user/Thumbnails_4K/{NAMES[k]}_Thumbnail_4K.png', log=log)
        print(k, jp, 'q', q, 'upscaled:', [n for n, s in log if s > 1.05])
