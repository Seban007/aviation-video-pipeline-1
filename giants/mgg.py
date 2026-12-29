"""Eight Giants motion graphics: black outline, pure red accent, transparent bg, short motion then hold. fn(tl, size) -> RGBA."""
import math
from PIL import Image, ImageDraw
from engine3 import RED, BLK, FB, font, ease_io, ease_out, cutout
from mg import _canvas, _done, _clip, _ramp, SS
from mgn import _txt, _lw, GREY, BLUE
SEA = (120, 170, 215)

def bars3(rows, t0=0.2, dur=0.7, gap=0.45):
    """rows: [(label, fraction, value_text, is_red)], any count."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; n = len(rows); f = font(FB, 44 * SS)
        x0 = W * 0.05; bw = W * 0.62; step = H * 0.82 / n; bh = step * 0.36
        for i, (lab, val, txt, red) in enumerate(rows):
            p = _ramp(tl, t0 + i * gap, dur); y = H * 0.12 + i * step + step * 0.38
            d.text((x0, y - 10 * SS), lab, font=f, fill=BLK + (255,), anchor='ls')
            d.rectangle((x0, y, x0 + max(4, bw * val * p), y + bh), fill=(RED if red else (60, 60, 60)) + (255,))
            if p > 0.95: d.text((x0 + bw * val * p + 14 * SS, y + bh / 2), txt, font=f, fill=BLK + (255,), anchor='lm')
        return _done(im, size)
    return fn

def atlantic(t0=0.2, dur=2.4):
    """Ships crossing the Atlantic get hit one by one; then a red flight path arcs over the water."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; y = H * 0.62
        d.rectangle((0, y, W, H), fill=SEA + (255,)); d.line((0, y, W, y), fill=BLK + (255,), width=_lw())
        _txt(d, (W * 0.08, y - 40 * SS), 'USA', 46); _txt(d, (W * 0.92, y - 40 * SS), 'Europe', 46)
        _txt(d, (W * 0.5, H * 0.86), 'Atlantic', 50, (255, 255, 255))
        p = _ramp(tl, t0, dur)
        for i in range(5):
            x = W * (0.18 + 0.15 * i) + W * 0.05 * p; hit = p > 0.15 + i * 0.16
            sink = _clip((p - 0.15 - i * 0.16) / 0.25) if hit else 0
            yy = y + 30 * SS * sink; a = int(255 * (1 - 0.7 * sink)); c = RED if hit else GREY
            d.polygon([(x - 50 * SS, yy - 22 * SS), (x + 50 * SS, yy - 22 * SS), (x + 34 * SS, yy + 4 * SS), (x - 34 * SS, yy + 4 * SS)], fill=c + (a,))
            d.rectangle((x - 8 * SS, yy - 50 * SS, x + 8 * SS, yy - 22 * SS), fill=c + (a,))
        q = _ramp(tl, t0 + dur + 0.1, 1.0)
        if q > 0:
            pts = []
            for k in range(int(60 * q) + 1):
                u = k / 60; pts.append((W * (0.1 + 0.8 * u), y - H * 0.32 * math.sin(math.pi * u) - 60 * SS))
            for k in range(0, len(pts) - 1, 2): d.line(pts[k:k + 2], fill=RED + (255,), width=6 * SS)
            if q > 0.98: _txt(d, (W * 0.5, H * 0.36), 'Fly over it', 54, RED)
        return _done(im, size)
    return fn

def hop(t0=0.2, dur=2.6):
    """Plane runs along the water, lifts a little, sets down. ~1 mile, under a minute."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; y = H * 0.68; p = _ramp(tl, t0, dur)
        d.rectangle((0, y, W, H), fill=SEA + (255,)); d.line((0, y, W, y), fill=BLK + (255,), width=_lw())
        x = W * (0.08 + 0.8 * p); lift = math.sin(_clip((p - 0.25) / 0.5) * math.pi) * H * 0.13
        xs = [W * (0.08 + 0.8 * u / 100) for u in range(int(100 * p) + 1)]
        trail = [(xx, y - 18 * SS - math.sin(_clip(((xx / W - 0.08) / 0.8 - 0.25) / 0.5) * math.pi) * H * 0.13) for xx in xs]
        if len(trail) > 1: d.line(trail, fill=RED + (200,), width=4 * SS)
        L = W * 0.16; yy = y - 18 * SS - lift
        d.polygon([(x, yy), (x - L * 0.1, yy - 16 * SS), (x - L, yy - 12 * SS), (x - L * 1.05, yy - 50 * SS), (x - L * 0.92, yy - 50 * SS), (x - L * 0.85, yy + 6 * SS), (x - L * 0.1, yy + 10 * SS)], fill=(220, 222, 226, 255), outline=BLK + (255,))
        d.line((x - L * 0.7, yy - 4 * SS, x - L * 0.3, yy - 4 * SS), fill=BLK + (255,), width=5 * SS)
        a = _clip((p - 0.55) / 0.15)
        _txt(d, (W * 0.48, H * 0.2), '~70 ft up', 56, RED, a=255 * a)
        e = _clip((p - 0.95) / 0.05)
        _txt(d, (W * 0.5, H * 0.88), 'about 1 mile, under 1 minute', 46, (255, 255, 255), a=255 * e)
        return _done(im, size)
    return fn

def loops(big, t0=0.3, per=0.9):
    """Small plane circles the giant's wingtip; on the third loop it hits."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS
        c = big.copy(); c.thumbnail((int(W * 0.8), int(H * 0.6)), Image.LANCZOS); bx, by = int(W / 2 - c.size[0] / 2), int(H * 0.5 - c.size[1] / 2)
        im.alpha_composite(c, (bx, by))
        cx, cy = bx + c.size[0] * 0.82, by + c.size[1] * 0.3; R = H * 0.16
        u = max(0.0, (tl - t0) / per); hit = u >= 2.5
        ang = (min(u, 2.5)) * 2 * math.pi - math.pi / 2
        x, y = cx + R * 1.3 * math.cos(ang), cy + R * math.sin(ang)
        for k in range(3):
            if u > k + 0.05: _txt(d, (W * (0.3 + 0.2 * k), H * 0.1), ['Once', 'Twice', 'Third loop'][k], 50, RED if k == 2 else BLK, a=255 * _clip((u - k) / 0.2))
        if not hit:
            d.ellipse((x - 16 * SS, y - 16 * SS, x + 16 * SS, y + 16 * SS), fill=RED + (255,), outline=BLK + (255,))
        else:
            q = _clip((u - 2.5) / 0.4); r = 40 * SS + 90 * SS * q
            for k in range(10):
                a = k * math.pi / 5; d.line((x, y, x + r * math.cos(a), y + r * math.sin(a)), fill=RED + (int(255 * (1 - 0.5 * q)),), width=8 * SS)
        return _done(im, size)
    return fn

def ground_effect(t0=0.2):
    """Wing close to the water: air squeezed underneath becomes a cushion."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; y = H * 0.7
        d.rectangle((0, y, W, H), fill=SEA + (255,)); d.line((0, y, W, y), fill=BLK + (255,), width=_lw())
        wy = H * 0.5; d.chord((W * 0.2, wy - 60 * SS, W * 0.8, wy + 40 * SS), 180, 360, fill=(225, 226, 230, 255), outline=BLK + (255,), width=_lw() // 2)
        d.line((W * 0.2, wy - 10 * SS, W * 0.8, wy - 10 * SS), fill=BLK + (255,), width=_lw() // 2)
        q = _clip((tl - t0) / 0.6)
        for i in range(7):
            x = W * (0.25 + 0.085 * i); ph = (tl * 1.6 + i * 0.13) % 1
            yy = wy + 10 * SS + (y - wy - 20 * SS) * ph
            d.line((x, yy - 26 * SS, x, yy), fill=BLUE + (int(255 * q),), width=6 * SS)
        b = _clip((tl - t0 - 0.6) / 0.4)
        if b > 0:
            d.rounded_rectangle((W * 0.22, y - 52 * SS, W * 0.78, y - 8 * SS), radius=22 * SS, fill=RED + (int(120 * b),))
            _txt(d, (W * 0.5, y - 30 * SS), 'air cushion', 40, (255, 255, 255), a=255 * b)
            _txt(d, (W * 0.5, H * 0.16), 'more lift, less drag', 52, RED, a=255 * _clip((tl - t0 - 1.0) / 0.3))
        return _done(im, size)
    return fn

def drop(carrier, t0=0.2):
    """Carrier flies across; small craft drops, then fires away at Mach 5+."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS
        c = carrier.copy(); c.thumbnail((int(W * 0.42), int(H * 0.42)), Image.LANCZOS)
        p = _ramp(tl, t0, 3.0); cx = W * (0.15 + 0.3 * p); cy = H * 0.3
        im.alpha_composite(c, (int(cx - c.size[0] / 2), int(cy - c.size[1] / 2)))
        rel = _clip((tl - t0 - 0.8) / 0.5); fire = _clip((tl - t0 - 1.4) / 1.4)
        sx = cx + W * 0.02 + W * 0.5 * ease_io(fire); sy = cy + H * 0.08 + H * 0.12 * rel - H * 0.2 * ease_io(fire)
        if fire > 0:
            d.line((sx - W * 0.5 * ease_io(fire), sy + H * 0.2 * ease_io(fire), sx - 30 * SS, sy + 8 * SS), fill=RED + (230,), width=8 * SS)
        d.polygon([(sx + 40 * SS, sy), (sx - 30 * SS, sy - 12 * SS), (sx - 30 * SS, sy + 12 * SS)], fill=(40, 40, 44, 255))
        _txt(d, (W * 0.72, H * 0.8), 'Mach 5+', 96, RED, a=255 * _clip((fire - 0.6) / 0.3))
        return _done(im, size)
    return fn

def burn(t0=0.2, dur=1.6):
    """Hydrogen-filled envelope: fire runs from the tail to the nose in about half a minute."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; y = H * 0.45; p = _ramp(tl, t0, dur)
        x0, x1 = W * 0.08, W * 0.92
        d.ellipse((x0, y - H * 0.14, x1, y + H * 0.14), outline=BLK + (255,), width=_lw(), fill=(225, 226, 230, 255))
        fx = x1 - (x1 - x0) * p
        if p > 0:
            m = Image.new('L', im.size, 0); ImageDraw.Draw(m).ellipse((x0, y - H * 0.14, x1, y + H * 0.14), fill=255)
            fl = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(fl).rectangle((fx, 0, W, H), fill=(255, 120, 0, 255))
            im.paste(fl, (0, 0), Image.composite(m, Image.new('L', im.size, 0), fl.split()[3]))
        _txt(d, (W / 2, H * 0.8), 'gone in about half a minute', 48, RED, a=255 * _clip((p - 0.9) / 0.1))
        return _done(im, size)
    return fn

def lengths(t0=0.2):
    """Hindenburg length vs three jumbo jets nose to tail."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; x0 = W * 0.06; L = W * 0.86; f = font(FB, 44 * SS)
        p = _ramp(tl, t0, 0.8); y1 = H * 0.32
        d.ellipse((x0, y1 - 45 * SS, x0 + L * p, y1 + 45 * SS), fill=(215, 216, 220, 255), outline=BLK + (255,), width=4 * SS)
        d.text((x0, y1 - 60 * SS), 'Hindenburg: 245 m', font=f, fill=RED + (255,), anchor='ls')
        jl = L * 70.7 / 245
        for k in range(3):
            q = _clip((tl - t0 - 0.8 - 0.35 * k) / 0.3)
            if q <= 0: continue
            x = x0 + jl * k; y2 = H * 0.68
            d.polygon([(x + jl * 0.98, y2), (x + jl * 0.85, y2 - 22 * SS), (x + jl * 0.1, y2 - 18 * SS), (x, y2 - 50 * SS), (x + 6 * SS, y2 + 8 * SS), (x + jl * 0.85, y2 + 20 * SS)], fill=(60, 60, 64, int(255 * q)))
        if tl > t0 + 1.9: d.text((x0, y2 + 80 * SS), '3 jumbo jets: ~212 m', font=f, fill=BLK + (255,), anchor='ls')
        return _done(im, size)
    return fn
