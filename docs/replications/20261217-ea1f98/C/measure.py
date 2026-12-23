"""Packet C. Run python3 measure.py offline with figure5.csv beside this script.
Optional regeneration with PyMuPDF 1.26.6 and the original versioned PDF:
python3 measure.py 0807.3697v1.pdf > new.csv
No network requests. Page points use a top-left origin and downward vertical.
"""
import csv
import hashlib
import math
from pathlib import Path
import sys

PDF_SHA256 = "add8e8778d05154e7ad3081cc1f0d02f646c940923e87648745d83332ca57346"
# Page 18 outer frame, in page points, rounded to 0.001 pt.
LEFT, TOP, RIGHT, BOTTOM = 140.805, 152.951, 452.659, 464.805
LN10 = math.log(10)


def extract(pdf):
    import fitz
    payload = Path(pdf).read_bytes()
    if hashlib.sha256(payload).hexdigest() != PDF_SHA256:
        raise ValueError("Use the specified arXiv:0807.3697v1 PDF.")
    with fitz.open(stream=payload, filetype="pdf") as doc:
        page = doc[17]
        drawings = page.get_drawings()
        frame = drawings[0]["rect"]
        assert tuple(round(c, 3) for c in frame) == (LEFT, TOP, RIGHT, BOTTOM)
        # Only solid unclosed stroke spanning from lower edge back to lower edge.
        candidates = [d for d in drawings
                      if d["dashes"] == "[] 0" and d["type"] == "s"
                      and not d["closePath"] and d["rect"].x0 > LEFT + 1
                      and abs(d["rect"].y1 - BOTTOM) < .001]
        assert len(candidates) == 1
        lines = candidates[0]["items"]
        assert len(lines) == 173
        pts = [lines[0][1]]
        for kind, a, b in lines:
            assert kind == "l" and a == pts[-1] and b.x >= a.x
            pts.append(b)
        writer = csv.writer(sys.stdout, lineterminator="\n")
        writer.writerow(["u_pt", "v_pt"])
        writer.writerows((f"{p.x:.3f}", f"{p.y:.3f}") for p in pts)


def read_points():
    with Path(__file__).with_name("figure5.csv").open(newline="") as source:
        raw = [(float(u),float(v)) for u,v in list(csv.reader(source))[1:]]
    assert len(raw) == 174 and raw[0][1] == raw[-1][1] == BOTTOM
    return [(-10 + 20*(u-LEFT)/(RIGHT-LEFT), -10 + 20*(BOTTOM-v)/(BOTTOM-TOP))
            for u,v in raw]


def segment(a, b, c, d, floor, ratios):
    """Integrate from x=a to b. Log y coordinate interpolates between c and d."""
    dx = b - a
    if not ratios:
        return dx * ((c-floor)+(d-floor)) / 2
    # A=10^x, B=10^y. Integral (B-10^floor) dA, exact on log-linear segments.
    # Mean of 10^(x+y) via expm1 also handles slopes near -1.
    z = LN10 * (dx + (d-c))
    mean = 10**(a+c) * (math.expm1(z)/z if z else 1.0)
    return LN10 * dx * mean - 10**(floor+a) * math.expm1(LN10 * dx)


def fraction(points, lo, hi, ratios=False):
    """Intersect each strip with the box. No coverage beyond the traced path."""
    pieces = []
    for (x,y), (u,v) in zip(points,points[1:]):
        if u < x:
            raise ValueError("Path must progress rightwards")
        if x == u or x >= hi or u <= lo:
            continue
        a, b = max(lo, x), min(hi, u)
        cuts = [a, b]
        if y != v:
            for level in (lo, hi):
                cross = x + (u-x)*(level-y)/(v-y)
                if a < cross < b:
                    cuts.append(cross)
        cuts.sort()
        def height(t):
            return max(lo, min(hi, y + (v-y)*(t-x)/(u-x)))
        for start, end in zip(cuts, cuts[1:]):
            c,d = height(start), height(end)
            if c > lo or d > lo:
                pieces.append(segment(start, end, c, d, lo, ratios))
    side = 10**hi - 10**lo if ratios else hi - lo
    return math.fsum(pieces) / side**2


def known_shapes():
    for ratios in [False, True]:
        for limit in [1, 5, 10]:
            wide = 2 * limit
            mid = 1/(1+10**limit) if ratios else .5
            side = 10**limit-10**(-limit)
            inverse = ((2*limit*LN10 - 10**(-limit)*side) / side**2
                       if ratios else .5)
            checks = [
                ([(-wide, -wide),(wide, -wide)], 0.0),
                ([(-wide, wide),(wide, wide)], 1.0),
                ([(-wide, 0),(wide, 0)], mid),
                ([(-wide, -wide),(wide, wide)], .5),
                ([(-wide, wide),(wide, -wide)], inverse),
                ([(-limit,-limit),(-limit,0),(0,0),(0,-limit)], mid**2),
            ]
            for points, expected in checks:
                result = fraction(points, -limit, limit, ratios)
                if not math.isclose(result, expected, rel_tol=2e-12, abs_tol=0):
                    raise AssertionError((points, limit, ratios, expected, result))


def measure():
    known_shapes()
    points = read_points()
    print("36 shape checks passed")
    print("endpoints, highest vertex", points[0], points[-1], max(points,key=lambda p:p[1]))
    print("vertical segments",sum(a[0]==b[0] for a,b in zip(points,points[1:])))
    rounded = [(round(x,2),round(y,2)) for x,y in points]
    print("box measure fraction rounded_trace absolute_difference relative_difference")
    for bound,ratios in [(10,False),(5,False),(10,True)]:
        base = fraction(points,-bound,bound,ratios)
        approx = fraction(rounded,-bound,bound,ratios)
        diff = abs(base-approx)
        print(bound, "ratios" if ratios else "log", *(f"{n:.12g}" for n in
              [base,approx,diff,diff/base]))


if __name__ == "__main__":
    if len(sys.argv) == 1:
        measure()
    elif len(sys.argv) == 2:
        extract(sys.argv[1])
    else:
        raise SystemExit(__doc__)
