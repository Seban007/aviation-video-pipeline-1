"""Infamous Atlas dark basemap: Natural Earth (public domain) -> three raster levels.
usage: basemap.py <assets dir with geojson> <out dir>"""
import json, sys, numpy as np, cv2
from multiprocessing import Pool
from pyproj import Transformer
A, O = sys.argv[1], sys.argv[2]
CRS = "+proj=lcc +lat_1=33 +lat_2=45 +lat_0=39 +lon_0=-96 +units=km +datum=WGS84"
T = Transformer.from_crs(4326, CRS, always_xy=True)
SEA, LAND, HOT = (0x17, 0x12, 0x0E), (0x2C, 0x26, 0x21), (0x34, 0x2D, 0x27)   # BGR
# name: x0,y0,x1,y1 (km), px per km, source scale
LEV = {'L0': (-3000, -2100, 3000, 2100, 1.5, '50m'),
       'L1': (250, -250, 1350, 1000, 6.0, '10m'),
       'L2': (620, 230, 780, 350, 36.0, '10m')}

def rings(f):
    for ft in json.load(open(f'{A}/{f}.geojson'))['features']:
        g = ft['geometry']
        if not g: continue
        P = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates'] if g['type'] == 'MultiPolygon' else []
        yield ft['properties'], P

def make(n):
    x0, y0, x1, y1, s, src = LEV[n]
    W, H = int((x1-x0)*s), int((y1-y0)*s)
    im = np.zeros((H, W, 3), np.uint8); im[:] = SEA
    def px(r):
        r = np.asarray(r, float)[:, :2]
        r = r[(r[:, 0] > -170) & (r[:, 0] < -30) & (r[:, 1] > 5) & (r[:, 1] < 80)]
        if len(r) < 3: return None
        # densify long edges so parallels curve correctly
        k = np.maximum(1, np.ceil(np.abs(np.diff(r, axis=0)).max(1) / .5)).astype(int)
        r = np.concatenate([a + (b-a)*np.linspace(0, 1, m, endpoint=False)[:, None] for a, b, m in zip(r[:-1], r[1:], k)] + [r[-1:]])
        x, y = T.transform(r[:, 0], r[:, 1])
        p = np.stack([(np.array(x)-x0)*s, (y1-np.array(y))*s], 1)
        if p[:, 0].max() < 0 or p[:, 1].max() < 0 or p[:, 0].min() > W or p[:, 1].min() > H: return None
        return np.round(p*16).astype(np.int32)
    lands, lines = [], []
    for _, P in rings('ne_50m_admin_0_countries'):
        for poly in P:
            q = px(poly[0])
            if q is not None: lands.append(q)
    if src == '10m': lands = []
    for pr, P in rings(f'ne_{src}_admin_1_states_provinces_lakes'):
        if pr.get('iso_a2') not in ('US', 'CA', 'MX'): continue
        for poly in P:
            q = px(poly[0])
            if q is not None: lands.append(q); lines.append(q)
    for q in lands: cv2.fillPoly(im, [q], LAND, cv2.LINE_AA, 4)
    lw = {'L0': 2, 'L1': 3, 'L2': 5}[n]
    for q in lines: cv2.polylines(im, [q], True, (0x5E, 0x55, 0x4C), lw, cv2.LINE_AA, 4)
    for _, P in rings(f'ne_{src}_lakes'):
        for poly in P:
            q = px(poly[0])
            if q is not None:
                cv2.fillPoly(im, [q], SEA, cv2.LINE_AA, 4); cv2.polylines(im, [q], True, (0x50, 0x49, 0x42), lw-1, cv2.LINE_AA, 4)
    # low-frequency paper mottling
    rng = np.random.default_rng(7)
    m = cv2.resize(rng.normal(0, 1, (H//160+2, W//160+2)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    m += .6*cv2.resize(rng.normal(0, 1, (H//40+2, W//40+2)).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
    im = np.clip(im*(1+.055*m[..., None]), 0, 255).astype(np.uint8)
    np.save(f'{O}/{n}.npy', im); np.save(f'{O}/{n}_half.npy', cv2.resize(im, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
    cv2.imwrite(f'{O}/{n}_prev.jpg', cv2.resize(im, (1100, int(1100*H/W)), interpolation=cv2.INTER_AREA)); return n, W, H

if __name__ == '__main__':
    with Pool(3) as p: print(p.map(make, LEV))
    for k, (lo, la) in dict(crown=(-87.365, 41.417), chicago=(-87.65, 41.926), tucson=(-110.97, 32.22), bohemia=(-89.88, 46.14), lima=(-84.105, 40.74)).items(): print(k, [round(v) for v in T.transform(lo, la)])
