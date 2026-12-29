"""Grid thumbnails (no circles): white bg, wide heavy black+violet headline, cut-out planes with soft shadow, bold Comic labels."""
import sys
sys.path.insert(0, '/tmp/claude-0/s/068610786061/scratchpad/circ')
from circ_thumb import *

def tile(item, bw, bh):
    path, mode = item[0], (item[2] if len(item) > 2 else 'cut')
    if mode == 'photo':
        ph = ImageOps.fit(Image.open(path).convert('RGB'), (int(bh * 0.95), int(bh * 0.8)), Image.LANCZOS).convert('RGBA')
        m = Image.new('L', ph.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, ph.size[0] - 1, ph.size[1] - 1), radius=int(bh * 0.12), fill=255); ph.putalpha(m); return ph
    im = load(path); s = min(bw / im.size[0], bh / im.size[1])
    return im.resize((max(1, int(im.size[0] * s)), max(1, int(im.size[1] * s))), Image.LANCZOS)

def make_grid(black, violet, items, out, rows=None):
    n = len(items); rows = rows or ([4, 4] if n == 8 else [5, 5] if n == 10 else [5, 4, 4])
    c = Image.new('RGBA', (W, H), 'white')
    BLUE = (0, 11, 251)
    ft = ImageFont.truetype(FT, 96 * SS); a = text_img(black, ft, BLK, 1.24); b = text_img(violet, ft, BLUE, 1.24); gap = 30 * SS
    tw = a.size[0] + gap + b.size[0]
    if tw > W * 0.93:
        k = W * 0.93 / tw; a = a.resize((int(a.size[0] * k), int(a.size[1] * k))); b = b.resize((int(b.size[0] * k), int(b.size[1] * k))); gap = int(gap * k)
    x0 = (W - a.size[0] - gap - b.size[0]) // 2; y0 = 28 * SS
    off = max(4, int(a.size[1] * 0.06))
    for im, x, y in ((a, x0, y0), (b, x0 + a.size[0] + gap, y0 + a.size[1] - b.size[1])):
        sh = Image.new('RGBA', im.size, (125, 125, 125, 0)); sh.putalpha(im.split()[3].point(lambda v: int(v * 0.85)))
        c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(1.2 * SS)), (x + off, y + off))
        c.alpha_composite(im, (x, y))
    top = y0 + a.size[1] + 24 * SS; rh = (H - top - 12 * SS) / len(rows)
    fl = ImageFont.truetype(FL, (34 if len(rows) == 2 else 28) * SS)
    i = 0
    for r, cnt in enumerate(rows):
        cw = W / max(rows); xoff = (W - cw * cnt) / 2
        bw, bh = cw * 0.92, rh * (0.70 if len(rows) == 2 else 0.64)
        base = top + rh * r + bh + 2 * SS
        for j in range(cnt):
            it = items[i]; cx = xoff + cw * j + cw / 2
            im = tile(it, bw, bh)
            sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].point(lambda v: int(v * 0.2)))
            c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6 * SS)), (int(cx - im.size[0] / 2 + 5 * SS), int(base - im.size[1] + 9 * SS)))
            c.alpha_composite(im, (int(cx - im.size[0] / 2), int(base - im.size[1])))
            lb = text_img(it[1], fl, BLK)
            if lb.size[0] > cw * 0.94: lb = lb.resize((int(cw * 0.94), int(lb.size[1] * cw * 0.94 / lb.size[0])), Image.LANCZOS)
            c.alpha_composite(lb, (int(cx - lb.size[0] / 2), int(base + 10 * SS)))
            i += 1
    c.convert('RGB').resize((1280, 720), Image.LANCZOS).save(out, quality=95)

if __name__ == '__main__':
    for k in (sys.argv[1:] or SETS):
        bl, vi, it, out = SETS[k]; out = out.replace('_Circles.jpg', '_Blue.jpg'); make_grid(bl, vi, it, out); print(out)
