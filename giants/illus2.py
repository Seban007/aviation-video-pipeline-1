"""Drawn illustrations for subjects with no free photo: KM ekranoplan, Stratolaunch, Hindenburg (no markings)."""
import sys
sys.path.insert(0, '/tmp/claude-0/s/068610786061/scratchpad/giants/tools')
from illus import Pic, metal
from PIL import Image

def km(path):
    p = Pic(1800, 560); hull = (150, 158, 166); w = (232, 234, 236)
    p.poly([(1500, 260), (1560, 40), (1700, 40), (1720, 270)], metal(w))                       # tail fin
    p.poly([(1440, 70), (1780, 60), (1790, 92), (1440, 100)], metal(w))                         # T-tail stabiliser
    for i in range(2): p.ell((1580 + i * 0 - 50, 44 + i * 28 - 20, 1700, 44 + i * 28 + 20), metal((120, 125, 132)))  # tail engines
    body = [(40, 330), (120, 250), (300, 215), (1500, 215), (1720, 260), (1730, 300), (1500, 360), (300, 375), (110, 370)]
    p.poly(body, metal(w), box=(40, 215, 1730, 375))
    p.poly([(40, 330), (110, 370), (300, 375), (1500, 360), (1480, 395), (300, 405), (100, 395)], metal((60, 70, 80)))  # dark hull bottom
    p.poly([(140, 248), (230, 222), (300, 222), (290, 255), (160, 262)], [(0, (40, 60, 80)), (0.5, (150, 190, 215)), (1, (30, 45, 60))])  # cockpit
    p.poly([(700, 330), (1180, 320), (1260, 395), (760, 410)], metal(hull))                    # stubby main wing
    p.poly([(820, 400), (900, 400), (900, 450), (820, 450)], metal((90, 95, 100)))              # wingtip float
    for k in range(4):                                                                         # 8 nose engines (4 visible pairs)
        x = 330 + k * 70; p.ell((x, 250 + k * 6, x + 160, 300 + k * 6), metal((115, 120, 128)))
    p.line([(300, 300), (1500, 300)], (190, 30, 30), 5)                                        # red cheat line
    return p.save(path)

def strato(path):
    p = Pic(1800, 900); w = (236, 238, 240)
    p.poly([(60, 470), (1740, 470), (1740, 540), (60, 540)], metal(w), box=(60, 470, 1740, 540))   # wing (plan view)
    for cx in (620, 1180):                                                                     # two fuselages
        p.poly([(cx - 40, 120), (cx, 60), (cx + 40, 120), (cx + 40, 820), (cx, 850), (cx - 40, 820)], metal(w, 0.9), box=(cx - 40, 60, cx + 40, 850))
        p.poly([(cx - 170, 790), (cx + 170, 790), (cx + 170, 820), (cx - 170, 820)], metal(w))  # tailplanes
    p.poly([(620, 800), (1180, 800), (1180, 822), (620, 822)], metal(w))                       # joined tail
    for x in (300, 420, 520, 1280, 1380, 1500):                                                # six engine pods
        p.poly([(x - 28, 420), (x + 28, 420), (x + 28, 520), (x - 28, 520)], metal((120, 126, 134)))
    return p.save(path, rot=-12)

def hind(path):
    p = Pic(1800, 420); s = (200, 202, 206)
    env = [(40, 210)] + [(40 + 1700 * i / 40, 210 - 160 * (1 - ((i / 40) * 2 - 1) ** 2) ** 0.55 * (1 if i > 4 else 0.85)) for i in range(1, 40)] + [(1740, 210)]
    low = [(x, 420 - y) for x, y in env[::-1]]
    p.poly(env + low, [(0, (150, 152, 158)), (0.25, (238, 240, 242)), (0.55, (200, 203, 208)), (1, (110, 112, 118))], box=(40, 50, 1740, 370))
    for x in range(200, 1700, 120): p.line([(x, 70 + 0.0 * x), (x, 350)], (175, 178, 184), 1)
    p.poly([(1560, 150), (1740, 60), (1760, 60), (1700, 175)], metal(s)); p.poly([(1560, 270), (1740, 360), (1760, 360), (1700, 245)], metal(s))  # fins
    p.poly([(380, 345), (560, 345), (540, 385), (400, 385)], metal((150, 150, 155)))           # control car
    for x in (700, 1150): p.ell((x, 330, x + 70, 372), metal((120, 122, 128)))                 # engine cars
    return p.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in (('km', km), ('strato', strato), ('hind_ill', hind)):
        im = fn(f'{out}/cut/{name}.png')
        bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im); bg.convert('RGB').save(f'{out}/img/{name}.png')
