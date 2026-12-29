"""Shaded illustration of the SNECMA C.450 Coléoptère (tail-sitter with annular wing), cut-out style."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
S = 260; Wd, Hd = 2800, 1500; X0, Y0 = 220, 750
R, Rr, xf, xb, rx, L = 0.64, 1.6, 4.9, 7.9, 0.5, 8.0
ys, xs = np.mgrid[0:Hd, 0:Wd].astype(float)
x = (xs - X0) / S; y = (ys - Y0) / S
img = np.ones((Hd, Wd, 3)); alpha = np.zeros((Hd, Wd))
def metal(v, base=0.78, tint=(0.97, 0.99, 1.03)):
    v = np.clip(v, -1, 1)
    b = base * (0.55 + 0.45 * np.sqrt(1 - v ** 2)) + 0.18 * np.exp(-((v + 0.5) / 0.12) ** 2) - 0.12 * np.clip(v, 0, 1)
    return np.clip(np.stack([b * tint[0], b * tint[1], b * tint[2]], -1), 0, 1)
def put(mask, col):
    global img, alpha
    img = np.where(mask[..., None], col, img); alpha = np.where(mask, 1.0, alpha)
# fuselage radius profile
r = np.where(x < 1.7, R * np.sqrt(np.clip(1 - (1 - x / 1.7) ** 2, 0, 1)), R)
r = np.where(x > L - 0.1, R * 0.82, r)
fus = (x >= 0) & (x <= L + 0.35) & (np.abs(y) <= r)
front_e = ((x - xf) / rx) ** 2 + (y / Rr) ** 2 <= 1
back_e = ((x - xb) / rx) ** 2 + (y / Rr) ** 2 <= 1
barrel = ((x >= xf) & (x <= xb) & (np.abs(y) <= Rr)) | back_e
# 1. fins/legs behind (top & bottom), drawn first so the barrel overlaps their roots
fins = Image.new('L', (Wd, Hd), 0); fd = ImageDraw.Draw(fins)
def P(px, py): return (X0 + px * S, Y0 + py * S)
for sgn in (-1, 1):
    fd.polygon([P(xb - 1.1, sgn * (Rr - 0.05)), P(xb - 0.1, sgn * (Rr + 0.62)), P(xb + 0.35, sgn * (Rr + 0.62)), P(xb + 0.15, sgn * (Rr - 0.05))], fill=255)
finm = np.array(fins) > 128
put(finm, metal(np.zeros_like(x), 0.7))
# 2. barrel outer
put(barrel, metal(y / Rr, 0.80))
# panel lines on the barrel (arcs parallel to the leading edge)
for xp in (xf + 1.0, xf + 2.0):
    e = np.abs(np.sqrt(((x - xp) / rx) ** 2 + (y / Rr) ** 2) - 1) < 0.006 * 3
    put(e & barrel & (x >= xp) & ~front_e, np.array([0.45, 0.47, 0.5]))
# 3. interior seen through the front opening
inner = metal(-y / Rr * 0.9, 0.5) * 0.85
put(front_e, inner)
# 4. fuselage, visible in front of the ring or through its opening
vis = fus & ((x <= xf) | front_e)
put(vis, metal(y / np.maximum(r, 1e-3), 0.84))
# nozzle
# fuselage panel lines
for xp in (2.4, 3.6):
    put(vis & (np.abs(x - xp - 0.06 * (y / R) ** 2) < 0.012), np.array([0.5, 0.52, 0.55]))
# cockpit glazing on the nose
glass = vis & (x > 0.35) & (x < 1.65) & (y < -0.15) & (y > -r * 0.95)
g = np.clip((x - 0.35) / 1.3, 0, 1)
gcol = np.stack([0.10 + 0.25 * g * 0, 0.16 + 0.1 * g, 0.26 + 0.12 * g], -1)
gcol = gcol + 0.55 * np.exp(-((y + 0.42) / 0.05) ** 2)[..., None] * (x < 1.3)[..., None]
put(glass, np.clip(gcol, 0, 1))
put(vis & (np.abs(x - 1.0) < 0.018) & (y < -0.12), np.array([0.35, 0.37, 0.4]))  # canopy frame
# side air intake
intake = (((x - 2.05) / 0.32) ** 2 + ((y - 0.1) / 0.28) ** 2 <= 1) & (x <= 2.05)
put(intake, np.array([0.12, 0.12, 0.14]))
put(intake & ~((((x - 2.07) / 0.28) ** 2 + ((y - 0.1) / 0.24) ** 2) <= 1), np.array([0.6, 0.62, 0.65]))
# leading-edge rim of the ring
rim = np.abs(np.sqrt(((x - xf) / rx) ** 2 + (y / Rr) ** 2) - 1) < 0.03
put(rim, metal(y / Rr, 0.95))
# fin seen edge-on on the near side + castor wheels at fin tips
over = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0)); od = ImageDraw.Draw(over)
od.polygon([P(xb - 1.1, -0.04), P(xb + 0.75, -0.03), P(xb + 0.75, 0.05), P(xb - 1.1, 0.05)], fill=(120, 124, 130, 255))
od.polygon([P(xb - 1.1, 0.05), P(xb + 0.75, 0.05), P(xb + 0.75, 0.09), P(xb - 1.1, 0.07)], fill=(80, 82, 88, 255))
for wx, wy in ((xb + 0.4, -(Rr + 0.62)), (xb + 0.4, Rr + 0.62), (xb + 0.8, 0.03)):
    od.ellipse([P(wx - 0.13, wy - 0.13), P(wx + 0.13, wy + 0.13)], fill=(28, 28, 30, 255))
    od.ellipse([P(wx - 0.05, wy - 0.05), P(wx + 0.05, wy + 0.05)], fill=(150, 150, 155, 255))
# small canards near the nose
for sgn in (-1, 1):
    od.polygon([P(1.75, sgn * R * 0.9), P(2.35, sgn * (R + 0.32)), P(2.6, sgn * (R + 0.32)), P(2.55, sgn * R * 0.9)], fill=(150, 154, 160, 255))
out = Image.fromarray((img * 255).astype(np.uint8)).convert('RGBA'); out.putalpha(Image.fromarray((alpha * 255).astype(np.uint8)))
out = Image.alpha_composite(out, over)
# thin dark outline, like the edge of a photo cut-out
a = np.array(out.split()[3]) > 128
edge = np.array(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))) > 128
ol = Image.new('RGBA', out.size, (70, 72, 78, 0)); ol.putalpha(Image.fromarray((edge * 200).astype(np.uint8)))
out = Image.alpha_composite(ol, out)
out = out.rotate(-12, resample=Image.BICUBIC, expand=True)   # nose up, as in transition flight
out = out.crop(out.split()[3].getbbox())
out = out.resize((out.size[0] // 2, out.size[1] // 2), Image.LANCZOS)
import sys
out.save(sys.argv[1])
bg = Image.new('RGBA', out.size, 'white'); bg.alpha_composite(out); bg.convert('RGB').save(sys.argv[2])
