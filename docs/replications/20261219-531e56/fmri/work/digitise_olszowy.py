#!/usr/bin/env python3
"""Digitise the positive-rate curves in Olszowy et al. 2019 Supplementary Figures 2 (4 mm) and 3 (8 mm)
from a 300-dpi rendering of the supplementary PDF (pdftoppm). Output: approximate positive rate (%) per
package at each assumed boxcar design, for chosen panels. Values are figure readings, not published numbers."""
import sys, numpy as np

def readppm(fn):
    with open(fn, 'rb') as f:
        assert f.readline().strip() == b'P6'
        l = f.readline()
        while l.startswith(b'#'):
            l = f.readline()
        w, h = map(int, l.split()); f.readline()
        return np.frombuffer(f.read(), dtype=np.uint8).reshape(h, w, 3).astype(int)

def find_boxes(a):
    """Find panel frames: long runs of dark pixels horizontally (top/bottom axis lines)."""
    dark = (a.sum(axis=2) < 150)
    rows = []
    for y in range(a.shape[0]):
        r = dark[y]
        # longest run
        idx = np.flatnonzero(r)
        if len(idx) < 400: continue
        # split into runs
        splits = np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1)
        for s in splits:
            if len(s) > 500:
                rows.append((y, s[0], s[-1]))
    return rows

COL = {  # nominal RGB of the curves
    'AFNI': (0, 255, 0), 'FSL': (0, 0, 255), 'SPM': (255, 0, 255), 'FAST': (255, 128, 0)}

def colour_mask(a, rgb, tol=90):
    d = np.abs(a - np.array(rgb)[None, None, :]).sum(axis=2)
    return d < tol

def main(fn, label):
    a = readppm(fn)
    rows = find_boxes(a)
    # group rows into frames: pairs of (top,bottom) with same x extents
    frames = {}
    for y, x0, x1 in rows:
        frames.setdefault((round(x0 / 6), round(x1 / 6)), []).append((y, x0, x1))
    panels = []
    for k, v in frames.items():
        ys = sorted(set(y for y, _, _ in v))
        # cluster consecutive ys
        groups = np.split(np.array(ys), np.flatnonzero(np.diff(ys) > 3) + 1)
        lines = [int(g.mean()) for g in groups]
        x0 = int(np.median([p[1] for p in v])); x1 = int(np.median([p[2] for p in v]))
        panels.append((x0, x1, lines))
    out = []
    for x0, x1, lines in sorted(panels):
        out.append((x0, x1, lines))
    return a, out

if __name__ == '__main__':
    fn = sys.argv[1]
    a, panels = main(fn, '')
    for p in panels:
        print('frame x0,x1:', p[0], p[1], 'horizontal dark lines at y:', p[2])

def digitise_panel(a, x0, x1, ytop, ybot, name):
    """Return dict package -> list of 16 values (designs 10..40 step 2)."""
    sub = a[ytop - 3:ybot + 4, x0:x1 + 1]
    res = {}
    # x extent of the curves: union over colours of columns with coloured pixels
    allcols = np.zeros(sub.shape[1], bool)
    masks = {}
    for k, rgb in COL.items():
        m = colour_mask(sub, rgb)
        masks[k] = m
        allcols |= m.any(axis=0)
    xs = np.flatnonzero(allcols)
    xa, xb = xs[0], xs[-1]
    ticks = [xa + (xb - xa) * i / 15.0 for i in range(16)]
    for k, m in masks.items():
        vals = []
        for i, t in enumerate(ticks):
            lo = int(round(t)) - 2; hi = int(round(t)) + 3
            if i == 0: lo, hi = int(round(t)), int(round(t)) + 5
            if i == 15: lo, hi = int(round(t)) - 4, int(round(t)) + 1
            ys = np.flatnonzero(m[:, max(lo, 0):hi].any(axis=1))
            if len(ys) == 0:
                vals.append(float('nan'))
            else:
                # at a vertex the line passes through a narrow y range; take the median row
                y = np.median(ys) + (ytop - 3)
                vals.append(round(100.0 * (ybot - y) / (ybot - ytop), 1))
        res[k] = vals
    return res

def report(fn, smoothing):
    a = readppm(fn)
    # frame geometry found with find_boxes(): left column x 544..1216, right column x 1428..2100
    panels = {
        'REST: FCP Beijing (TR=2s)': (544, 1216, 454, 732),
        'REST: FCP Cambridge (TR=3s)': (1428, 2100, 454, 732),
        'REST: NKI (TR=1.4s)': (544, 1216, 842, 1123),
        'REST: CRIC (TR=2s)': (544, 1216, 1229, 1510),
        'TASK: CRIC checkerboard (TR=2s) [true design 16]': (1428, 2100, 2004, 2285),
    }
    designs = list(range(10, 42, 2))
    print('==== %s (smoothing FWHM %s mm) ====' % (fn.split('/')[-1], smoothing))
    for name, (x0, x1, yt, yb) in panels.items():
        r = digitise_panel(a, x0, x1, yt, yb, name)
        print(name)
        print('  design  ' + ' '.join('%5d' % d for d in designs))
        for k in ['AFNI', 'FSL', 'SPM', 'FAST']:
            print('  %-6s  ' % k + ' '.join('%5.1f' % v for v in r[k]))

if __name__ == '__main__' and len(sys.argv) > 2:
    report(sys.argv[1], sys.argv[2])
