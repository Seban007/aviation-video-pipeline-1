"""Nuclear-video motion graphics (same rules: black outline, pure red accent, transparent bg,
0.25-1.5 s of motion then hold). fn(tl, size) -> RGBA."""
import math
from PIL import Image, ImageDraw
from engine3 import RED, BLK, FB, font, ease_io, ease_out
from mg import _canvas, _done, _clip, _ramp, SS, counter, timeline
GREY, ICE, BLUE = (70, 70, 74), (214, 232, 242), (60, 130, 220)
def _txt(d, xy, s, size, col=BLK, a=255, anchor='mm'):
    d.text(xy, s, font=font(FB, int(size * SS)), fill=col + (int(a),), anchor=anchor)
def _lw(): return 6 * SS

def under_ice(t0=0.3, dur=2.2):
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; p = _ramp(tl, t0, dur)
        top = [(0, 0)] + [(W * i / 24, H * (0.30 + 0.035 * math.sin(i * 1.7) + 0.02 * math.sin(i * 4.1))) for i in range(25)] + [(W, 0)]
        d.polygon(top, fill=ICE + (255,)); d.line(top[1:-1], fill=BLK + (255,), width=_lw())
        px = W * 0.5; d.line((px, H * 0.30, px, H * 0.08), fill=BLK + (255,), width=_lw())
        d.polygon([(px, H * 0.08), (px + W * 0.07, H * 0.115), (px, H * 0.15)], fill=RED + (255,))
        _txt(d, (px, H * 0.04), 'North Pole', 44, RED)
        x = W * (0.08 + 0.84 * p); y = H * 0.55; L, R = W * 0.2, H * 0.055
        for k in range(0, int((x - W * 0.08) / (18 * SS))):
            xx = W * 0.08 + k * 18 * SS; d.line((xx, y, xx + 9 * SS, y), fill=RED + (200,), width=3 * SS)
        d.rounded_rectangle((x - L, y - R, x, y + R), radius=R, fill=GREY + (255,), outline=BLK + (255,), width=_lw() // 2)
        d.rectangle((x - L * 0.62, y - R * 2.2, x - L * 0.45, y - R), fill=GREY + (255,), outline=BLK + (255,), width=_lw() // 2)
        return _done(im, size)
    return fn

def shafts(t0=0.2, step=0.22):
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS
        for s in range(4):
            y = H * (0.18 + s * 0.21); a = _clip((tl - t0 - s * 2 * step) / 0.3)
            for r in range(2):
                q = _clip((tl - t0 - (s * 2 + r) * step) / 0.25); x0 = W * (0.06 + r * 0.17)
                if q > 0:
                    d.rectangle((x0, y - H * 0.06, x0 + W * 0.13, y + H * 0.06), fill=RED + (int(255 * q),), outline=BLK + (int(255 * q),), width=_lw() // 2)
            if a > 0:
                xs = W * 0.36; d.line((xs, y, xs + (W * 0.5) * a, y), fill=BLK + (255,), width=_lw())
                if a >= 1:
                    cx = W * 0.88
                    for ang in (0, 120, 240):
                        r = math.radians(ang + tl * 360)
                        d.line((cx, y, cx + H * 0.07 * math.cos(r), y + H * 0.07 * math.sin(r)), fill=BLK + (255,), width=_lw())
        n = min(8, int(max(0, tl - t0) / step) + 1) if tl > t0 else 0
        _txt(d, (W * 0.2, H * 0.97), f'{n} reactors', 46, RED, anchor='ms'); _txt(d, (W * 0.7, H * 0.97), '4 shafts', 46, BLK, anchor='ms')
        return _done(im, size)
    return fn

def globe_route(t0=0.3, dur=2.4):
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; p = _ramp(tl, t0, dur)
        cx, cy, R = W / 2, H * 0.44, H * 0.36
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=BLK + (255,), width=_lw())
        for k in (-0.5, 0, 0.5): d.ellipse((cx - R * abs(math.cos(k * 1.2)) * 0.45 - R * 0.0, cy - R, cx + R * 0.45, cy + R), outline=(170, 170, 175, 255), width=2 * SS) if k == 0 else None
        for yy in (-0.5, 0, 0.5): hw = R * math.sqrt(1 - yy * yy); d.line((cx - hw, cy + yy * R, cx + hw, cy + yy * R), fill=(170, 170, 175, 255), width=2 * SS)
        pts = []
        for i in range(int(120 * p) + 1):
            a = -math.pi / 2 + 2 * math.pi * i / 120; pts.append((cx + R * 0.82 * math.cos(a), cy + R * 0.55 * math.sin(a) + R * 0.1))
        if len(pts) > 1: d.line(pts, fill=RED + (255,), width=_lw())
        if pts: x, y = pts[-1]; r = 14 * SS; d.ellipse((x - r, y - r, x + r, y + r), fill=RED + (255,), outline=BLK + (255,), width=3 * SS)
        if p >= 1: _txt(d, (cx, H * 0.93), '30,000+ miles in 65 days', 46, BLK, a=255 * _clip((tl - t0 - dur) / 0.3))
        return _done(im, size)
    return fn

def _flowdots(d, W, H, tl, x0, x1, y, hot_from, n=14, speed=0.35, spread=0.05):
    for i in range(n):
        u = ((tl * speed + i / n) % 1.0); x = x0 + (x1 - x0) * u; yy = y + H * spread * math.sin(i * 2.3)
        hot = x > hot_from; r = (9 if hot else 7) * SS
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=(RED if hot else BLUE) + (255,))

def ramjet(t0=0.2):
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; a = _clip((tl - t0) / 0.4)
        y = H * 0.45; top, bot = y - H * 0.13, y + H * 0.13
        d.polygon([(W * 0.08, top + H * 0.05), (W * 0.82, top), (W * 0.9, top + H * 0.04), (W * 0.9, bot - H * 0.04), (W * 0.82, bot), (W * 0.08, bot - H * 0.05)], outline=BLK + (255,), width=_lw())
        g = 0.6 + 0.4 * math.sin(tl * 6)
        d.rectangle((W * 0.42, top + H * 0.03, W * 0.58, bot - H * 0.03), fill=(255, int(60 * (1 - g)), int(60 * (1 - g)), 255), outline=BLK + (255,), width=_lw() // 2)
        if a > 0:
            _flowdots(d, W, H, tl, W * 0.0, W * 1.0, y, W * 0.5, n=18, speed=0.45, spread=0.06)
        for i, (x, s, col) in enumerate(((W * 0.12, 'air in', BLK), (W * 0.5, 'reactor', RED), (W * 0.83, 'hot air out', RED))):
            q = _clip((tl - t0 - 0.4 - i * 0.7) / 0.3)
            if q > 0: _txt(d, (x, H * 0.82), s, 40, col, a=255 * q)
        return _done(im, size)
    return fn

def lowfly(t0=0.2, dur=2.6):
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; p = _ramp(tl, t0, dur)
        def gy(x): return H * (0.72 + 0.07 * math.sin(x / W * 9) + 0.04 * math.sin(x / W * 23))
        pts = [(x, gy(x)) for x in range(0, int(W) + 1, 8 * SS)]
        d.line(pts, fill=BLK + (255,), width=_lw())
        x = W * (0.05 + 0.85 * p); trail = [(xx, gy(xx) - H * 0.09) for xx in range(int(W * 0.05), int(x), 6 * SS)]
        if len(trail) > 1: d.line(trail, fill=RED + (180,), width=4 * SS)
        y = gy(x) - H * 0.09; L = W * 0.12
        d.polygon([(x, y), (x - L * 0.25, y - H * 0.018), (x - L, y - H * 0.018), (x - L, y + H * 0.018), (x - L * 0.25, y + H * 0.018)], fill=(225, 226, 230, 255), outline=BLK + (255,))
        _txt(d, (W * 0.5, H * 0.18), 'Mach 3', 120, RED, a=255 * _clip((tl - t0 - 0.5) / 0.3))
        _txt(d, (W * 0.5, H * 0.35), 'close to the ground', 48, BLK, a=255 * _clip((tl - t0 - 1.0) / 0.3))
        return _done(im, size)
    return fn

def nrocket(t0=0.2):
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; y = H * 0.45
        d.rounded_rectangle((W * 0.03, y - H * 0.17, W * 0.27, y + H * 0.17), radius=30 * SS, outline=BLK + (255,), width=_lw())
        _txt(d, (W * 0.15, y), 'H2', 70, BLUE)
        d.line((W * 0.27, y, W * 0.42, y), fill=BLK + (255,), width=_lw())
        g = 0.6 + 0.4 * math.sin(tl * 6)
        d.rectangle((W * 0.42, y - H * 0.15, W * 0.6, y + H * 0.15), fill=(255, int(60 * (1 - g)), int(60 * (1 - g)), 255), outline=BLK + (255,), width=_lw() // 2)
        d.polygon([(W * 0.6, y - H * 0.08), (W * 0.78, y - H * 0.2), (W * 0.78, y + H * 0.2), (W * 0.6, y + H * 0.08)], outline=BLK + (255,), width=_lw())
        if tl > t0: _flowdots(d, W, H, tl, W * 0.28, W * 1.0, y, W * 0.5, n=14, speed=0.6, spread=0.03)
        for i, (x, s, col) in enumerate(((W * 0.14, 'hydrogen', BLUE), (W * 0.51, 'reactor', RED), (W * 0.86, 'exhaust', RED))):
            q = _clip((tl - t0 - 0.3 - i * 0.6) / 0.3)
            if q > 0: _txt(d, (x, H * 0.85), s, 40, col, a=255 * q)
        return _done(im, size)
    return fn

def fall(t0=0.3, dur=2.0):
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; p = _ramp(tl, t0, dur)
        cx, cy, R = W / 2, H * 2.35, H * 1.65
        d.arc((cx - R, cy - R, cx + R, cy + R), 240, 300, fill=BLK + (255,), width=_lw())
        R2 = R * 1.22
        for a in range(232, 309, 3): 
            r = math.radians(a); r2 = math.radians(a + 1.5)
            d.line((cx + R2 * math.cos(r), cy + R2 * math.sin(r), cx + R2 * math.cos(r2), cy + R2 * math.sin(r2)), fill=(150, 150, 155, 255), width=3 * SS)
        path = []
        for i in range(int(60 * p) + 1):
            u = i / 60; ang = math.radians(236 + 52 * u); rr = R2 - (R2 - R) * u ** 2.2
            path.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        if len(path) > 1: d.line(path, fill=RED + (255,), width=_lw())
        x, y = path[-1]; r = (16 + 10 * p) * SS
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 140, 0, 255) if p > 0.5 else GREY + (255,), outline=BLK + (255,), width=3 * SS)
        if p >= 1:
            q = _clip((tl - t0 - dur) / 0.5)
            for k in range(9):
                a = math.radians(200 + k * 17); dd = 70 * SS * q * (1 + k % 3 * 0.4)
                xx, yy = x + dd * math.cos(a), y + dd * math.sin(a) * 0.4; rr = 6 * SS
                d.ellipse((xx - rr, yy - rr, xx + rr, yy + rr), fill=RED + (255,))
            _txt(d, (W * 0.55, H * 0.93), 'Northern Canada', 46, BLK, a=255 * q)
        return _done(im, size)
    return fn

def lightday(t0=0.3, dur=2.4, back=False):
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; y = H * 0.45
        xa, xb = W * 0.13, W * 0.84; R = H * 0.09
        d.ellipse((xa - R, y - R, xa + R, y + R), fill=BLUE + (255,), outline=BLK + (255,), width=_lw() // 2)
        _txt(d, (xa, y + R + 40 * SS), 'Earth', 44)
        d.ellipse((xb - 22 * SS, y - 22 * SS, xb + 22 * SS, y + 22 * SS), fill=(230, 230, 232, 255), outline=BLK + (255,), width=_lw() // 2)
        d.line((xb - 30 * SS, y + 30 * SS, xb + 40 * SS, y - 40 * SS), fill=BLK + (255,), width=3 * SS)
        _txt(d, (xb, y + R + 40 * SS), 'Voyager 1', 44)
        for k in range(int((xb - xa) / (24 * SS))):
            xx = xa + R + k * 24 * SS
            if xx < xb - 30 * SS: d.line((xx, y, xx + 10 * SS, y), fill=(170, 170, 175, 255), width=3 * SS)
        p1 = _ramp(tl, t0, dur); p2 = _ramp(tl, t0 + dur + 0.4, dur) if back else 0
        def pulse(u, col):
            x = xa + R + (xb - 30 * SS - xa - R) * u; r = 14 * SS; d.ellipse((x - r, y - r, x + r, y + r), fill=col + (255,))
        if 0 < p1 < 1: pulse(p1, RED)
        if back and 0 < p2 < 1: pulse(1 - p2, RED)
        hrs = 24 * p1 + 24 * p2
        _txt(d, (W / 2, H * 0.16), f'{hrs:.0f} hours', 96, RED)
        return _done(im, size)
    return fn

def bars2(rows, t0=0.2, dur=0.7, gap=0.5):
    """rows: [(label, fraction 0..1, value_text, is_red)]"""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W2, H2 = w * SS, h * SS; f = font(FB, 46 * SS)
        x0 = W2 * 0.05; bw = W2 * 0.6; bh = H2 * 0.14
        for i, (lab, val, txt, red) in enumerate(rows):
            p = _ramp(tl, t0 + i * gap, dur); y = H2 * (0.22 + i * 0.36)
            d.text((x0, y - 12 * SS), lab, font=f, fill=BLK + (255,), anchor='ls')
            d.rectangle((x0, y, x0 + max(4, bw * val * p), y + bh), fill=(RED if red else (60, 60, 60)) + (255,))
            if p > 0.95: d.text((x0 + bw * val * p + 14 * SS, y + bh / 2), txt, font=f, fill=BLK + (255,), anchor='lm')
        return _done(im, size)
    return fn

def decay(t0=0.2):
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; y = H * 0.45
        g = 0.85 + 0.15 * math.sin(tl * 5); R = H * 0.13 * g
        d.ellipse((W * 0.2 - R, y - R, W * 0.2 + R, y + R), fill=RED + (255,), outline=BLK + (255,), width=_lw() // 2)
        _txt(d, (W * 0.2, y + H * 0.25), 'plutonium', 44, RED)
        q = _clip((tl - t0) / 0.6)
        for k in range(3):
            yy = y + (k - 1) * H * 0.1; pts = [(W * 0.36 + i * 6 * SS, yy + 10 * SS * math.sin(i * 0.5 - tl * 6)) for i in range(int(40 * q))]
            if len(pts) > 1: d.line(pts, fill=(255, 140, 0, 255), width=5 * SS)
        _txt(d, (W * 0.5, y + H * 0.25), 'heat', 44, (230, 120, 0), a=255 * q)
        b = _clip((tl - t0 - 0.7) / 0.3)
        if b > 0:
            bx = W * 0.8; s = H * 0.16
            bolt = [(bx + s * 0.1, y - s), (bx - s * 0.35, y + s * 0.1), (bx, y + s * 0.1), (bx - s * 0.15, y + s), (bx + s * 0.4, y - s * 0.15), (bx + s * 0.02, y - s * 0.15)]
            d.polygon(bolt, fill=(255, 210, 0, int(255 * b)), outline=BLK + (int(255 * b),))
            _txt(d, (W * 0.8, y + H * 0.25), 'electricity', 44, BLK, a=255 * b)
        return _done(im, size)
    return fn

def choice3(items, times):
    """items: [(PIL RGBA cut-out, name)], times: appearance time (tl) of each."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS
        for i, ((cut, name), t) in enumerate(zip(items, times)):
            q = ease_out((tl - t) / 0.35)
            if q <= 0: continue
            cw = W * 0.29; c = cut.copy(); c.thumbnail((int(cw), int(H * 0.55)), Image.LANCZOS)
            a = c.split()[3].point(lambda v: int(v * q)); c.putalpha(a)
            cx = W * (0.17 + i * 0.33); im.alpha_composite(c, (int(cx - c.size[0] / 2), int(H * 0.42 - c.size[1] / 2 + 30 * SS * (1 - q))))
            _txt(d, (cx, H * 0.83), name, 54, BLK, a=255 * q)
        return _done(im, size)
    return fn
