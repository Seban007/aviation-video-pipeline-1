import sys, os; sys.path.insert(0, '.')
exec(open('thumb.py').read().split("c = Image.new")[0])
def lavi():
    im = Image.open('cut/t_lavi_museum2.png').convert('RGBA'); a = np.array(im).astype(int)
    al = a[..., 3] > 140; ys = np.nonzero(al.any(1))[0]; y0, y1 = ys[0], ys[-1]
    lum = a[..., :3].mean(2); dark = (lum < 70); low = np.zeros_like(al); low[int(y0 + 0.62 * (y1 - y0)):] = True
    m = al & ~(dark & low)
    m = ndimage.binary_opening(m, iterations=4); lab, n = ndimage.label(m); sz = ndimage.sum(m, lab, range(1, n + 1))
    m = ndimage.binary_fill_holes(lab == np.argmax(sz) + 1)
    al2 = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)); im.putalpha(al2)
    return im.crop(al2.point(lambda v: 255 if v > 60 else 0).getbbox())
items = [('xf108_bw', 'XF-108 Rapier'), ('mig_ill_side', 'MiG 1.44'), ('f20_flight', 'F-20 Tigershark'), ('x32_side', 'Boeing X-32'),
         ('LAVI', 'IAI Lavi'), ('tsr2c_lynes', 'BAC TSR-2'), ('yf23_flight', 'Northrop YF-23'), ('arrowc_side', 'Avro Arrow')]
SS = 2; CW, CH = 1280 * SS, 720 * SS
c = Image.new('RGBA', (CW, CH), (255, 255, 255, 255)); d = ImageDraw.Draw(c); f = font(FB, 32 * SS)
cols, rows = 4, 2; cw = CW / cols; ch = CH / rows
for i, (k, name) in enumerate(items):
    im = lavi() if k == 'LAVI' else Image.open(f'cut/{k}.png') and cutout(k, (10000, 10000))
    s = min(300 * SS / im.size[0], 190 * SS / im.size[1]); im = im.resize((int(im.size[0] * s), int(im.size[1] * s)), Image.LANCZOS)
    cx = cw * (i % cols) + cw / 2; base = (262 if i < 4 else 572) * SS   # jet sits on this line
    c.alpha_composite(im, (int(cx - im.size[0] / 2), int(base - im.size[1])))
    d.text((cx, base + 42 * SS), name, font=f, fill=(6, 6, 6), anchor='mm')
c.convert('RGB').resize((1280, 720), Image.LANCZOS).save('/home/user/Eight_Jets_Thumbnail_Grid_v2.jpg', quality=95)
