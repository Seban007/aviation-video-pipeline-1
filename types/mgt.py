"""Passenger-plane-types motion graphics. Same rules: black outline, pure red accent, transparent bg,
short motion then hold. fn(tl, size) -> RGBA."""
import math
from PIL import Image, ImageDraw
from engine3 import RED, BLK, FB, font, ease_io, ease_out, cutout
from mg import _canvas, _done, _clip, _ramp, SS
from mgn import _txt, _lw, GREY
SEA = (120, 170, 215); LAND = (226, 226, 220); SEAT = (90, 90, 96)


def stopwatch(target=53, t0=0.2, dur=1.6, label='seconds'):
    """Stopwatch dial; red hand sweeps, digits count up to target seconds."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS
        cx, cy, r = W / 2, H * 0.5, min(W, H) * 0.31
        d.rectangle((cx - 28 * SS, cy - r - 70 * SS, cx + 28 * SS, cy - r - 20 * SS), fill=BLK + (255,))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, 255), outline=BLK + (255,), width=10 * SS)
        for k in range(60):
            a = k / 60 * 2 * math.pi; L = 0.12 if k % 5 == 0 else 0.06
            d.line((cx + math.sin(a) * r * (0.92 - L), cy - math.cos(a) * r * (0.92 - L), cx + math.sin(a) * r * 0.92, cy - math.cos(a) * r * 0.92), fill=BLK + (255,), width=(5 if k % 5 == 0 else 2) * SS)
        p = _ramp(tl, t0, dur); v = target * p; a1 = v / 60 * 360
        if p > 0: d.pieslice((cx - r * 0.86, cy - r * 0.86, cx + r * 0.86, cy + r * 0.86), -90, -90 + a1, fill=RED + (70,))
        a = math.radians(a1); d.line((cx, cy, cx + math.sin(a) * r * 0.8, cy - math.cos(a) * r * 0.8), fill=RED + (255,), width=9 * SS)
        d.ellipse((cx - 16 * SS, cy - 16 * SS, cx + 16 * SS, cy + 16 * SS), fill=RED + (255,))
        _txt(d, (cx, cy + r * 0.45), f'0:{v:02.0f}', 74, BLK)
        if label and p > 0.98: _txt(d, (cx, cy + r + 50 * SS), label, 50, RED)
        return _done(im, size)
    return fn


def seats(groups, t0=0.2, mark=None, cross=False, note=None, rows=5):
    """Top view of a cabin section. groups e.g. [3,3]; aisles between groups.
    mark: 'window' highlights the window seats red, 'middle' the middle seats, 'all' everything red.
    cross: a red X over the layout (not allowed)."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS
        ns = sum(groups) + (len(groups) - 1) * 0.9; sw = min(W * 0.7 / ns, H * 0.12); gap = sw * 0.12
        bw = ns * sw + sw * 0.9; x0 = W / 2 - bw / 2; y0 = H * 0.12; bh = rows * sw * 1.15 + sw * 0.5
        d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), radius=int(sw * 0.6), outline=BLK + (255,), width=_lw(), fill=(250, 250, 250, 255))
        for r in range(rows):
            q = _clip((tl - t0 - r * 0.08) / 0.25)
            if q <= 0: continue
            x = x0 + sw * 0.45; y = y0 + sw * 0.35 + r * sw * 1.15
            for gi, n in enumerate(groups):
                for k in range(n):
                    col = SEAT
                    if mark == 'all': col = RED
                    if mark == 'window' and ((gi == 0 and k == 0) or (gi == len(groups) - 1 and k == n - 1)): col = RED
                    if mark == 'middle' and n == 3 and k == 1: col = RED
                    d.rounded_rectangle((x + gap, y, x + sw - gap, y + sw * 0.95), radius=int(sw * 0.18), fill=col + (int(255 * q),))
                    x += sw
                x += sw * 0.9
        if cross and tl > t0 + 0.9:
            q = _clip((tl - t0 - 0.9) / 0.25); L = 10 * SS
            d.line((x0, y0, x0 + (bw) * q, y0 + bh * q), fill=RED + (255,), width=L)
            d.line((x0 + bw, y0, x0 + bw - bw * q, y0 + bh * q), fill=RED + (255,), width=L)
        if note: _txt(d, (W / 2, y0 + bh + 60 * SS), note, 50, BLK, a=255 * _clip((tl - t0 - 0.6) / 0.3))
        return _done(im, size)
    return fn


def route(points, legs, t0=0.25, dur=1.4, sea=True, labels=None):
    """points: [(x, y, name)] in 0..1; legs: [(i, j, style, text)] style 'red' | 'dash'.
    Legs draw one after another as curved arcs."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS
        if sea: d.rounded_rectangle((0, 0, W, H), radius=30 * SS, fill=SEA + (90,))
        P = [(x * W, y * H) for x, y, _ in points]
        for k, (i, j, style, txt) in enumerate(legs):
            p = _ramp(tl, t0 + k * (dur + 0.2), dur)
            if p <= 0: continue
            (ax, ay), (bx, by) = P[i], P[j]; mx, my = (ax + bx) / 2, (ay + by) / 2 - abs(bx - ax) * 0.18
            pts = [((1 - u) ** 2 * ax + 2 * (1 - u) * u * mx + u * u * bx, (1 - u) ** 2 * ay + 2 * (1 - u) * u * my + u * u * by) for u in [p * s / 60 for s in range(61)]]
            col = RED if style == 'red' else GREY
            if style == 'dash':
                for s in range(0, len(pts) - 1, 4): d.line(pts[s:s + 3], fill=col + (255,), width=6 * SS)
            else: d.line(pts, fill=col + (255,), width=8 * SS, joint='curve')
            if p > 0.97 and txt: _txt(d, (mx, my + abs(bx - ax) * 0.06 - 40 * SS), txt, 48, col)
        for (x, y), (_, _, name) in zip(P, points):
            d.ellipse((x - 16 * SS, y - 16 * SS, x + 16 * SS, y + 16 * SS), fill=BLK + (255,))
            _txt(d, (x, y + 52 * SS), name, 48, BLK)
        return _done(im, size)
    return fn


def tank(t0=0.3, label='Extra tank: ~13,000 L'):
    """Side view of a single-aisle jet; a red tank fills under the floor, behind the main wheels."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS
        y = H * 0.45; L = W * 0.86; x0 = W * 0.07; r = H * 0.13
        body = [(x0, y + r * 0.2), (x0 + r * 0.5, y - r * 0.8), (x0 + r * 1.4, y - r), (x0 + L * 0.82, y - r), (x0 + L, y - r * 0.55), (x0 + L, y - r * 0.3), (x0 + L * 0.8, y + r), (x0 + r, y + r)]
        d.polygon(body, fill=(240, 240, 242, 255), outline=BLK + (255,), width=_lw())
        d.polygon([(x0 + L * 0.8, y - r), (x0 + L * 0.9, y - r * 2.6), (x0 + L * 0.97, y - r * 2.6), (x0 + L * 0.95, y - r)], fill=(240, 240, 242, 255), outline=BLK + (255,))
        d.line((x0 + r, y + r * 0.15, x0 + L * 0.85, y + r * 0.15), fill=GREY + (255,), width=3 * SS)   # cabin floor
        for k in range(16): d.rectangle((x0 + r * 2 + k * L * 0.042, y - r * 0.6, x0 + r * 2 + k * L * 0.042 + 14 * SS, y - r * 0.3), fill=(60, 80, 100, 255))
        wx = x0 + L * 0.42; d.ellipse((wx - 20 * SS, y + r + 10 * SS, wx + 20 * SS, y + r + 50 * SS), fill=BLK + (255,))
        d.line((wx, y + r, wx, y + r + 20 * SS), fill=BLK + (255,), width=6 * SS)
        p = _ramp(tl, t0, 1.0); tx0, tx1 = wx + 30 * SS, wx + L * 0.16
        d.rectangle((tx0, y + r * 0.3, tx1, y + r * 0.9), outline=RED + (255,), width=5 * SS)
        if p > 0: d.rectangle((tx0, y + r * 0.9 - (r * 0.6) * p, tx1, y + r * 0.9), fill=RED + (255,))
        if p > 0.95 and label: _txt(d, ((tx0 + tx1) / 2, y + r * 2.0), label, 50, RED)
        return _done(im, size)
    return fn


def etops(minutes=60, t0=0.2, direct=False):
    """North Atlantic: airports with range circles. 60 min: small circles, path must detour.
    120 min: big circles overlap, the direct path is allowed."""
    AP = [(0.1, 0.62), (0.22, 0.42), (0.42, 0.18), (0.6, 0.22), (0.86, 0.5)]
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS
        d.rounded_rectangle((0, 0, W, H), radius=30 * SS, fill=SEA + (110,))
        d.polygon([(0, 0), (W * 0.18, 0), (W * 0.26, H * 0.35), (W * 0.14, H * 0.72), (0, H)], fill=LAND + (255,))
        d.polygon([(W, 0), (W * 0.82, 0), (W * 0.8, H * 0.4), (W * 0.9, H * 0.75), (W, H)], fill=LAND + (255,))
        d.polygon([(W * 0.36, 0), (W * 0.48, 0), (W * 0.44, H * 0.12)], fill=LAND + (255,))
        d.ellipse((W * 0.56, H * 0.17, W * 0.64, H * 0.25), fill=LAND + (255,))
        q = _clip((tl - t0) / 0.6); R = H * (0.2 if minutes <= 60 else 0.3)
        for x, y in AP:
            rr = R * q; d.ellipse((x * W - rr, y * H - rr, x * W + rr, y * H + rr), fill=(255, 255, 255, 70), outline=BLK + (150,), width=3 * SS)
            d.ellipse((x * W - 10 * SS, y * H - 10 * SS, x * W + 10 * SS, y * H + 10 * SS), fill=BLK + (255,))
        p = _ramp(tl, t0 + 0.7, 1.3)
        a, b = (W * 0.1, H * 0.62), (W * 0.86, H * 0.5)
        if direct:
            pts = [(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + math.sin(u * math.pi) * -H * 0.05) for u in [p * s / 50 for s in range(51)]]
        else:
            path = [(x * W, y * H) for x, y in AP]; pts = []
            for s in range(len(path) - 1):
                for u in range(11): pts.append((path[s][0] + (path[s + 1][0] - path[s][0]) * u / 10, path[s][1] + (path[s + 1][1] - path[s][1]) * u / 10))
            pts = pts[:max(2, int(len(pts) * p))]
        if p > 0: d.line(pts, fill=RED + (255,), width=8 * SS, joint='curve')
        if q > 0.9: _txt(d, (W * 0.5, H * 0.88), f'{minutes} min from an airport', 54, BLK)
        return _done(im, size)
    return fn


def engine_vs_body(t0=0.3):
    """Two circles side by side: a big engine (fan + casing) vs a 737 fuselage cross-section."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; r = H * 0.3; cy = H * 0.45
        q = ease_out((tl - t0) / 0.5); q2 = ease_out((tl - t0 - 0.5) / 0.5)
        cx = W * 0.27
        if q > 0:
            rr = r * q; d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(225, 225, 228, 255), outline=BLK + (255,), width=_lw())
            fr = rr * 0.84; d.ellipse((cx - fr, cy - fr, cx + fr, cy + fr), fill=(40, 40, 46, 255))
            for k in range(22):
                a = k / 22 * 2 * math.pi + tl * 2; d.line((cx, cy, cx + math.cos(a) * fr, cy + math.sin(a) * fr), fill=(150, 150, 160, 255), width=3 * SS)
            d.ellipse((cx - rr * 0.18, cy - rr * 0.18, cx + rr * 0.18, cy + rr * 0.18), fill=(200, 200, 205, 255))
            _txt(d, (cx, cy + r + 60 * SS), 'Largest 777 engine', 48, BLK, a=255 * q)
        cx = W * 0.73
        if q2 > 0:
            rr = r * 0.97 * q2; d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(245, 245, 247, 255), outline=BLK + (255,), width=_lw())
            d.line((cx - rr * 0.92, cy + rr * 0.3, cx + rr * 0.92, cy + rr * 0.3), fill=BLK + (255,), width=4 * SS)
            sw = rr * 0.22
            for k in range(6):
                x = cx - rr * 0.78 + k * sw * 1.05 + (sw * 0.5 if k >= 3 else 0)
                d.rectangle((x, cy + rr * 0.05, x + sw * 0.85, cy + rr * 0.28), fill=SEAT + (255,))
            _txt(d, (cx, cy + r + 60 * SS), 'Boeing 737 body', 48, BLK, a=255 * q2)
        if q2 > 0.95:
            _txt(d, (W / 2, cy), '≈', 120, RED)
        return _done(im, size)
    return fn


def mountains(t0=0.2):
    """Cabin altitude: 'feels like' 8,000 ft (older jets) vs 6,000 ft (787)."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; base = H * 0.8
        for i, (ft, lab, red) in enumerate([(8000, 'Older jets', False), (6000, '787', True)]):
            p = _ramp(tl, t0 + i * 0.5, 0.8); cx = W * (0.3 + 0.4 * i); top = base - H * 0.62 * ft / 8000 * p
            col = RED if red else GREY
            d.polygon([(cx - W * 0.2, base), (cx, top), (cx + W * 0.2, base)], fill=col + (255,))
            if p > 0.95:
                _txt(d, (cx, top - 50 * SS), f'{ft:,} ft', 60, col); _txt(d, (cx, base + 50 * SS), lab, 50, BLK)
        d.line((W * 0.04, base, W * 0.96, base), fill=BLK + (255,), width=_lw())
        return _done(im, size)
    return fn


def daychain(n=5, t0=0.2, step=0.45):
    """One plane, one day: city dots light up in turn along a zig-zag, clock in the corner."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS
        P = [(W * (0.1 + 0.8 * k / (n - 1)), H * (0.35 if k % 2 == 0 else 0.62)) for k in range(n)]
        for k in range(n - 1):
            p = _clip((tl - t0 - k * step) / step)
            if p > 0: d.line((P[k][0], P[k][1], P[k][0] + (P[k + 1][0] - P[k][0]) * p, P[k][1] + (P[k + 1][1] - P[k][1]) * p), fill=RED + (255,), width=8 * SS)
        for k, (x, y) in enumerate(P):
            on = tl >= t0 + k * step - 0.05; r = 22 * SS
            d.ellipse((x - r, y - r, x + r, y + r), fill=(RED if on else (200, 200, 200)) + (255,), outline=BLK + (255,), width=4 * SS)
            if on: _txt(d, (x, y + (70 if k % 2 else -70) * SS), f'City {k + 1}', 44, BLK)
        if tl > t0 + (n - 1) * step + 0.2: _txt(d, (W / 2, H * 0.9), 'Under an hour on the ground at each', 50, RED)
        return _done(im, size)
    return fn


def sunrise2(t0=0.2, dur=3.0):
    """The sun rises, crosses, sets... and rises a second time."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; hz = H * 0.68
        p = _clip((tl - t0) / dur)
        d.rounded_rectangle((0, 0, W, hz), radius=30 * SS, fill=(250, 220, 190, 120))
        d.rectangle((0, hz, W, H * 0.98), fill=SEA + (200,))
        def sun(u, n):
            x = W * (0.12 + 0.76 * u); y = hz - math.sin(u * math.pi) * H * 0.5 + 40 * SS; r = 50 * SS
            d.ellipse((x - r, y - r, x + r, y + r), fill=RED + (255,))
        if p < 0.5: sun(p / 0.5, 1)
        else: sun(_clip((p - 0.55) / 0.45) * 0.28, 2)
        d.rectangle((0, hz, W, H * 0.98), fill=SEA + (255,))
        d.line((0, hz, W, hz), fill=BLK + (255,), width=_lw())
        _txt(d, (W * 0.25, H * 0.86), 'Sunrise 1', 50, (255, 255, 255), a=255)
        if p > 0.6: _txt(d, (W * 0.75, H * 0.86), 'Sunrise 2', 50, (255, 255, 255), a=255 * _clip((p - 0.6) / 0.1))
        return _done(im, size)
    return fn


def fuel_spiral(t0=0.2, step=0.4):
    """More fuel needs more fuel: cans appear, each smaller, with red '+' between."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS
        sizes = [1.0, 0.7, 0.5, 0.36, 0.26]; x = W * 0.06; cy = H * 0.45
        for k, s in enumerate(sizes):
            q = ease_out((tl - t0 - k * step) / 0.3)
            if q <= 0: break
            ch = H * 0.42 * s; cw = ch * 0.72
            d.rounded_rectangle((x, cy - ch / 2, x + cw, cy + ch / 2), radius=int(cw * 0.12), fill=(RED if k == 0 else (255, 120, 120)) + (int(255 * q),), outline=BLK + (int(255 * q),), width=4 * SS)
            d.rectangle((x + cw * 0.6, cy - ch / 2 - ch * 0.12, x + cw * 0.85, cy - ch / 2), fill=BLK + (int(255 * q),))
            _txt(d, (x + cw / 2, cy + ch / 2 + 40 * SS), 'fuel' if k == 0 else '+fuel', max(30, int(46 * s ** 0.4)), BLK, a=255 * q)
            x += cw + W * 0.05
            if k < len(sizes) - 1 and q > 0.9:
                ax = x - W * 0.04; d.line((ax, cy, ax + W * 0.028, cy), fill=RED + (255,), width=6 * SS)
                d.polygon([(ax + W * 0.035, cy), (ax + W * 0.022, cy - 12 * SS), (ax + W * 0.022, cy + 12 * SS)], fill=RED + (255,))
        if tl > t0 + len(sizes) * step: _txt(d, (W / 2, H * 0.88), 'Fuel to carry the fuel', 56, RED)
        return _done(im, size)
    return fn


def boom(t0=0.2, dur=2.4):
    """A supersonic plane trails a red shock cone that sweeps along the ground."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; gy = H * 0.82
        d.line((0, gy, W, gy), fill=BLK + (255,), width=_lw())
        p = _ramp(tl, t0, dur); x = W * (0.3 + 0.5 * p); y = H * 0.22
        spread = (gy - y) * 0.75
        d.polygon([(x, y), (x - spread * 1.3, gy), (x - spread * 0.7, gy)], fill=RED + (60,))
        d.line((x, y, x - spread * 1.3, gy), fill=RED + (255,), width=5 * SS); d.line((x, y, x - spread * 0.7, gy), fill=RED + (255,), width=5 * SS)
        L = W * 0.22
        d.polygon([(x - L * 0.05, y - 22 * SS), (x - L * 0.75, y + 34 * SS), (x - L * 0.8, y + 6 * SS)], fill=(200, 200, 205, 255), outline=BLK + (255,), width=3 * SS)
        d.polygon([(x + L * 0.25, y), (x - L * 0.1, y - 13 * SS), (x - L * 0.85, y - 11 * SS), (x - L * 0.85, y + 11 * SS), (x - L * 0.1, y + 13 * SS)], fill=(235, 235, 238, 255), outline=BLK + (255,), width=3 * SS)
        d.polygon([(x - L * 0.62, y - 11 * SS), (x - L * 0.82, y - 55 * SS), (x - L * 0.86, y - 55 * SS), (x - L * 0.82, y - 11 * SS)], fill=(235, 235, 238, 255), outline=BLK + (255,), width=3 * SS)
        gx = x - spread
        for k in range(3):
            r = (20 + 26 * k) * SS * (0.6 + 0.4 * math.sin(tl * 8 + k)); d.arc((gx - r, gy - r, gx + r, gy + r), 200, 340, fill=RED + (200,), width=4 * SS)
        if p > 0.3: _txt(d, (W * 0.5, H * 0.93), 'BOOM', 64, RED)
        return _done(im, size)
    return fn


def tube_bwb(bwb_cut, t0=0.3):
    """Grey 'tube with wings' top view, then the blended-wing shape fades over it in red outline."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS; cx, cy = W * 0.5, H * 0.48; U = H * 0.8
        q = ease_out((tl - t0) / 0.4); a = int(255 * q * (1 - 0.65 * _clip((tl - t0 - 1.4) / 0.5)))
        fw = U * 0.07
        d.rounded_rectangle((cx - fw, cy - U * 0.48, cx + fw, cy + U * 0.48), radius=int(fw), fill=(200, 200, 204, a), outline=BLK + (a,), width=4 * SS)
        d.polygon([(cx - fw, cy - U * 0.05), (cx - U * 0.6, cy + U * 0.15), (cx - U * 0.6, cy + U * 0.22), (cx - fw, cy + U * 0.1)], fill=(200, 200, 204, a), outline=BLK + (a,))
        d.polygon([(cx + fw, cy - U * 0.05), (cx + U * 0.6, cy + U * 0.15), (cx + U * 0.6, cy + U * 0.22), (cx + fw, cy + U * 0.1)], fill=(200, 200, 204, a), outline=BLK + (a,))
        if q > 0.9: _txt(d, (W * 0.17, H * 0.1), 'Tube + wings', 46, GREY, a=a)
        q2 = ease_out((tl - t0 - 1.4) / 0.6)
        if q2 > 0:
            c = bwb_cut.copy(); c.thumbnail((int(W * 0.82), int(H * 0.8)), Image.LANCZOS)
            c.putalpha(c.split()[3].point(lambda v: int(v * q2))); im.alpha_composite(c, (int(cx - c.size[0] / 2), int(cy - c.size[1] / 2)))
            _txt(d, (W * 0.83, H * 0.1), 'Blended wing', 46, RED, a=255 * q2)
        return _done(im, size)
    return fn


def lineup(items, t0=0.2, step=0.12, watch=True):
    """items: [(cut RGBA, length_m, name)], placed small to large in two rows, widths to scale.
    The 53-second stopwatch pops in at the end."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS
        half = (len(items) + 1) // 2; rows = [items[:half], items[half:]]
        scale = min((W * 0.96 - (len(rw) - 1) * W * 0.02) / sum(L for _, L, _ in rw) for rw in rows)
        k = 0
        for r, row in enumerate(rows):
            tot = sum(L * scale for _, L, _ in row) + (len(row) - 1) * W * 0.02; x = (W - tot) / 2; base = H * (0.36 + 0.44 * r)
            for cut, L, name in row:
                q = ease_out((tl - t0 - k * step) / 0.3); k += 1
                tw = L * scale
                if q > 0:
                    c = cut.copy(); c.thumbnail((int(tw), int(H * 0.3)), Image.LANCZOS); c.putalpha(c.split()[3].point(lambda v: int(v * q)))
                    im.alpha_composite(c, (int(x + (tw - c.size[0]) / 2), int(base - c.size[1])))
                    _txt(d, (x + tw / 2, base + (28 if k % 2 else 62) * SS), name, 30, BLK, a=255 * q)
                x += tw + W * 0.02
        _txt(d, (W - 20 * SS, H - 14 * SS), 'lengths roughly to scale (blended wing approximate)', 28, GREY, anchor='rs')
        return _done(im, size)
    return fn


def choice2(items, times):
    """items: [(PIL RGBA, name)], two options with a red 'or' between."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W, H = w * SS, h * SS
        for i, ((cut, name), t) in enumerate(zip(items, times)):
            q = ease_out((tl - t) / 0.35)
            if q <= 0: continue
            c = cut.copy(); c.thumbnail((int(W * 0.4), int(H * 0.6)), Image.LANCZOS); c.putalpha(c.split()[3].point(lambda v: int(v * q)))
            cx = W * (0.25 + 0.5 * i); im.alpha_composite(c, (int(cx - c.size[0] / 2), int(H * 0.42 - c.size[1] / 2 + 30 * SS * (1 - q))))
            _txt(d, (cx, H * 0.85), name, 50, BLK, a=255 * q)
        if tl > times[1]: _txt(d, (W / 2, H * 0.42), 'or', 70, RED)
        return _done(im, size)
    return fn


CLIPS = '/tmp/claude-0/s/068610786061/scratchpad/types/clips'
_cf = {}
def clip(key, fps=30):
    """Real video clip (pre-extracted JPG frames in clips/key/), cover-fitted into the item box.
    Plays from when the item appears, holds the last frame if the scene runs longer."""
    import os
    n = len([f for f in os.listdir(f'{CLIPS}/{key}') if f.endswith('.jpg')])
    def fn(tl, size):
        i = min(max(int(tl * fps), 0), n - 1); k = (key, i, size)
        if k in _cf: return _cf[k]
        im = Image.open(f'{CLIPS}/{key}/{i + 1:04d}.jpg').convert('RGB'); w, h = size
        s = max(w / im.size[0], h / im.size[1]); im = im.resize((int(im.size[0] * s + 0.5), int(im.size[1] * s + 0.5)), Image.BILINEAR)
        x0 = (im.size[0] - w) // 2; y0 = (im.size[1] - h) // 2; out = im.crop((x0, y0, x0 + w, y0 + h)).convert('RGBA')
        if len(_cf) > 400: _cf.clear()
        _cf[k] = out; return out
    return fn
