"""Style engine: white-canvas 'visual equation' explainer renderer (reference-style).
Visual script = list of events; each event is triggered by a cue phrase located in the
voiceover's word timestamps (searched sequentially), or by an absolute time."""
import os, re, json, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

J = '/tmp/claude-0/s/068610786061/scratchpad/jets'
W, H, FPS = 1920, 1080, 30
INTER = '/usr/share/fonts/opentype/inter/'
F_IT, F_REG, F_SB, F_BD = INTER + 'Inter-Italic.otf', INTER + 'Inter-Regular.otf', INTER + 'Inter-SemiBold.otf', INTER + 'Inter-Bold.otf'
_fc = {}
def font(p, s):
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]

# ---------------- assets ----------------
_ic = {}
def img(k, bw=False):
    if (k, bw) in _ic: return _ic[(k, bw)]
    p = f'{J}/img/{k}.jpg' if os.path.exists(f'{J}/img/{k}.jpg') else f'{J}/img/{k}.png'
    im = ImageOps.exif_transpose(Image.open(p))
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); im = Image.alpha_composite(bg, im)
    im = im.convert('RGB')
    if bw: im = ImageOps.grayscale(im).convert('RGB')
    if k.startswith('flag_'):  # thin outline so white areas of flags don't vanish into the canvas
        im = ImageOps.expand(im.crop((2, 2, im.size[0] - 2, im.size[1] - 2)), border=2, fill=(200, 200, 200))
    _ic[(k, bw)] = im
    return im
def exists(k): return os.path.exists(f'{J}/img/{k}.jpg') or os.path.exists(f'{J}/img/{k}.png')
def emo(code): return Image.open(f'{J}/emo/{code}.png').convert('RGBA')

# ---------------- items (w, h, draw) ----------------
def I(k, h=None, w=None, bw=False, crop=None):
    im = img(k, bw)
    if crop:  # crop as fractions (l,t,r,b)
        iw, ih = im.size; im = im.crop((int(crop[0] * iw), int(crop[1] * ih), int(crop[2] * iw), int(crop[3] * ih)))
    iw, ih = im.size
    s = min(w / iw, h / ih) if (h and w) else (h / ih if h else w / iw)
    r = im.resize((max(1, int(iw * s)), max(1, int(ih * s))), Image.LANCZOS)
    return ['img', r.size[0], r.size[1], lambda c, x, y: c.paste(r, (x, y))]

def T(s, size=110, fp=F_IT, color=(0, 0, 0), strike=False):
    lines = s.split('\n'); f = font(fp, size)
    bbs = [f.getbbox(l) for l in lines]; lh = int(size * 1.22)
    w = max(b[2] - b[0] for b in bbs); h = lh * (len(lines) - 1) + (bbs[-1][3] - bbs[0][1] if len(lines) == 1 else size)
    if len(lines) == 1: h = bbs[0][3] - bbs[0][1]
    def d(c, x, y):
        dr = ImageDraw.Draw(c)
        for i, (l, b) in enumerate(zip(lines, bbs)):
            dr.text((x + (w - (b[2] - b[0])) // 2 - b[0], y + i * lh - bbs[0][1]), l, font=f, fill=color)
        if strike: dr.line([(x + w * 0.4, y - h * 0.2), (x + w * 0.6, y + h * 1.2)], fill=(0, 0, 0), width=max(6, size // 12))
    return ['text', w, h, d]
def S(s, size=130): return T(s, size, F_REG)

def E(code, size=200):
    e = emo(code).resize((size, size), Image.LANCZOS)
    return ['emo', size, size, lambda c, x, y: c.paste(e, (x, y), e)]

def A(kind, w=210):
    if kind == 'curve':
        h = int(w * 0.45); col = (91, 192, 232)
        def d(c, x, y):
            dr = ImageDraw.Draw(c)
            pts = [((1 - t) ** 2 * x + 2 * (1 - t) * t * (x + w / 2) + t * t * (x + w),
                    (1 - t) ** 2 * (y + h * .75) + 2 * (1 - t) * t * (y - h * .35) + t * t * (y + h)) for t in np.linspace(0, 1, 40)]
            dr.line(pts, fill=col, width=7, joint='curve'); ex, ey = pts[-1]; px, py = pts[-4]; a = math.atan2(ey - py, ex - px)
            for da in (2.6, -2.6): dr.line([(ex, ey), (ex + 34 * math.cos(a + da), ey + 34 * math.sin(a + da))], fill=col, width=7)
        return ['arrow', w, h, d]
    if kind == 'right':
        h = 60; col = (31, 111, 168)
        def d(c, x, y):
            dr = ImageDraw.Draw(c); m = y + h / 2
            dr.line([(x, m), (x + w - 10, m)], fill=col, width=12); dr.polygon([(x + w, m), (x + w - 42, m - 28), (x + w - 42, m + 28)], fill=col)
        return ['arrow', w, h, d]
    # vertical arrows: down (red) / up (blue) / downb (blue)
    hh = int(w * 1.35); col = {'down': (232, 52, 72), 'up': (78, 172, 236), 'downb': (78, 172, 236)}[kind]
    def d(c, x, y):
        dr = ImageDraw.Draw(c); cx = x + w / 2; t = w * .24
        if kind in ('down', 'downb'):
            dr.line([(cx, y), (cx, y + hh - t)], fill=col, width=int(t))
            dr.line([(x + t / 2, y + hh - w / 2 - t / 2), (cx, y + hh - t / 3), (x + w - t / 2, y + hh - w / 2 - t / 2)], fill=col, width=int(t), joint='curve')
        else:
            dr.line([(cx, y + hh), (cx, y + t)], fill=col, width=int(t))
            dr.line([(x + t / 2, y + w / 2 + t / 2), (cx, y + t / 3), (x + w - t / 2, y + w / 2 + t / 2)], fill=col, width=int(t), joint='curve')
    return ['arrow', w, hh, d]

def badge(c, kind, cx, cy, r):
    dr = ImageDraw.Draw(c)
    if kind == 'x':
        red = (215, 25, 45); lw = max(6, int(r * .17))
        if r <= 110: dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
        dr.ellipse([cx - r, cy - r, cx + r, cy + r], outline=red, width=lw); k = r * .45
        dr.line([(cx - k, cy - k), (cx + k, cy + k)], fill=red, width=int(lw * 1.5)); dr.line([(cx - k, cy + k), (cx + k, cy - k)], fill=red, width=int(lw * 1.5))
    else:
        dr.ellipse([cx - r - 5, cy - r - 5, cx + r + 5, cy + r + 5], fill=(255, 255, 255)); dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(60, 176, 67))
        dr.line([(cx - r * .45, cy + r * .02), (cx - r * .12, cy + r * .35), (cx + r * .5, cy - r * .35)], fill=(255, 255, 255), width=int(r * .22), joint='curve')

STATE = {'label': None}
def label(c):
    if STATE['label']: ImageDraw.Draw(c).text((40, 26), STATE['label'], font=font(F_IT, 60), fill=(0, 0, 0))

def row(items, cy=580, gap=48, badges=(), above=(), below=(), lab=True):
    """items: list of item lists. badges: (idx, 'x'|'ok', pos, r). above/below: (idx, text, size)."""
    tot = sum(i[1] for i in items) + gap * (len(items) - 1)
    Wc = max(W, tot + 120); Hc = int(H * Wc / W); cy = int(cy * Wc / W)
    c = Image.new('RGB', (Wc, Hc), 'white')
    x = (Wc - tot) // 2; boxes = []
    for it in items:
        y = int(cy - it[2] / 2); it[3](c, x, y); boxes.append((x, y, it[1], it[2])); x += it[1] + gap
    for (i, txt, size) in above:
        bx, by, bw, bh = boxes[i]; t = T(txt, size); t[3](c, bx + (bw - t[1]) // 2, by - t[2] - 30)
    for (i, txt, size) in below:
        bx, by, bw, bh = boxes[i]; t = T(txt, size); t[3](c, bx + (bw - t[1]) // 2, by + bh + 26)
    for (i, kind, pos, r) in badges:
        bx, by, bw, bh = boxes[i]
        cxp, cyp = {'tr': (bx + bw - r * .6, by + r * .6), 'c': (bx + bw / 2, by + bh / 2), 'r': (bx + bw, by + bh / 2),
                    'br': (bx + bw - r * .5, by + bh - r * .5), 'tc': (bx + bw / 2, by + r * .4), 'rr': (bx + bw + r + 6, by + bh / 2)}[pos]
        badge(c, kind, cxp, cyp, r)
    if Wc > W: c = c.resize((W, H), Image.LANCZOS)
    if lab: label(c)
    return c

def grid(keys, cols=2, cell=(560, 380), gap=14, badges=()):
    """collage of photos (2-up / 2x2) with white gutters, returned as an item"""
    rows_ = (len(keys) + cols - 1) // cols; cw, ch = cell
    canvas = Image.new('RGB', (cols * cw + (cols - 1) * gap, rows_ * ch + (rows_ - 1) * gap), 'white')
    for i, k in enumerate(keys):
        im = img(k); iw, ih = im.size; s = max(cw / iw, ch / ih); r = im.resize((int(iw * s) + 1, int(ih * s) + 1), Image.LANCZOS)
        r = r.crop(((r.size[0] - cw) // 2, (r.size[1] - ch) // 2, (r.size[0] - cw) // 2 + cw, (r.size[1] - ch) // 2 + ch))
        canvas.paste(r, ((i % cols) * (cw + gap), (i // cols) * (ch + gap)))
    return ['img', canvas.size[0], canvas.size[1], lambda c, x, y: c.paste(canvas, (x, y))]

def card(text, n, size=96):
    c = Image.new('RGB', (W, H), 'white'); f = font(F_IT, size)
    lines = text.split('\n'); shown = text[:n].split('\n'); lh = int(size * 1.3)
    y0 = 560 - (len(lines) * lh) // 2
    for i, l in enumerate(lines):
        b = f.getbbox(l); x = (W - (b[2] - b[0])) // 2 - b[0]
        if i < len(shown): ImageDraw.Draw(c).text((x, y0 + i * lh), shown[i], font=f, fill=(0, 0, 0))
    label(c); return c

# ---------------- hub ----------------
SS = 2
def hub_canvas(tiles, xed=(), cols=4):
    c = Image.new('RGB', (W * SS, H * SS), (247, 247, 247)); centers = []
    n = len(tiles); rows_ = (n + cols - 1) // cols
    cwid = W / cols; rh = 470
    for i, (k, name, crop) in enumerate(tiles):
        cx = int(cwid * (i % cols) + cwid / 2); cy = int(300 + rh * (i // cols)) if rows_ == 2 else 470
        it = I(k, h=250 * SS, w=430 * SS, crop=crop)
        x0, y0 = cx * SS - it[1] // 2, cy * SS - it[2] // 2; it[3](c, x0, y0)
        f = font(F_SB, 40 * SS); b = f.getbbox(name)
        ImageDraw.Draw(c).text((cx * SS - (b[2] - b[0]) // 2 - b[0], (cy + 150) * SS - b[1]), name, font=f, fill=(30, 30, 30))
        if i in xed: badge(c, 'x', x0 + it[1] - 34 * SS, y0 + 34 * SS, 54 * SS)
        centers.append((cx, cy + 20))
    return c, centers
def hub_frame(hc, center, s):
    cw, ch = W / s, H / s
    cx = min(max(center[0], cw / 2), W - cw / 2); cy = min(max(center[1], ch / 2), H - ch / 2)
    return hc.crop((int((cx - cw / 2) * SS), int((cy - ch / 2) * SS), int((cx + cw / 2) * SS), int((cy + ch / 2) * SS))).resize((W, H), Image.LANCZOS)
def ease(p): return 1 - (1 - p) ** 3

# ---------------- subscribe animation (original drawing, no YouTube assets) ----------------
def subscribe_frame(t):
    c = Image.new('RGB', (W, H), 'white'); dr = ImageDraw.Draw(c)
    bw_, bh_ = 620, 140; x0, y0 = (W - bw_ - 160) // 2, 470
    clicked = t > 0.9; bell = t > 1.6
    s = 1.0 if t > 0.25 else max(0.01, t / 0.25)
    if s < 1:
        bw2, bh2 = int(bw_ * s), int(bh_ * s); x0 += (bw_ - bw2) // 2; y0 += (bh_ - bh2) // 2
    else: bw2, bh2 = bw_, bh_
    col = (204, 0, 0) if clicked else (110, 110, 110)
    dr.rounded_rectangle([x0, y0, x0 + bw2, y0 + bh2], radius=int(14 * s), fill=col)
    if s >= 1:
        txt = 'SUBSCRIBED' if clicked else 'SUBSCRIBE'; f = font(F_BD, 72); b = f.getbbox(txt)
        dr.text((x0 + (bw_ - (b[2] - b[0])) // 2 - b[0], y0 + (bh_ - (b[3] - b[1])) // 2 - b[1]), txt, font=f, fill='white')
        bx = x0 + bw_ + 24; dr.rounded_rectangle([bx, y0, bx + 140, y0 + 140], radius=14, fill=(204, 0, 0) if bell else (225, 225, 225))
        e = emo('1f514').resize((96, 96), Image.LANCZOS); c.paste(e, (bx + 22, y0 + 22), e)
        # cursor
        cx_, cy_ = (x0 + bw_ - 120, y0 + 95) if t < 1.3 else (bx + 95, y0 + 100)
        pts = [(cx_, cy_), (cx_, cy_ + 64), (cx_ + 17, cy_ + 48), (cx_ + 30, cy_ + 76), (cx_ + 40, cy_ + 71), (cx_ + 28, cy_ + 44), (cx_ + 50, cy_ + 44)]
        dr.polygon(pts, fill='white', outline='black', width=4)
    return c

# ---------------- timeline helpers ----------------
def norm(w): return re.sub(r"[^a-z0-9]", '', w.lower())
class Cues:
    def __init__(self, words_json):
        segs = json.load(open(words_json)); self.w = []
        for s in segs:
            for (tok, a, b) in s['w']:
                n = norm(tok)
                if n: self.w.append((n, a, b, tok))
        self.p = 0
    def find(self, phrase):
        """match on the concatenated normalized word stream, so token splits like 'XF' '-108' don't matter"""
        if not hasattr(self, 'cat'):
            self.cat = ''; self.own = []
            for k, w in enumerate(self.w): self.cat += w[0]; self.own += [k] * len(w[0])
            self.wstart = {}
            pos = 0
            for k, w in enumerate(self.w): self.wstart[k] = pos; pos += len(w[0])
        q = ''.join(norm(t) for t in phrase.split())
        pos = self.wstart.get(self.p, len(self.cat))
        while True:
            m = self.cat.find(q, pos)
            if m < 0: raise KeyError(f'cue not found after word {self.p}: {phrase!r} (context: {" ".join(x[3] for x in self.w[self.p:self.p+12])})')
            if self.wstart[self.own[m]] == m: break   # must start on a word boundary
            pos = m + 1
        a, b = self.own[m], self.own[m + len(q) - 1]
        self.p = a + 1
        return self.w[a][1], self.w[b][2]
    def end_of(self, phrase):  # time at end of a phrase, without moving far
        p = self.p; s, e = self.find(phrase); self.p = p; return e
