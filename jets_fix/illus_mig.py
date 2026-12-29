"""Drawn MiG 1.44 illustrations (no free-licence photo exists). Side view + plan view, no markings."""
import sys
sys.path.insert(0, '/tmp/claude-0/s/068610786061/scratchpad/giants/tools')
from illus import Pic, metal
from PIL import Image, ImageDraw, ImageFont
G = (150, 156, 162); D = (96, 102, 110); N = (70, 74, 80)

def side(path):
    p = Pic(1700, 620)
    p.poly([(1180, 240), (1290, 40), (1390, 40), (1450, 240)], metal(D))                         # far fin
    p.poly([(1260, 420), (1330, 520), (1400, 520), (1420, 420)], metal(D))                       # far ventral fin
    body = [(60, 330), (180, 292), (380, 262), (600, 236), (1450, 232), (1600, 250), (1610, 400), (1450, 425), (900, 440), (560, 410), (360, 380), (180, 352)]
    p.poly(body, metal(G), box=(60, 232, 1610, 440))
    p.poly([(60, 330), (180, 292), (250, 284), (250, 366), (180, 352)], metal(N))                 # dark radome
    p.poly([(460, 392), (560, 400), (940, 410), (940, 500), (520, 500)], metal((118, 124, 130)))  # big ventral intake
    p.poly([(485, 412), (570, 416), (570, 488), (512, 488)], [(0, (25, 25, 28)), (1, (10, 10, 12))])  # intake mouth
    p.poly([(780, 330), (1450, 324), (1500, 350), (820, 364)], metal((128, 134, 140)))           # delta wing (edge-on)
    p.poly([(500, 312), (690, 300), (720, 318), (530, 332)], metal((128, 134, 140)))             # canard
    p.poly([(330, 266), (410, 206), (520, 186), (640, 200), (700, 238)], [(0, (40, 60, 80)), (0.4, (150, 190, 215)), (0.55, (60, 90, 115)), (1, (25, 40, 55))])  # canopy
    p.poly([(1220, 236), (1330, 20), (1420, 20), (1500, 236)], metal(G))                          # near fin
    p.poly([(1300, 425), (1380, 540), (1450, 540), (1470, 420)], metal(G))                        # near ventral fin
    for y in (262, 330):                                                                         # twin nozzles
        p.poly([(1600, y), (1680, y + 6), (1680, y + 58), (1600, y + 64)], metal((80, 78, 76)))
    return p.save(path)

def plan(path):
    p = Pic(1800, 1100); c = 550
    wing = [(760, c), (1360, c - 470), (1500, c - 470), (1580, c - 90), (1580, c + 90), (1500, c + 470), (1360, c + 470)]
    p.poly(wing, metal(G), box=(760, c - 470, 1580, c + 470))
    for sgn in (-1, 1):                                                                          # canards
        p.poly([(480, c + sgn * 60), (720, c + sgn * 290), (800, c + sgn * 290), (760, c + sgn * 60)], metal(G))
    body = [(40, c), (220, c - 70), (520, c - 120), (1580, c - 150), (1690, c - 140), (1690, c + 140), (1580, c + 150), (520, c + 120), (220, c + 70)]
    p.poly(body, metal(G), box=(40, c - 150, 1690, c + 150))
    p.poly([(40, c), (220, c - 70), (220, c + 70)], metal(N))
    p.poly([(300, c - 50), (400, c - 66), (580, c - 58), (580, c + 58), (400, c + 66), (300, c + 50)], [(0, (40, 60, 80)), (0.4, (150, 190, 215)), (0.6, (60, 90, 115)), (1, (25, 40, 55))])
    for sgn in (-1, 1):                                                                          # canted twin fins seen from above
        p.poly([(1300, c + sgn * 130), (1560, c + sgn * 220), (1620, c + sgn * 220), (1520, c + sgn * 130)], metal(D))
        p.poly([(1690, c + sgn * 60 - 50), (1760, c + sgn * 60 - 50), (1760, c + sgn * 60 + 50), (1690, c + sgn * 60 + 50)], metal((80, 78, 76)))
    return p.save(path, rot=14)

def tag(im):
    bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im); bg = bg.convert('RGB')
    return bg

if __name__ == '__main__':
    J = sys.argv[1]
    for name, fn in (('mig_ill_side', side), ('mig_ill_plan', plan)):
        im = fn(f'{J}/cut/{name}.png'); tag(im).save(f'{J}/img/{name}.png')
