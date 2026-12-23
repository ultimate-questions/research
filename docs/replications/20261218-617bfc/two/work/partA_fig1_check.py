#!/usr/bin/env python3
"""Check that Fig. 1 of gr-qc/0211082v4 (file emerge2.ps, a Maple plot) is the curve of Eq.(20),
(V-V_f)/(V_i-V_f) = (exp(x)-1)^2 with x = (phi-phi_f)/alpha.  The PostScript file is read as text only.
Usage: python3 -I partA_fig1_check.py /path/to/emerge2.ps
"""
import re, sys, numpy as np
src = open(sys.argv[1], encoding='latin-1').read().splitlines()
segs = []
for ln in src:
    m = re.match(r'^\s*NP\s+(-?\d+)\s+(-?\d+)\s+m\s+(-?\d+)\s+(-?\d+)\s+l\s*$', ln)
    if m: segs.append(tuple(int(v) for v in m.groups()))
P = np.array(sorted(set([(a, b) for a, b, c, d in segs] + [(c, d) for a, b, c, d in segs])), float)
print("line segments of the form 'NP x y m x y l':", len(segs), "; distinct end points:", len(P), "; coordinate ranges:", P.min(0), P.max(0))
# tick labels in the file: value v at coordinate 576 + 3741 v ; abscissa x at 692 + 719.2 (x + 7)
xval = (P[:, 0] - 692)/719.2 - 7
yval = (P[:, 1] - 576)/3741.0
res = np.abs(yval - (np.exp(xval) - 1)**2)
on = res < 0.01
print(f"  points within 0.01 of (e^x-1)^2: {on.sum()} of {len(P)};  they span x in [{xval[on].min():.2f}, {xval[on].max():.2f}], value in [{yval[on].min():.3f}, {yval[on].max():.3f}]")
print(f"  max residual among those: {res[on].max():.4f}")
off = P[~on]
print("  remaining points (axes and tick marks): distinct ordinates:", sorted(set(off[:, 1].astype(int)))[:12], "...")
