"""Motion-graphics layer for Style Pattern 2: clean top-view wing diagrams (black outline,
wing in pure red), counters, bars and timelines. Every generator returns fn(tl, size) -> RGBA,
where tl = seconds since the item appeared. Drawn at 2x and downsampled for smooth edges."""
import math
from PIL import Image, ImageDraw
from engine3 import RED, BLK, FB, font, ease_out, ease_io

SS = 2
WHITE = (255, 255, 255)

def _canvas(size):
    w, h = size; im = Image.new('RGBA', (w * SS, h * SS), (255, 255, 255, 0)); return im, ImageDraw.Draw(im)
def _done(im, size): return im.resize(size, Image.LANCZOS)
def _clip(p): return min(max(p, 0.0), 1.0)
def _ramp(tl, t0, dur): return ease_io((tl - t0) / dur)

class View:
    def __init__(self, size, scale=0.72, cy=0.5, cx=0.5):
        w, h = size; self.U = min(w, h * 1.15) * scale * SS; self.cx = w * SS * cx; self.cy = h * SS * cy
        self.lw = max(4, int(self.U * 0.012))
    def P(self, pts): return [(self.cx + x * self.U, self.cy + y * self.U) for x, y in pts]

def _poly(d, v, pts, fill, alpha=255, lw=None):
    col = fill + (alpha,) if fill else None
    d.polygon(v.P(pts), fill=col)
    d.line(v.P(pts + [pts[0]]), fill=BLK + (alpha,), width=lw or v.lw, joint='curve')

def fuselage(length=1.0, width=0.085, y0=-0.5, n=40):
    right, left = [], []
    for i in range(n + 1):
        u = i / n; y = y0 + u * length
        if u < 0.28: hw = width / 2 * math.sin(u / 0.28 * math.pi / 2) ** 0.7
        elif u > 0.86: hw = width / 2 * (1 - (u - 0.86) / 0.14 * 0.55)
        else: hw = width / 2
        right.append((hw, y)); left.append((-hw, y))
    return right + left[::-1]

def wing_half(y_le, sweep, span, cr, ct, root_x=0.04, side=1):
    t = math.tan(math.radians(sweep))
    pts = [(root_x, y_le), (span, y_le + (span - root_x) * t), (span, y_le + (span - root_x) * t + ct), (root_x, y_le + cr)]
    return [(side * x, y) for x, y in pts]

def tailplane(y=0.36, span=0.2, sweep=30, cr=0.1, ct=0.05):
    return [wing_half(y, sweep, span, cr, ct, 0.03, s) for s in (1, -1)]

def angle_label(d, v, deg, pos, alpha=255, size=60):
    f = font(FB, int(size * SS)); x, y = v.P([pos])[0]
    d.text((x, y), f'{deg:.0f}°', font=f, fill=RED + (alpha,), anchor='mm', stroke_width=3 * SS, stroke_fill=WHITE + (alpha,))

def flow_arrows(d, v, side, y_mid, sweep, span, inward, tl, alpha=255):
    """small black arrows drifting along the span at mid-chord."""
    t = math.tan(math.radians(sweep))
    for k in range(3):
        ph = ((tl * 0.6 + k / 3) % 1.0)
        u = 1 - ph if inward else ph
        x0 = 0.08 + u * (span - 0.16); y0 = y_mid + (x0 - 0.04) * t
        x1 = x0 + (-0.1 if inward else 0.1); y1 = y_mid + (x1 - 0.04) * t
        a = alpha * math.sin(ph * math.pi)
        if a < 10: continue
        p0, p1 = v.P([(side * x0, y0), (side * x1, y1)])
        d.line([p0, p1], fill=BLK + (int(a),), width=v.lw)
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); L = v.U * 0.035
        for da in (2.6, -2.6): d.line([p1, (p1[0] + L * math.cos(ang + da), p1[1] + L * math.sin(ang + da))], fill=BLK + (int(a),), width=v.lw)

def _plane(d, v, sweep, span=0.5, cr=0.2, ct=0.12, y_le=-0.08, tail=True, alpha=255, wing_fill=RED, canards=False):
    for s in (1, -1): _poly(d, v, wing_half(y_le, sweep, span, cr, ct, 0.04, s), wing_fill, alpha)
    if tail:
        for tp in tailplane(): _poly(d, v, tp, WHITE, alpha)
    if canards:
        for s in (1, -1): _poly(d, v, wing_half(-0.3, 40, 0.14, 0.08, 0.03, 0.03, s), WHITE, alpha)
    _poly(d, v, fuselage(), WHITE, alpha)

# ---------------- wing diagrams ----------------
def swept(t0=0.3, dur=1.2, final=35, label=True):
    def fn(tl, size):
        im, d = _canvas(size); v = View(size); p = _ramp(tl, t0, dur); sw = final * p
        _plane(d, v, sw)
        if label and p > 0.05: angle_label(d, v, sw, (0.5, -0.28), int(255 * min(1, p * 3)))
        return _done(im, size)
    return fn

def flow(forward, t0=0.0):
    sw = -30 if forward else 32
    def fn(tl, size):
        im, d = _canvas(size); v = View(size)
        _plane(d, v, sw, y_le=0.06 if forward else -0.1, canards=forward)
        for s in (1, -1): flow_arrows(d, v, s, (0.06 if forward else -0.1) + 0.1, sw, 0.5, forward, tl)
        return _done(im, size)
    return fn

def delta(t0=0.3, vortex_at=None):
    def fn(tl, size):
        im, d = _canvas(size); v = View(size, scale=0.78)
        for s in (1, -1): _poly(d, v, [(s * 0.03, -0.22), (s * 0.4, 0.38), (s * 0.03, 0.38)], RED)
        _poly(d, v, fuselage(1.12, 0.07, -0.62), WHITE)
        if vortex_at is not None:
            p = _clip((tl - vortex_at) / 1.0)
            for s in (1, -1):
                pts = []; n = int(60 * p)
                for i in range(n):
                    u = i / 60; y = -0.15 + u * 0.6; r = 0.025 + u * 0.05
                    pts.append((s * (0.08 + u * 0.17) + r * math.cos(u * 26), y + r * 0.5 * math.sin(u * 26)))
                if len(pts) > 1: d.line(v.P(pts), fill=BLK + (255,), width=v.lw, joint='curve')
        return _done(im, size)
    return fn

def fold(t0=0.4, dur=1.1, reverse=False):
    def fn(tl, size):
        im, d = _canvas(size); v = View(size); p = _ramp(tl, t0, dur); p = 1 - p if reverse else p
        th = math.radians(115 * p); k = math.cos(th)   # foreshortening of the outer panel seen from above
        hinge = 0.3; span = 0.55; y_le = -0.08; cr = 0.18
        for s in (1, -1):
            _poly(d, v, [(s * 0.04, y_le), (s * hinge, y_le), (s * hinge, y_le + cr), (s * 0.04, y_le + cr)], RED)
            tip = hinge + (span - hinge) * k
            col = RED if k >= 0 else (255, 120, 120)
            if abs(tip - hinge) > 0.004:
                _poly(d, v, [(s * hinge, y_le), (s * tip, y_le + 0.01), (s * tip, y_le + cr - 0.01), (s * hinge, y_le + cr)], col)
            hp = v.P([(s * hinge, y_le - 0.02), (s * hinge, y_le + cr + 0.02)]); d.line(hp, fill=BLK + (255,), width=v.lw)
        for tp in tailplane(): _poly(d, v, tp, WHITE)
        _poly(d, v, fuselage(), WHITE)
        return _done(im, size)
    return fn

def swing(t0=0.4, dur=1.6, a0=20, a1=68, label=True):
    def fn(tl, size):
        im, d = _canvas(size); v = View(size); p = _ramp(tl, t0, dur); a = a0 + (a1 - a0) * p
        piv = (0.1, -0.05); L = 0.48; c = 0.11; r = math.radians(a)
        for s in (1, -1):
            ux, uy = math.cos(r), math.sin(r)       # along span, swept back
            px, py = piv
            pts = [(px - 0.03 * ux, py - 0.03 * uy - c * 0.3), (px + L * ux, py + L * uy - c * 0.25),
                   (px + L * ux, py + L * uy + c * 0.3), (px - 0.03 * ux, py - 0.03 * uy + c)]
            _poly(d, v, [(s * x, y) for x, y in pts], RED)
            _poly(d, v, [(s * 0.04, -0.2), (s * 0.15, -0.07), (s * 0.15, 0.08), (s * 0.04, 0.12)], WHITE)   # glove
            cxp, cyp = v.P([(s * px, py)])[0]; rr = v.U * 0.018
            d.ellipse((cxp - rr, cyp - rr, cxp + rr, cyp + rr), fill=BLK + (255,))
        for tp in tailplane(0.34, 0.22): _poly(d, v, tp, WHITE)
        _poly(d, v, fuselage(1.0, 0.12), WHITE)
        if label: angle_label(d, v, a, (0.5, 0.4))
        return _done(im, size)
    return fn

def flying(t0=0.4, dur=1.4):
    """a normal plane whose body and tail melt away, leaving only a flying wing."""
    def fn(tl, size):
        im, d = _canvas(size); v = View(size); p = _ramp(tl, t0, dur)
        if p < 1:
            a = int(255 * (1 - p))
            for tp in tailplane(): _poly(d, v, tp, WHITE, a)
            _poly(d, v, fuselage(), WHITE, a)
        s0, s1 = 0.5, 0.62; span = s0 + (s1 - s0) * p
        for s in (1, -1):
            pts = [(0.0, -0.22 * p - 0.08 * (1 - p)), (span, 0.12 * p - 0.0 * (1 - p) + 0.02), (span, 0.2 * p + 0.12 * (1 - p)),
                   (span * 0.55, 0.06 * p + 0.12 * (1 - p)), (span * 0.3, 0.16 * p + 0.12 * (1 - p)), (0.0, 0.08 * p + 0.12 * (1 - p))]
            _poly(d, v, [(s * x, y) for x, y in pts], RED)
        return _done(im, size)
    return fn

def forward(t0=0.3, dur=1.2, label=True):
    def fn(tl, size):
        im, d = _canvas(size); v = View(size); p = _ramp(tl, t0, dur); sw = 30 - 60 * p
        _plane(d, v, sw, y_le=-0.1 + 0.16 * p, canards=p > 0.5)
        if label: angle_label(d, v, abs(sw), (0.5, 0.4))
        return _done(im, size)
    return fn

def oblique(t0=0.4, dur=1.8, a1=60, label=True, a0=0):
    def fn(tl, size):
        im, d = _canvas(size); v = View(size); p = _ramp(tl, t0, dur); a = a0 + (a1 - a0) * p; r = math.radians(a)
        L = 0.56; c = 0.1; ux, uy = math.cos(r), -math.sin(r)   # right tip moves back (+y down = back)... we rotate clockwise
        ux, uy = math.cos(r), math.sin(r)
        nx, ny = -uy, ux
        pts = [(-L * ux - c / 2 * nx, -L * uy - c / 2 * ny), (L * ux - c / 2 * nx, L * uy - c / 2 * ny),
               (L * ux + c / 2 * nx, L * uy + c / 2 * ny), (-L * ux + c / 2 * nx, -L * uy + c / 2 * ny)]
        # draw fuselage first so the wing sits on top (it is mounted above the body)
        for tp in tailplane(0.36, 0.17): _poly(d, v, tp, WHITE)
        _poly(d, v, fuselage(1.0, 0.09), WHITE)
        _poly(d, v, pts, RED)
        cxp, cyp = v.P([(0, 0)])[0]; rr = v.U * 0.02; d.ellipse((cxp - rr, cyp - rr, cxp + rr, cyp + rr), fill=BLK + (255,))
        if label: angle_label(d, v, a, (0.55, -0.35))
        return _done(im, size)
    return fn

def ring(t0=0.3, phase='stand'):
    """side-on ring-wing tail-sitter. phase: 'stand' (static), 'rise' (lifts and hovers), 'tilt' (rises then tips over and wobbles)."""
    def draw(size, ang, lift):
        im, d = _canvas(size); v = View(size, scale=0.75)
        ox = 0; oy = 0.05 - lift
        def R(pts):
            ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); out = []
            for x, y in pts:
                x2 = x * ca - (y) * sa; y2 = x * sa + (y) * ca; out.append((x2 + ox, y2 + oy))
            return out
        body = [(-0.045, -0.48), (0.045, -0.48), (0.05, 0.3), (-0.05, 0.3)]
        nose = [(-0.045, -0.48), (0.0, -0.58), (0.045, -0.48)]
        ringf = [(-0.2, 0.05), (0.2, 0.05), (0.2, 0.38), (-0.2, 0.38)]
        _poly(d, v, R(body), WHITE); _poly(d, v, R(nose), WHITE)
        _poly(d, v, R(ringf), RED)
        def ell(yc, half=None):
            pts = [(0.2 * math.cos(a), yc + 0.055 * math.sin(a)) for a in [i / 40 * 2 * math.pi for i in range(41)]]
            if half == 'front': pts = [p for p in pts if p[1] >= yc - 1e-9]
            return R(pts)
        top = ell(0.05); _poly(d, v, top[:-1], (255, 150, 150))          # opening of the barrel, seen from slightly above
        d.line(v.P(ell(0.38, 'front')), fill=BLK + (255,), width=v.lw)
        _poly(d, v, R(body), WHITE)   # body passes through the ring
        _poly(d, v, R([(-0.2, 0.05), (0.2, 0.05), (0.2, 0.38), (-0.2, 0.38)])[:0] or R([(-0.2, 0.06), (0.2, 0.06), (0.2, 0.38), (-0.2, 0.38)]), RED)
        d.line(v.P(top[20:41]), fill=BLK + (255,), width=v.lw)
        for gx in (-0.2, 0.2):
            leg = R([(gx * 0.9, 0.38), (gx * 1.05, 0.46)]); d.line(v.P(leg), fill=BLK + (255,), width=v.lw)
        gy = v.P([(0, 0.5)])[0][1]
        d.line((v.cx - v.U * 0.5, gy, v.cx + v.U * 0.5, gy), fill=(150, 150, 150, 255), width=v.lw)
        return im
    def fn(tl, size):
        if phase == 'stand': ang, lift = 0, 0
        elif phase == 'rise':
            p = _ramp(tl, t0, 1.4); ang, lift = 0, 0.12 * p + 0.01 * math.sin(tl * 3) * p
        else:
            p = _ramp(tl, t0, 1.6); lift = 0.12; ang = 35 * p + 12 * p * math.sin(tl * 4.5)
        return _done(draw(size, ang, lift), size)
    return fn

# ---------------- numbers ----------------
def counter(v1, label='', v0=0, fmt='{:,.0f}', suffix='', t0=0.15, dur=0.8, size_px=190):
    def fn(tl, size):
        im, d = _canvas(size); p = _ramp(tl, t0, dur); val = v0 + (v1 - v0) * p
        pop = 1 + 0.08 * math.sin(_clip((tl - t0 - dur) / 0.25) * math.pi)
        f = font(FB, int(size_px * SS * pop)); w, h = size
        d.text((w * SS / 2, h * SS * 0.44), fmt.format(val) + suffix, font=f, fill=RED + (255,), anchor='mm')
        if label:
            d.text((w * SS / 2, h * SS * 0.44 + size_px * SS * 0.78), label, font=font(FB, 52 * SS), fill=BLK + (255,), anchor='mm')
        return _done(im, size)
    return fn

def bars(rows, t0=0.2, dur=0.7, gap=0.5, unit='%'):
    """rows: [(label, value, is_red)], value in 0..100."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W2, H2 = w * SS, h * SS; f = font(FB, 46 * SS)
        x0 = W2 * 0.05; bw = W2 * 0.72; bh = H2 * 0.14
        for i, (lab, val, red) in enumerate(rows):
            p = _ramp(tl, t0 + i * gap, dur); y = H2 * (0.22 + i * 0.36)
            d.text((x0, y - 12 * SS), lab, font=f, fill=BLK + (255,), anchor='ls')
            d.rectangle((x0, y, x0 + bw * val / 100 * p, y + bh), fill=(RED if red else (60, 60, 60)) + (255,))
            if p > 0.95: d.text((x0 + bw * val / 100 * p + 14 * SS, y + bh / 2), f'{val:.0f}{unit}', font=f, fill=BLK + (255,), anchor='lm')
        return _done(im, size)
    return fn

def timeline(points, t0=0.2, dur=1.0, pad=0.12):
    """points: [(top_label, bottom_label)]; first at left, last at right, red dot pops as the line reaches it."""
    def fn(tl, size):
        im, d = _canvas(size); w, h = size; W2, H2 = w * SS, h * SS; p = _ramp(tl, t0, dur)
        xa, xb, y = W2 * pad, W2 * (1 - pad), H2 * 0.5; lw = 7 * SS
        d.line((xa, y, xa + (xb - xa) * p, y), fill=BLK + (255,), width=lw)
        n = len(points)
        for i, (top, bot) in enumerate(points):
            u = i / (n - 1); x = xa + (xb - xa) * u
            q = _clip((p - u) / 0.12 + 1) if p >= u - 1e-6 else 0
            if q <= 0: continue
            r = 22 * SS * (1 + 0.3 * math.sin(min(q, 1) * math.pi)); a = int(255 * min(1, q))
            d.ellipse((x - r, y - r, x + r, y + r), fill=RED + (a,))
            d.text((x, y - 50 * SS), top, font=font(FB, 64 * SS), fill=RED + (a,), anchor='ms')
            d.text((x, y + 60 * SS), bot, font=font(FB, 46 * SS), fill=BLK + (a,), anchor='mt')
        return _done(im, size)
    return fn
