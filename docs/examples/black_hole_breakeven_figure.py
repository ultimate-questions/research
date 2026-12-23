"""Draw black-hole-breakeven.svg from calc/black_hole_breakeven.py.

Standard library only. Run from the repository root:
    python3 docs/examples/black_hole_breakeven_figure.py
Each bar is a share of ordinary matter. The first is what our universe has put
into stars. The next two are what a world without heavy elements would have to
collapse to match our count of black holes, on two routes to that count. The
last is the range one model gives for metal-free gas. Nothing here is anyone's
estimate of a hypothesis.
"""
import importlib.util
import json
import math
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
INK, MUTED, GRID, SURFACE, SERIES = "#191919", "#666666", "#e6e6e6", "#ffffff", "#257de0"
FONT = "font-family='system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif'"

out = json.loads(subprocess.run([sys.executable, str(ROOT / "calc" / "black_hole_breakeven.py")],
                                capture_output=True, text=True, check=True).stdout)
spec = importlib.util.spec_from_file_location("black_hole_breakeven", ROOT / "calc" / "black_hole_breakeven.py")
calc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(calc)


def span(prefix, names):
    values = [out["%s_%s_breakeven_share" % (prefix, n)] for n in names]
    values += [out["%s_%s_breakeven_share_upper_route" % (prefix, n)] for n in names]
    return min(values), max(values)


OURS = calc.SHARE_IN_STARS                      # r-fukugita-baryons-in-stars
METAL_FREE = span("metal_free", ("high", "low"))  # c-black-hole-breakeven
NO_NUCLEI = span("no_nuclei", ("2", "3"))         # c-black-hole-breakeven
MODEL = (0.001, 0.5)                              # r-gurian-metal-free-efficiency

W, H = 760, 330
LEFT, RIGHT, TOP, BOTTOM = 250, 40, 84, 52
LO, HI = 0.0005, 1.0
STEP = 46


def x(share):
    return LEFT + (math.log10(share) - math.log10(LO)) / (math.log10(HI) - math.log10(LO)) * (W - LEFT - RIGHT)


def pct(share):
    p = 100.0 * share
    return ("%.1f%%" % p) if p < 10 else ("%.0f%%" % p)


def text(px, py, s, size=12, fill=INK, anchor="start", weight="400", halo=False):
    ring = " stroke='%s' stroke-width='4' paint-order='stroke' stroke-linejoin='round'" % SURFACE if halo else ""
    return ("<text x='%.1f' y='%.1f' font-size='%d' fill='%s' text-anchor='%s' font-weight='%s'%s %s>%s</text>"
            % (px, py, size, fill, anchor, weight, ring, FONT, s))


def bar(o, py, lo, hi):
    o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='6' stroke-linecap='round'/>"
             % (x(lo), py, x(hi), py, SERIES))
    o.append(text(x(lo) - 10, py + 4, pct(lo), 12, INK, "end", halo=True))
    o.append(text(x(hi) + 10, py + 4, pct(hi), 12, INK, halo=True))


def draw():
    rows = [TOP + 28 + STEP * i for i in range(4)]
    base = H - BOTTOM
    o = ["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' "
         "aria-labelledby='t d'>" % (W, H, W, H),
         "<title id='t'>Share of matter that must collapse to match our count of black holes</title>",
         "<desc id='d'>Our universe has put %s of its ordinary matter into stars. A world of stars without heavy "
         "elements would match our count of black holes by collapsing between %s and %s of its matter. A world "
         "without nuclear bound states would need between %s and %s. One model of star formation in gas without "
         "heavy elements gives shares from %s to %s.</desc>"
         % (pct(OURS), pct(METAL_FREE[0]), pct(METAL_FREE[1]), pct(NO_NUCLEI[0]), pct(NO_NUCLEI[1]),
            pct(MODEL[0]), pct(MODEL[1])),
         "<rect width='%d' height='%d' fill='%s'/>" % (W, H, SURFACE),
         text(20, 28, "How much matter a world without heavy elements must collapse", 16, INK, "start", "600"),
         text(20, 48, "Share of ordinary matter that ends in stars or other compact objects. Each bar runs from the", 12, MUTED),
         text(20, 64, "lowest to the highest value across the modelling choices in the calculation.", 12, MUTED)]
    for tick in (0.001, 0.01, 0.1, 1.0):
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1'/>" % (x(tick), TOP, x(tick), base, GRID))
        o.append(text(x(tick), base + 18, ("%g%%" % (100.0 * tick)), 11, MUTED, "middle"))
    o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (LEFT, base, W - RIGHT, base, MUTED))
    o.append(text((LEFT + W - RIGHT) / 2, base + 38, "Share of ordinary matter, logarithmic scale", 11, MUTED, "middle"))
    px = x(OURS)
    o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1.5' stroke-dasharray='6 4'/>"
             % (px, TOP, px, base, MUTED))
    labels = (("Our universe", "share of matter now in stars"),
              ("To match us: metal-free stars", "threshold, two routes to our count"),
              ("To match us: no nuclei at all", "threshold, two routes to our count"),
              ("One model of metal-free gas", "small early halos"))
    for (first, second), py in zip(labels, rows):
        o.append(text(20, py - 2, first, 12, INK, "start", "600"))
        o.append(text(20, py + 13, second, 11, MUTED))
    o.append("<circle cx='%.1f' cy='%d' r='6' fill='%s' stroke='%s' stroke-width='2'/>" % (px, rows[0], SERIES, SURFACE))
    o.append(text(px + 12, rows[0] + 4, pct(OURS), 12, INK, halo=True))
    bar(o, rows[1], *METAL_FREE)
    bar(o, rows[2], *NO_NUCLEI)
    bar(o, rows[3], *MODEL)
    o.append("</svg>")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    (HERE / "black-hole-breakeven.svg").write_text(draw(), encoding="utf-8")
    print("wrote docs/examples/black-hole-breakeven.svg")
