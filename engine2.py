"""Style Pattern 2 engine: white canvas, Comic-style captions revealed word by word,
fade-ins from white, slide-left when a second element arrives, hand-drawn red arrows/circles,
chapter intro cards with cut-out subject. All timings measured from the sample (see blueprint)."""
import os, math, random, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

J = '/tmp/claude-0/s/068610786061/scratchpad/jets'
FD = '/tmp/claude-0/s/068610786061/scratchpad/fonts/'
W, H, FPS = 1920, 1080, 30
RED, BLK = (255, 0, 0), (6, 6, 6)   # pure red, from the user's colour sample
FB, FI = FD + 'ComicRelief-Bold.ttf', FD + 'ComicNeue-BoldItalic.ttf'
LEAD, WFADE, FADE, SLIDE = 0.2, 0.15, 0.4, 0.3
_f = {}
def font(p, s):
    if (p, s) not in _f: _f[(p, s)] = ImageFont.truetype(p, s)
    return _f[(p, s)]
def ease_out(p): p = min(max(p, 0), 1); return 1 - (1 - p) ** 3
def ease_io(p): p = min(max(p, 0), 1); return p * p * (3 - 2 * p)

_ic = {}
def photo(k, box):
    key = (k, box)
    if key in _ic: return _ic[key]
    p = f'{J}/img/{k}.jpg' if os.path.exists(f'{J}/img/{k}.jpg') else f'{J}/img/{k}.png'
    im = ImageOps.exif_transpose(Image.open(p)).convert('RGBA')
    crop = CROP.get(k)
    if crop: iw, ih = im.size; im = im.crop((int(crop[0] * iw), int(crop[1] * ih), int(crop[2] * iw), int(crop[3] * ih)))
    s = min(box[0] / im.size[0], box[1] / im.size[1])
    im = im.resize((int(im.size[0] * s), int(im.size[1] * s)), Image.LANCZOS)
    _ic[key] = im; return im
def cutout(k, box):
    key = ('cut', k, box)
    if key in _ic: return _ic[key]
    im = Image.open(f'{J}/cut/{k}.png').convert('RGBA'); iw, ih = im.size
    im = im.crop((int(iw * .025), int(ih * .025), int(iw * .975), int(ih * .975)))
    from scipy import ndimage
    al = np.array(im.split()[3]); lab, n = ndimage.label(al > 60)
    if n > 1:  # keep the largest blob (the aircraft), drop stray bits of background
        big = np.argmax(ndimage.sum(np.ones_like(al), lab, range(1, n + 1))) + 1
        keep = ndimage.binary_dilation(lab == big, iterations=3); al = np.where(keep, al, 0).astype(np.uint8); im.putalpha(Image.fromarray(al))
    a = im.split()[3].point(lambda v: 255 if v > 40 else 0); im = im.crop(a.getbbox())
    s = min(box[0] / im.size[0], box[1] / im.size[1])
    im = im.resize((int(im.size[0] * s), int(im.size[1] * s)), Image.LANCZOS)
    _ic[key] = im; return im
CROP = {}

def paste_a(c, im, x, y, a):
    if a <= 0: return
    if im.mode != 'RGBA': im = im.convert('RGBA')
    if a < 1:
        al = im.split()[3].point(lambda v: int(v * a)); im = im.copy(); im.putalpha(al)
    c.paste(im, (int(x), int(y)), im)

# ---------- caption text with *red* markup, word-by-word reveal ----------
def parse(markup):
    out = []; red = False
    for tok in markup.replace('*', ' * ').split():
        if tok == '*': red = not red; continue
        out.append((tok, red))
    return out
def layout_words(words, size, maxw):
    f = font(FB, size); sp = f.getlength(' '); lines = [[]]; lw = 0
    for w, r in words:
        wl = f.getlength(w)
        if lines[-1] and lw + sp + wl > maxw: lines.append([]); lw = 0
        lines[-1].append((w, r, wl)); lw += (sp if lw else 0) + wl
    return lines, f, sp
def draw_caption(c, markup, cx, y, size, maxw, times, t, extra_alpha=1.0, color=None):
    """times: list of reveal times per word (None = always shown)."""
    words = parse(markup); lines, f, sp = layout_words(words, size, maxw)
    d = ImageDraw.Draw(c); lh = int(size * 1.25); i = 0
    for li, line in enumerate(lines):
        tw = sum(x[2] for x in line) + sp * (len(line) - 1); x = cx - tw / 2
        for (w, r, wl) in line:
            a = 1.0 if times is None else min(1, max(0, (t - times[i]) / WFADE))
            a *= extra_alpha
            if a > 0:
                col = color or (RED if r else BLK)
                col = tuple(int(255 + (cc - 255) * a) for cc in col)
                d.text((x, y + li * lh), w, font=f, fill=col)
            x += wl + sp; i += 1
    return len(lines) * lh
def caption_h(markup, size, maxw):
    lines, f, sp = layout_words(parse(markup), size, maxw); return len(lines) * int(size * 1.25)
def word_times(markup, span):
    n = len(parse(markup)); a, b = span
    if n == 1: return [a - LEAD]
    return [a - LEAD + (b - a) * i / (n - 1) * 0.85 for i in range(n)]

# ---------- hand-drawn shapes ----------
def arrow_img(w=150, h=70, flip=False):
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    pts = [((1 - t) ** 2 * 6 + 2 * (1 - t) * t * w * .45 + t * t * (w - 10), (1 - t) ** 2 * h * .45 + 2 * (1 - t) * t * h * 1.05 + t * t * h * .2)
           for t in np.linspace(0, 1, 30)]
    d.line(pts, fill=RED + (255,), width=6, joint='curve')
    ex, ey = pts[-1]; px, py = pts[-5]; a = math.atan2(ey - py, ex - px)
    for da in (2.5, -2.5): d.line([(ex, ey), (ex + 24 * math.cos(a + da), ey + 24 * math.sin(a + da))], fill=RED + (255,), width=6)
    return c.transpose(Image.FLIP_LEFT_RIGHT) if flip else c
ARROW = arrow_img(); ARROW_L = arrow_img(flip=True)
def draw_circle(c, box, p):
    """hand-drawn ellipse around box (x0,y0,x1,y1), progress p 0..1 (draw-on, overshoots)."""
    if p <= 0: return
    x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    tot = 2 * math.pi * 1.08; n = max(2, int(80 * p)); a0 = math.radians(200)
    pts = []
    for i in range(n):
        th = a0 + tot * p * i / (n - 1); k = 1 + 0.05 * (th - a0) / tot
        pts.append((cx + rx * k * math.cos(th), cy + ry * k * math.sin(th) - 6 * (th - a0) / tot))
    ImageDraw.Draw(c).line(pts, fill=RED, width=7, joint='curve')

# ---------- scene model ----------
class Scene:
    """kind: 'content' | 'intro' | 'text'.  items: list of dicts appearing over time."""
    def __init__(self, t0, kind='content', **kw):
        self.t0 = t0; self.kind = kind; self.items = []; self.kw = kw
    def add(self, **it): self.items.append(it); return self

# slot geometry (1080p)
PAIR_BOX = (760, 520); SINGLE_BOX = (1120, 640); SIDE_BOX = (1060, 640)
CY = 560

def item_size(it, final_n, final_second_kind):
    if it['kind'] == 'img':
        box = PAIR_BOX if (final_n == 2 and final_second_kind == 'img') else (SIDE_BOX if final_n == 2 else SINGLE_BOX)
        return photo(it['key'], box)
    return None

def positions(n_vis, kinds, sizes):
    """centre x for each visible item"""
    if n_vis == 1: return [W / 2]
    if kinds[1] == 'img': return [W * 0.27, W * 0.73]
    lw = sizes[0].size[0] if sizes[0] else 900
    return [80 + lw / 2, (80 + lw + W) / 2]

def render_content(sc, t, label, icon):
    c = Image.new('RGB', (W, H), 'white')
    t = max(t, sc.t0)
    its = sc.items; n = len(its); kinds = [i['kind'] for i in its]
    sizes = [item_size(i, n, kinds[1] if n > 1 else None) for i in its]
    vis = [i for i in range(n) if i == 0 or t >= its[i]['t'] - LEAD]
    if not vis: vis = [0]
    # where is item 0? slides from centre to left when item 1 appears
    xs_final = positions(n, kinds, sizes) if n > 1 else [W / 2]
    if n > 1:
        t1 = its[1]['t'] - LEAD; p = ease_io((t - t1) / SLIDE)
        x0 = W / 2 + (xs_final[0] - W / 2) * p
    else: x0 = W / 2
    xs = [x0] + xs_final[1:]
    if n > 1:  # second element glides in from the right while fading (measured: ~300px@1080p, 0.3s)
        xs[1] += 260 * (1 - ease_io((t - (its[1]['t'] - LEAD)) / SLIDE))
    boxes = []
    for i in vis:
        it = its[i]; ta = sc.t0 if i == 0 else it['t'] - LEAD + 0.1
        a = ease_out((t - ta) / FADE) if i > 0 or True else 1
        if it['kind'] == 'img':
            im = sizes[i]; w_, h_ = im.size; x = xs[i] - w_ / 2; y = CY - h_ / 2
            paste_a(c, im, x, y, a); boxes.append((x, y, x + w_, y + h_))
            if it.get('cap'):
                draw_caption(c, it['cap'], xs[i], y + h_ + 22, 42, max(w_ + 80, 600), word_times(it['cap'], it['span']), t, a)
            if it.get('note'):
                nt, ntime = it['note']; na = ease_out((t - ntime + LEAD) / 0.3) * a
                if na > 0:
                    f = font(FI, 36); col = tuple(int(255 + (cc - 255) * na) for cc in RED)
                    ImageDraw.Draw(c).text((x + 4, y - 50), nt, font=f, fill=col)
            for (rel, ct) in it.get('circles', []):
                bx = (x + rel[0] * w_, y + rel[1] * h_, x + rel[2] * w_, y + rel[3] * h_)
                draw_circle(c, bx, ease_io((t - ct) / 0.6))
        elif it['kind'] == 'side':
            cx = xs[i]; y = CY - 140
            if it.get('icon'):
                ip = f'{J}/{it["icon"]}' if '/' in it['icon'] else f'{J}/emo_user/{it["icon"]}.png'
                ic = Image.open(ip).convert('RGBA'); ic.thumbnail((300, 220), Image.LANCZOS)
                paste_a(c, ic, cx - ic.size[0] / 2, y - 60 + (220 - ic.size[1]) / 2, a); y += 190
            else: y = CY - caption_h(it['cap'], 46, 560) / 2
            draw_caption(c, it['cap'], cx, y, 46, 560, word_times(it['cap'], it['span']), t, 1.0)
            if it.get('point'):  # red arrow pointing back at the photo
                paste_a(c, ARROW_L, cx - 330, y + 40, a)
        elif it['kind'] == 'text':
            hh = caption_h(it['cap'], 54, 1300)
            draw_caption(c, it['cap'], W / 2, CY - hh / 2, 54, 1300, word_times(it['cap'], it['span']), t, 1.0)
    # arrow between two photos
    if n > 1 and kinds[1] == 'img' and 1 in vis:
        a = ease_out((t - its[1]['t'] + LEAD - 0.1) / FADE)
        paste_a(c, ARROW, W / 2 - 75, CY - 20, a)
    header(c, label, icon, 1.0)
    return c

def header(c, label, icon, a):
    if label:
        f = font(FB, 66); b = f.getbbox(label); col = tuple(int(255 + (cc - 255) * a) for cc in BLK)
        ImageDraw.Draw(c).text(((W - (b[2] - b[0])) / 2 - b[0], 70), label, font=f, fill=col)
    if icon:
        paste_a(c, icon, 24, 52, a)

def render_intro(sc, t):
    c = Image.new('RGB', (W, H), 'white'); a = ease_out((t - sc.t0) / 0.33)
    kw = sc.kw; im = cutout(kw['cut'], (1000, 520)) if kw.get('cut') else photo(kw['key'], (1000, 520))
    paste_a(c, im, (W - im.size[0]) / 2, 520 - im.size[1] / 2, a)
    f = font(FB, 60); b = f.getbbox(kw['tag']); col = tuple(int(255 + (cc - 255) * a) for cc in RED)
    ImageDraw.Draw(c).text(((W - (b[2] - b[0])) / 2 - b[0], 830), kw['tag'], font=f, fill=col)
    header(c, kw['label'], None, a)
    return c

# ---------- roster hub + punch-in zoom (from pattern 1, restyled) ----------
SS = 2
def hub_canvas(tiles, cols=4):
    c = Image.new('RGB', (W * SS, H * SS), (247, 247, 247)); centers = []
    cw = W / cols
    for i, (k, name) in enumerate(tiles):
        cx = int(cw * (i % cols) + cw / 2); cy = int(300 + 470 * (i // cols))
        im = photo(k, (430 * SS, 250 * SS)).convert('RGB')
        x0, y0 = cx * SS - im.size[0] // 2, cy * SS - im.size[1] // 2; c.paste(im, (x0, y0))
        f = font(FB, 44 * SS); b = f.getbbox(name)
        ImageDraw.Draw(c).text((cx * SS - (b[2] - b[0]) // 2 - b[0], (cy + 145) * SS - b[1]), name, font=f, fill=BLK)
        centers.append((cx, cy + 20))
    return c, centers
def hub_frame(hc, center, s):
    cw, ch = W / s, H / s
    cx = min(max(center[0], cw / 2), W - cw / 2); cy = min(max(center[1], ch / 2), H - ch / 2)
    return hc.crop((int((cx - cw / 2) * SS), int((cy - ch / 2) * SS), int((cx + cw / 2) * SS), int((cy + ch / 2) * SS))).resize((W, H), Image.LANCZOS)
_hz = {}
def render_hub(hc, idx, t0, t):
    """idx None = static grid; else 0.3 s ease-out punch-in (~2.15x) toward tile idx."""
    if idx is None:
        if 'static' not in _hz: _hz['static'] = hub_frame(hc[0], (W / 2, H / 2), 1.0)
        return _hz['static']
    q = round(ease_out((t - t0) / 0.3), 2); key = (idx, q)
    if key not in _hz:
        cx, cy = hc[1][idx]; _hz[key] = hub_frame(hc[0], (W / 2 + (cx - W / 2) * q, H / 2 + (cy - H / 2) * q), 1 + 1.15 * q)
    return _hz[key]
