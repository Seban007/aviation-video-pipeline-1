"""Thumbnail in headline + cut-out grid style: white bg, 2-colour title, 13 planes with bold labels."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
T = '/tmp/claude-0/s/068610786061/scratchpad/types'
FT = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
SS = 2; W, H = 1280 * SS, 720 * SS
items = [('cut/isl_ill.png', 'Commuter'), ('tcut/sea_caravan.png', 'Seaplane'), ('tcut/atr_fly.png', 'Turboprop'), ('tcut/e175_fly.png', 'Regional Jet'), ('tcut/a320_lh.png', 'Narrow-Body'),
         ('tcut/a321_fly.png', 'Long-Range Narrow'), ('tcut/dc10_aa.png', 'Three-Engine'), ('tcut/b777_ua.png', 'Wide-Body'), ('tcut/b747_qantas.png', 'Jumbo'),
         ('tcut/a3501000.png', 'Ultra-Long-Range'), ('tcut/global_fly.png', 'Private Jet'), ('cut/conc_icon.png', 'Supersonic'), ('tcut/x48b.png', 'Blended Wing')]
rows = [items[0:5], items[5:9], items[9:13]]
def cond_text(txt, size, fill, squeeze=0.82):
    f = ImageFont.truetype(FT, size); b = f.getbbox(txt)
    im = Image.new('RGBA', (b[2] + 20, b[3] + 20), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10 - b[0], 10 - b[1]), txt, font=f, fill=fill)
    im = im.crop(im.split()[3].getbbox()); return im.resize((int(im.size[0] * squeeze), im.size[1]), Image.LANCZOS)
def load(p):
    im = Image.open(f'{T}/{p}').convert('RGBA'); a = im.split()[3].point(lambda v: 255 if v > 60 else 0)
    im.putalpha(Image.composite(im.split()[3], Image.new('L', im.size, 0), a.filter(ImageFilter.MaxFilter(3))))
    return im.crop(a.getbbox())
c = Image.new('RGBA', (W, H), 'white')
# headline
a = cond_text('PASSENGER', 118 * SS, (8, 8, 8)); b = cond_text('PLANES', 118 * SS, (255, 0, 0)); gap = 26 * SS
x0 = (W - a.size[0] - gap - b.size[0]) // 2; y0 = 26 * SS
c.alpha_composite(a, (x0, y0)); c.alpha_composite(b, (x0 + a.size[0] + gap, y0 + a.size[1] - b.size[1]))
top = y0 + a.size[1] + 22 * SS
rowh = (H - top - 10 * SS) / 3
for r, row in enumerate(rows):
    n = len(row); cw = W / n if n == 5 else (W - 120 * SS) / n; xoff = 0 if n == 5 else 60 * SS
    bw, bh = (cw * 0.9, rowh * 0.66)
    base = top + rowh * r + bh + 4 * SS
    for i, (p, name) in enumerate(row):
        im = load(p); s = min(bw / im.size[0], bh / im.size[1]); im = im.resize((int(im.size[0] * s), int(im.size[1] * s)), Image.LANCZOS)
        cx = xoff + cw * i + cw / 2
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].point(lambda v: int(v * 0.18)))
        c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6 * SS)), (int(cx - im.size[0] / 2 + 4 * SS), int(base - im.size[1] + 8 * SS)))
        c.alpha_composite(im, (int(cx - im.size[0] / 2), int(base - im.size[1])))
        lb = cond_text(name, 30 * SS, (10, 10, 10), 0.92)
        if lb.size[0] > cw * 0.9: lb = lb.resize((int(cw * 0.9), int(lb.size[1] * cw * 0.9 / lb.size[0])), Image.LANCZOS)
        c.alpha_composite(lb, (int(cx - lb.size[0] / 2), int(base + 8 * SS)))
c.convert('RGB').resize((1280, 720), Image.LANCZOS).save(sys.argv[1], quality=95)
