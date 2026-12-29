"""Shaded cut-out style illustrations for subjects with no free photo."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
S = 2
def grad(size, stops):
    """vertical gradient, stops = [(pos 0..1, (r,g,b)), ...]"""
    w, h = size; ys = np.linspace(0, 1, h)
    out = np.zeros((h, 3))
    for c in range(3): out[:, c] = np.interp(ys, [p for p, _ in stops], [col[c] for _, col in stops])
    return Image.fromarray(np.repeat(out[:, None, :], w, 1).astype(np.uint8))
def metal(c, k=1.0):
    c = np.array(c, float)
    return [(0, tuple(np.clip(c * 0.75 * k, 0, 255))), (0.22, tuple(np.clip(c * 1.08 + 30, 0, 255))), (0.32, tuple(np.clip(c * 1.15 + 45, 0, 255))),
            (0.6, tuple(np.clip(c * 0.92, 0, 255))), (1, tuple(np.clip(c * 0.55, 0, 255)))]
class Pic:
    def __init__(self, w, h): self.im = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0))
    def poly(self, pts, stops, box=None, outline=(60, 62, 68)):
        pts = [(x * S, y * S) for x, y in pts]
        m = Image.new('L', self.im.size, 0); ImageDraw.Draw(m).polygon(pts, fill=255)
        bb = box and tuple(v * S for v in box) or m.getbbox()
        g = Image.new('RGB', self.im.size); g.paste(grad((int(bb[2] - bb[0]) + 1, int(bb[3] - bb[1]) + 1), stops), (int(bb[0]), int(bb[1])))
        self.im.paste(g, (0, 0), m)
        if outline: ImageDraw.Draw(self.im).line(pts + [pts[0]], fill=outline + (255,), width=2 * S, joint='curve')
    def ell(self, box, stops, outline=(40, 40, 44)):
        b = [v * S for v in box]; m = Image.new('L', self.im.size, 0); ImageDraw.Draw(m).ellipse(b, fill=255)
        g = Image.new('RGB', self.im.size); g.paste(grad((int(b[2] - b[0]) + 1, int(b[3] - b[1]) + 1), stops), (int(b[0]), int(b[1])))
        self.im.paste(g, (0, 0), m)
        if outline: ImageDraw.Draw(self.im).ellipse(b, outline=outline + (255,), width=2 * S)
    def line(self, pts, col, w=2):
        ImageDraw.Draw(self.im).line([(x * S, y * S) for x, y in pts], fill=col + (255,), width=int(w * S))
    def save(self, path, rot=0):
        im = self.im
        if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
        im = im.crop(im.split()[3].getbbox()); im = im.resize((im.size[0] // S, im.size[1] // S), Image.LANCZOS)
        w, h = im.size; m = int(w * 0.06); c = Image.new('RGBA', (w + 2 * m, h + 2 * m), (0, 0, 0, 0)); c.paste(im, (m, m))
        c.save(path); return c

def nucleon(path):
    p = Pic(1500, 620); teal = (80, 170, 175); white = (236, 238, 240)
    # rear deck & capsule housing between twin fins (behind body)
    p.poly([(820, 250), (1380, 240), (1430, 250), (1440, 330), (820, 330)], metal(white))
    p.poly([(1250, 150), (1330, 140), (1420, 245), (1260, 250)], metal(teal))       # far tail fin
    # reactor capsule (domed cylinder on the rear deck)
    p.poly([(900, 205), (1220, 205), (1250, 255), (900, 255)], metal((200, 205, 212)))
    p.ell((860, 205, 940, 255), metal((215, 220, 228)))
    for x in (980, 1060, 1140): p.line([(x, 207), (x, 253)], (120, 124, 130), 2)
    # main body side
    body = [(60, 400), (90, 330), (180, 300), (420, 290), (520, 250), (760, 240), (820, 300), (1450, 300), (1470, 330), (1460, 420), (1400, 440), (90, 440)]
    p.poly(body, [(0, (250, 250, 252)), (0.25, (240, 242, 245)), (0.5, teal), (0.8, (60, 140, 146)), (1, (35, 90, 95))], box=(60, 240, 1470, 445))
    # wrap-around canopy
    p.poly([(430, 292), (520, 200), (600, 168), (740, 165), (790, 240), (770, 292)], [(0, (40, 60, 80)), (0.35, (150, 190, 215)), (0.5, (60, 90, 115)), (1, (25, 40, 55))])
    p.line([(600, 168), (590, 292)], (200, 205, 210), 4)
    p.poly([(1270, 160), (1350, 150), (1450, 300), (1290, 300)], metal(teal))         # near tail fin
    p.line([(100, 352), (1455, 352)], (230, 232, 236), 5)                               # chrome strip
    p.line([(100, 358), (1455, 358)], (120, 124, 130), 2)
    # wheels with chrome caps, front grille & headlight
    for cx in (290, 1180):
        p.ell((cx - 95, 345, cx + 95, 535), [(0, (30, 30, 32)), (1, (10, 10, 12))])
        p.ell((cx - 50, 390, cx + 50, 490), metal((210, 212, 218)))
        p.ell((cx - 16, 424, cx + 16, 456), metal((150, 150, 155)))
    p.ell((62, 340, 112, 380), [(0, (255, 250, 220)), (1, (200, 190, 150))])
    p.poly([(62, 395), (140, 395), (140, 430), (75, 430)], metal((190, 192, 198)))
    for y in (402, 412, 422): p.line([(70, y), (136, y)], (90, 92, 96), 2)
    return p.save(path)

def slam(path):
    p = Pic(1700, 520); body = (226, 228, 232)
    p.poly([(1450, 250), (1600, 120), (1660, 120), (1600, 255)], metal((200, 204, 210)))   # top fin
    p.poly([(1440, 300), (1600, 430), (1660, 430), (1600, 300)], metal((185, 190, 196)))   # lower fin
    # fuselage: pointed nose, long body, nozzle
    p.poly([(40, 275), (200, 235), (420, 218), (1560, 215), (1600, 225), (1600, 325), (1560, 335), (420, 332), (200, 315)], metal(body), box=(40, 215, 1600, 335))
    # chin air intake scoop
    p.poly([(300, 320), (330, 345), (900, 350), (900, 330), (420, 330)], metal((170, 174, 180)))
    p.poly([(300, 320), (330, 345), (345, 330)], [(0, (20, 20, 22)), (1, (40, 40, 44))])
    p.poly([(1600, 228), (1650, 236), (1650, 314), (1600, 322)], metal((90, 92, 98)))        # nozzle
    p.poly([(330, 230), (420, 160), (470, 160), (430, 225)], metal((205, 208, 214)))         # canard
    p.poly([(1450, 262), (1610, 262), (1650, 280), (1450, 288)], metal((170, 175, 182)))     # side fin edge-on
    for x in (700, 1000, 1300): p.line([(x, 218), (x, 332)], (150, 154, 160), 2)
    return p.save(path, rot=4)

def kosmos(path):
    p = Pic(1700, 620); gold = (205, 165, 80); grey = (190, 194, 200)
    p.poly([(330, 120), (1250, 120), (1250, 160), (330, 160)], metal((70, 80, 110)))      # far radar antenna panel
    p.poly([(300, 230), (1280, 230), (1280, 390), (300, 390)], metal(grey))               # main body
    for x in (520, 760, 1000): p.line([(x, 232), (x, 388)], (130, 134, 140), 2)
    p.poly([(1280, 245), (1340, 245), (1340, 375), (1280, 375)], metal(gold))             # instrument ring
    # radiator cone + reactor at the far end
    p.poly([(300, 230), (300, 390), (110, 350), (110, 270)], metal((160, 164, 170)))
    for i in range(1, 7): x = 300 - i * 27; p.line([(x, 230 + i * 5.7), (x, 390 - i * 5.7)], (110, 112, 118), 2)
    p.poly([(110, 270), (110, 350), (40, 340), (40, 280)], metal(gold))
    p.ell((25, 280, 55, 340), metal((180, 140, 60)))
    p.poly([(330, 460), (1250, 460), (1250, 500), (330, 500)], metal((70, 80, 110)))      # near radar antenna panel
    for y0, y1 in ((160, 230), (390, 460)):
        for x in (500, 1050): p.line([(x, y0), (x, y1)], (90, 92, 98), 4)
    p.poly([(1340, 280), (1420, 280), (1420, 340), (1340, 340)], metal((150, 154, 160)))  # engine block
    return p.save(path, rot=-8)

if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in (('nucleon', nucleon), ('slam', slam), ('kosmos', kosmos)):
        im = fn(f'{out}/cut/{name}.png')
        bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im); bg.convert('RGB').save(f'{out}/img/{name}.png')

def nautilus(path):
    p = Pic(1700, 420); hull = (78, 82, 90)
    p.poly([(820, 180), (850, 70), (1010, 70), (1060, 180)], metal(hull))                 # sail
    p.poly([(870, 110), (820, 104), (820, 118), (870, 124)], metal(hull))                 # sail planes
    for x in (900, 940, 980): p.line([(x, 70), (x, 30 if x != 940 else 10)], (40, 42, 46), 5)
    p.poly([(60, 250), (140, 200), (300, 178), (1400, 175), (1560, 205), (1640, 240), (1560, 285), (1400, 305), (300, 305), (140, 290)], metal(hull), box=(60, 175, 1640, 305))
    p.poly([(1560, 205), (1660, 150), (1690, 150), (1640, 240)], metal(hull))              # rudder top
    p.poly([(1560, 285), (1660, 330), (1690, 330), (1640, 240)], metal(hull))
    p.poly([(1480, 238), (1600, 232), (1610, 250), (1480, 252)], metal((60, 62, 68)))      # stern plane
    p.line([(300, 190), (1400, 188)], (130, 134, 140), 2)
    for x, t in ((240, '5'), (330, '7'), (420, '1')): pass
    return p.save(path)
if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[2] == 'sub':
    pass
