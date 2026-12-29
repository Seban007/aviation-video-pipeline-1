"""Style Pattern 2 engine: white canvas, Comic-style captions revealed word by word,
fade-ins from white, slide-left when a second element arrives, hand-drawn red arrows/circles,
chapter intro cards with cut-out subject. All timings measured from the sample (see blueprint)."""
import os, math, random, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

J = '/tmp/claude-0/s/068610786061/scratchpad/nuc'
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
        if out and all(ch in ',.!?:;' for ch in tok): out[-1] = (out[-1][0] + tok, out[-1][1]); continue
        out.append((tok, red))
    return out
def layout_words(words, size, maxw):
    f = font(FB, size); sp = f.getlength(' '); lines = [[]]; lw = 0
    for w, r in words:
        wl = f.getlength(w)
        if lines[-1] and lw + sp + wl > maxw: lines.append([]); lw = 0
        lines[-1].append((w, r, wl)); lw += (sp if lw else 0) + wl
    return lines, f, sp
CHR = 0.035   # typewriter: seconds per character (Canva-style, letters appear instantly)
def draw_caption(c, markup, cx, y, size, maxw, times, t, extra_alpha=1.0, color=None, mode='type'):
    """Typewriter reveal. times: start time of each word (None = fully shown).
    Inside a word the letters are typed one by one; line layout is fixed so nothing shifts."""
    words = parse(markup); lines, f, sp = layout_words(words, size, maxw)
    d = ImageDraw.Draw(c); lh = int(size * 1.25); i = 0; n = len(words); off = 0
    for li, line in enumerate(lines):
        tw = sum(x[2] for x in line) + sp * (len(line) - 1); x = cx - tw / 2
        for (w, r, wl) in line:
            if times is None: k = len(w)
            elif isinstance(times, tuple) and mode == 'type':   # typewriter: (start, seconds per letter)
                k = max(0, min(len(w), int((t - times[0]) / times[1]) + 1 - off))
            elif isinstance(times, tuple):
                k = len(w); tot = times[1] * max(1, sum(len(x) for x, _ in words))
                if mode == 'flow':      # whole words, one after another, quick fade each
                    ws = times[0] + tot * i / max(1, n); wa = min(1, max(0, (t - ws) / 0.14))
                elif mode == 'fade':    # whole caption: invisible -> visible
                    wa = min(1, max(0, (t - times[0]) / 0.55))
                else:                   # fixed: appears complete
                    wa = 1.0 if t >= times[0] else 0.0
                if wa <= 0: k = 0
                ea = extra_alpha * wa
            else:
                gap = (times[i + 1] - times[i]) if i + 1 < n else 0.6
                step = min(CHR, max(gap, 0.05) * 0.9 / max(len(w), 1))
                k = 0 if t < times[i] else min(len(w), int((t - times[i]) / step) + 1)
            a_ = ea if (isinstance(times, tuple) and mode != 'type') else extra_alpha
            if k > 0 and a_ > 0:
                col = color or (RED if r else BLK)
                col = tuple(int(255 + (cc - 255) * a_) for cc in col)
                d.text((x, y + li * lh), w[:k], font=f, fill=col)
            x += wl + sp; i += 1; off += len(w)
    return len(lines) * lh
def type_text(c, text, xy, f, col, t0, t, step=0.04):
    k = 0 if t < t0 else min(len(text), int((t - t0) / step) + 1)
    if k: ImageDraw.Draw(c).text(xy, text[:k], font=f, fill=col)
def caption_h(markup, size, maxw):
    lines, f, sp = layout_words(parse(markup), size, maxw); return len(lines) * int(size * 1.25)
def flow_times(markup, span, appear):
    """Caption types at one steady pace from the moment its line is spoken (or the item appears),
    finishing while the line is still being spoken. No pauses between words."""
    n = max(1, sum(len(w) for w, _ in parse(markup))); a, b = span
    start = max(a - 0.12, appear)
    dur = min(max((b - a) * 0.85, 0.35), n * 0.12)
    if start > b - 0.2: dur = min(dur, n * 0.03)        # line already spoken: type quickly
    dur = max(dur, n * 0.028)
    return (start, dur / n)
SPOKEN = []   # [(normalised word, start)] set by the build script
import re as _re
def _n(w): return _re.sub(r"[^a-z0-9]", '', w.lower())
_wt = {}
def word_times(markup, span):
    key = (markup, span)
    if key in _wt: return _wt[key]
    ws = [_n(w) for w, _ in parse(markup)]; n = len(ws); a, b = span
    lin = [a - LEAD] if n == 1 else [a - LEAD + (b - a) * i / (n - 1) * 0.85 for i in range(n)]
    sp_ = [(w, s) for (w, s) in SPOKEN if a - 0.05 <= s <= b + 0.05]
    anch = {}; j = 0
    for i, w in enumerate(ws):   # anchor caption words to the moment they are actually spoken
        for jj in range(j, len(sp_)):
            if w and len(w) > 2 and sp_[jj][0] == w: anch[i] = sp_[jj][1] - LEAD; j = jj + 1; break
    out = []
    for i in range(n):
        if i in anch: out.append(anch[i]); continue
        lo = max([k for k in anch if k < i], default=None); hi = min([k for k in anch if k > i], default=None)
        if lo is None and hi is None: out.append(lin[i])
        elif lo is None: out.append(min(lin[i], anch[hi] - 0.12 * (hi - i)))
        elif hi is None: out.append(max(lin[i], anch[lo] + 0.12 * (i - lo)))
        else: out.append(anch[lo] + (anch[hi] - anch[lo]) * (i - lo) / (hi - lo))
    if out: out[0] = min(out[0], a - LEAD + 0.5)   # never leave the screen empty for long
    for i in range(1, n): out[i] = max(out[i], out[i - 1] + 0.06)
    _wt[key] = out; return out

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
    if it['kind'] in ('img', 'mg'):
        box = PAIR_BOX if (final_n == 2 and final_second_kind in ('img', 'mg')) else (SIDE_BOX if final_n == 2 else SINGLE_BOX)
        if it['kind'] == 'mg': return Image.new('RGBA', it.get('box') or box)
        return photo(it['key'], box)
    return None

def positions(n_vis, kinds, sizes):
    """centre x for each visible item"""
    if n_vis == 1: return [W / 2]
    if kinds[1] in ('img', 'mg'): return [W * 0.27, W * 0.73]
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
        if it['kind'] in ('img', 'mg'):
            im = sizes[i]
            if it['kind'] == 'mg': im = it['fn'](t - (sc.t0 if i == 0 else it['t'] - LEAD), im.size)
            w_, h_ = im.size; x = xs[i] - w_ / 2; y = CY - h_ / 2
            paste_a(c, im, x, y, a); boxes.append((x, y, x + w_, y + h_))
            if it.get('cap'):
                draw_caption(c, it['cap'], xs[i], y + h_ + 22, 42, max(w_ + 80, 600), flow_times(it['cap'], it['span'], ta - 0.1), t, a, mode=it.get('style', 'type'))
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
            draw_caption(c, it['cap'], cx, y, 46, 560, flow_times(it['cap'], it['span'], ta - 0.1), t, 1.0, mode=it.get('style', 'type'))
            if it.get('point'):  # red arrow pointing back at the photo
                paste_a(c, ARROW_L, cx - 330, y + 40, a)
        elif it['kind'] == 'text':
            if any(its[j]['kind'] == 'text' for j in vis if j > i): continue   # newer line replaces older one, never overlap
            hh = caption_h(it['cap'], 54, 1300)
            draw_caption(c, it['cap'], W / 2, CY - hh / 2, 54, 1300, flow_times(it['cap'], it['span'], ta - 0.1), t, 1.0, mode=it.get('style', 'type'))
    # arrow between two photos
    if n > 1 and kinds[1] in ('img', 'mg') and 1 in vis:
        a = ease_out((t - its[1]['t'] + LEAD - 0.1) / FADE)
        paste_a(c, ARROW, W / 2 - 75, CY - 20, a)
    header(c, label, icon, 1.0)
    return c

ICON_BOX = (250, 125)
def header(c, label, icon, a):
    if label:
        f = font(FB, 66); b = f.getbbox(label); col = tuple(int(255 + (cc - 255) * a) for cc in BLK)
        ImageDraw.Draw(c).text(((W - (b[2] - b[0])) / 2 - b[0], 70), label, font=f, fill=col)
    if icon:
        paste_a(c, icon, 40 + (ICON_BOX[0] - icon.size[0]) / 2, 104 - icon.size[1] / 2, a)

def render_intro(sc, t):
    c = Image.new('RGB', (W, H), 'white'); a = ease_out((t - sc.t0) / 0.33)
    kw = sc.kw; im = cutout(kw['cut'], (1000, 520)) if kw.get('cut') else photo(kw['key'], (1000, 520))
    paste_a(c, im, (W - im.size[0]) / 2, 520 - im.size[1] / 2, a)
    f = font(FB, 66); b = f.getbbox(kw['label'])
    type_text(c, kw['label'], ((W - (b[2] - b[0])) / 2 - b[0], 70), f, BLK, sc.t0, t, 0.035)
    f = font(FB, 60); b = f.getbbox(kw['tag'])
    type_text(c, kw['tag'], ((W - (b[2] - b[0])) / 2 - b[0], 830), f, RED, sc.t0 + 0.25, t, 0.03)
    return c

# ---------- roster hub + punch-in zoom (from pattern 1, restyled) ----------
SS = 2
def hub_canvas(tiles, cols=4):
    c = Image.new('RGB', (W * SS, H * SS), (247, 247, 247)); centers = []; rects = []
    cw = W / cols; tw = int(cw * 0.86); th = int(tw * 0.58); rows = (len(tiles) + cols - 1) // cols
    fs = int(44 * tw / 430); lab = int(th / 2 + 20 + fs * 0.5); rowh = th + lab + 70
    top = (H - rows * rowh) / 2 + th / 2 + 25
    for i, (k, name) in enumerate(tiles):
        cx = int(cw * (i % cols) + cw / 2); cy = int(top + rowh * (i // cols))
        im = photo(k, (tw * SS, th * SS)).convert('RGB')
        x0, y0 = cx * SS - im.size[0] // 2, cy * SS - im.size[1] // 2; c.paste(im, (x0, y0))
        rects.append((cx - im.size[0] / SS / 2, cy - th / 2, cx + im.size[0] / SS / 2, cy + lab + fs * 0.75))
        f = font(FB, fs * SS); bb = f.getbbox(name)
        ImageDraw.Draw(c).text((cx * SS - (bb[2] - bb[0]) // 2 - bb[0], (cy + lab) * SS - bb[1]), name, font=f, fill=BLK)
        centers.append((cx, cy + 20))
    return c, centers, rects
def hub_frame(hc, center, s):
    cw, ch = W / s, H / s
    cx = min(max(center[0], cw / 2), W - cw / 2); cy = min(max(center[1], ch / 2), H - ch / 2)
    return hc.crop((int((cx - cw / 2) * SS), int((cy - ch / 2) * SS), int((cx + cw / 2) * SS), int((cy + ch / 2) * SS))).resize((W, H), Image.LANCZOS)
_hz = {}
HUB_BG = (247, 247, 247)
ZOOM_S, ZOOM_T = 2.6, 0.5   # final zoom, zoom-in time (s); then the tile holds, name + tag on screen
def zoom_frame(hc, idx, q):
    """Zoom toward tile idx (unclamped, so the tile ends dead centre); other tiles fade out."""
    c, centers, rects = hc; x0, y0, x1, y1 = rects[idx]
    zs = 820 / (y1 - y0); tx, ty = (x0 + x1) / 2, y0 + (y1 - y0) * 0.57   # tile+name fill the upper part, room for the tag
    s = 1 + (zs - 1) * q; ccx = W / 2 + (tx - W / 2) * q; ccy = H / 2 + (ty - H / 2) * q
    cw, ch = W / s, H / s; bx0, by0 = (ccx - cw / 2) * SS, (ccy - ch / 2) * SS; bx1, by1 = bx0 + cw * SS, by0 + ch * SS
    reg = Image.new('RGB', (int(bx1 - bx0), int(by1 - by0)), HUB_BG)
    cx0, cy0, cx1, cy1 = max(0, int(bx0)), max(0, int(by0)), min(c.size[0], int(bx1)), min(c.size[1], int(by1))
    reg.paste(c.crop((cx0, cy0, cx1, cy1)), (cx0 - int(bx0), cy0 - int(by0)))
    fr = reg.resize((W, H), Image.LANCZOS)
    if q <= 0: return fr
    faded = Image.blend(fr, Image.new('RGB', (W, H), HUB_BG), min(1, q * 1.15))
    m = Image.new('L', (W, H), 0); sx = lambda v: (v - ccx) * s + W / 2; sy = lambda v: (v - ccy) * s + H / 2
    ImageDraw.Draw(m).rectangle([sx(x0 - 20), sy(y0 - 12), sx(x1 + 20), sy(y1 + 8)], fill=255)
    return Image.composite(fr, faded, m)
def fade_frame(hc, idx, q):
    """Static grid where every tile except idx fades away."""
    c, centers, rects = hc; x0, y0, x1, y1 = rects[idx]
    fr = hub_frame(c, (W / 2, H / 2), 1.0); faded = Image.blend(fr, Image.new('RGB', (W, H), HUB_BG), q)
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rectangle([x0 - 10, y0 - 8, x1 + 10, y1 + 6], fill=255)
    return Image.composite(fr, faded, m)
def render_hub(hc, idx, t0, t, tag=None, fade=False):
    if fade:
        q = round(ease_io((t - t0) / 1.6), 2); key = ('f', idx, q)
        if key not in _hz: _hz[key] = fade_frame(hc, idx, q)
        return _hz[key]
    """idx None = static grid; else zoom into tile idx, hold it with its name, type the red tag under it."""
    if idx is None:
        if 'static' not in _hz: _hz['static'] = hub_frame(hc[0], (W / 2, H / 2), 1.0)
        return _hz['static']
    q = round(ease_io((t - t0) / ZOOM_T), 2); key = (idx, q)
    if key not in _hz: _hz[key] = zoom_frame(hc, idx, q)
    fr = _hz[key]
    if tag and t >= t0 + ZOOM_T + 0.1:
        fr = fr.copy(); f = font(FB, 64); b = f.getbbox(tag)
        type_text(fr, tag, ((W - (b[2] - b[0])) / 2 - b[0], 935), f, RED, t0 + ZOOM_T + 0.1, t, 0.035)
    return fr

def tidy(SC, END, min_scene=1.8, min_item=1.2):
    """Retention rule for every video: no text/image that flashes by.
    Drops content scenes shorter than min_scene (previous shot simply stays) and
    items that would appear less than min_item before their scene ends."""
    i = 0
    while i < len(SC):
        s = SC[i]; e = SC[i + 1].t0 if i + 1 < len(SC) else END
        if s.kind != 'hub' and i > 0 and e - s.t0 < min_scene: SC.pop(i); continue
        s.items[1:] = [it for it in s.items[1:] if e - (it['t'] - LEAD) >= min_item]
        i += 1
    return SC
