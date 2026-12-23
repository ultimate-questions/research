#!/usr/bin/env python3
"""Draws ../fig_sawtooth.svg: exact single-site power against n (a static figure).

Values are the exact powers of the best size-<=0.05 cutoff at each n
(lib_a, asserted equal to lib_b).  The figure adds nothing that is not in
out/s1_single_site.txt; it only shows the saw-tooth.
"""
import os
import sys
from fractions import Fraction as F

import lib_a as A
import lib_b as B

sys.setrecursionlimit(10000)
P0, P1, ALPHA = F(1, 10), F(1, 5), F(1, 20)

N_LO, N_HI = 90, 160
Y_LO, Y_HI = 0.74, 1.00
W, H = 920, 470
ML, MR, MT, MB = 60, 190, 70, 50
PW, PH = W - ML - MR, H - MT - MB

SURFACE, INK, INK2, GRID, AXIS, SERIES = "#ffffff", "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#257de0"
FONT = 'system-ui, -apple-system, "Segoe UI", sans-serif'


def X(n):
    return ML + (n - N_LO) / (N_HI - N_LO) * PW


def Y(v):
    return MT + (Y_HI - v) / (Y_HI - Y_LO) * PH


def main():
    pts = []
    for n in range(N_LO, N_HI + 1):
        c = A.min_cutoff(n, P0, ALPHA)
        assert c == B.min_cutoff(n, P0, ALPHA)
        pw = A.sf(n, c, P1)
        assert pw == B.sf(n, c, P1)
        pts.append((n, float(pw)))
    power = dict(pts)
    o = []
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family=\'{FONT}\'>')
    o.append(f'<rect width="{W}" height="{H}" fill="{SURFACE}"/>')
    o.append(f'<text x="{ML}" y="28" font-size="16" font-weight="600" fill="{INK}">Exact power is a saw-tooth in the sample size</text>')
    o.append(f'<text x="{ML}" y="48" font-size="12" fill="{INK2}">One site, chance 1/10 against 1/5, best cutoff with size at most 0.05 at each n. '
             f'Power falls each time the cutoff steps up by one hit.</text>')
    # grid and y ticks
    for v in (0.75, 0.80, 0.85, 0.90, 0.95, 1.00):
        o.append(f'<line x1="{ML}" x2="{ML + PW}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{GRID}" stroke-width="1"/>')
        o.append(f'<text x="{ML - 8}" y="{Y(v) + 4:.1f}" font-size="11" fill="{INK2}" text-anchor="end" style="font-variant-numeric: tabular-nums">{v:.2f}</text>')
    # x axis
    o.append(f'<line x1="{ML}" x2="{ML + PW}" y1="{MT + PH}" y2="{MT + PH}" stroke="{AXIS}" stroke-width="1"/>')
    for n in range(N_LO, N_HI + 1, 10):
        o.append(f'<line x1="{X(n):.1f}" x2="{X(n):.1f}" y1="{MT + PH}" y2="{MT + PH + 4}" stroke="{AXIS}" stroke-width="1"/>')
        o.append(f'<text x="{X(n):.1f}" y="{MT + PH + 18}" font-size="11" fill="{INK2}" text-anchor="middle" style="font-variant-numeric: tabular-nums">{n}</text>')
    o.append(f'<text x="{ML + PW / 2:.1f}" y="{H - 10}" font-size="12" fill="{INK2}" text-anchor="middle">Eligible trials at the site (n)</text>')
    o.append(f'<text x="{ML - 44}" y="{MT - 10}" font-size="12" fill="{INK2}">Power at 1/5</text>')
    # reference lines (requirements), dashed, secondary ink, named with their number
    for v, name in ((0.90, "0.90  single-site requirement"), (0.95, "0.95  per site, two-site rule")):
        o.append(f'<line x1="{ML}" x2="{ML + PW}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{INK2}" stroke-width="1.5" stroke-dasharray="6 4"/>')
        o.append(f'<text x="{ML + PW + 8}" y="{Y(v) + 4:.1f}" font-size="11.5" fill="{INK2}">{name}</text>')
    # leader lines and labels for the four key sample sizes
    marks = [(109, "109: first n at 0.90", 0), (121, "121: at 0.90 from here on", 1),
             (135, "135: first n at 0.95", 0), (147, "147: at 0.95 from here on", 1)]
    for n, text, row in marks:
        ybase = Y(0.775) + row * 18
        o.append(f'<line x1="{X(n):.1f}" x2="{X(n):.1f}" y1="{Y(power[n]) + 7:.1f}" y2="{ybase - 12:.1f}" stroke="{AXIS}" stroke-width="1"/>')
        o.append(f'<text x="{X(n):.1f}" y="{ybase:.1f}" font-size="11.5" fill="{INK}" text-anchor="middle">{text}</text>')
    # the series
    d = " ".join(f"{'M' if i == 0 else 'L'}{X(n):.1f},{Y(v):.1f}" for i, (n, v) in enumerate(pts))
    o.append(f'<path d="{d}" fill="none" stroke="{SERIES}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
    for n, _, _ in marks:
        o.append(f'<circle cx="{X(n):.1f}" cy="{Y(power[n]):.1f}" r="4.5" fill="{SERIES}" stroke="{SURFACE}" stroke-width="2"/>')
    o.append('</svg>')
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fig_sawtooth.svg")
    with open(out, "w") as fh:
        fh.write("\n".join(o) + "\n")
    print("wrote", os.path.normpath(out))
    print("plotted points (n, exact power):")
    for n, v in pts:
        if n in (109, 110, 111, 119, 120, 121, 134, 135, 136, 143, 144, 146, 147):
            print(f"  {n}: {v:.6f}")


if __name__ == "__main__":
    main()
