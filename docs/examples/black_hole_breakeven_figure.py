"""Draw black-hole-breakeven.svg from calc/black_hole_breakeven.py.

Standard library only. Run from the repository root:
    python3 docs/examples/black_hole_breakeven_figure.py
Every mark is a share of ordinary matter formed into stars or other compact
objects. The first row is our universe. The next two are what a comparison
population would have to form to match our count of black holes: the thick bar
for the mass spectrum adopted from simulations of the first stars, the thin
line for all four spectra in the calculation. The last row is one model's six
worked cases for single episodes in small early halos. Nothing here is anyone's
estimate of a hypothesis.
"""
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

SPECTRA = ("", "_salpeter", "_top100", "_top1000")
ROUTES = ("", "_upper_route")


def span(prefix, names, spectra):
    values = [out["%s_%s%s_breakeven_share%s" % (prefix, n, s, r)] for n in names for s in spectra for r in ROUTES]
    return min(values), max(values)


OURS = out["ours_share_formed"]
NO_NUCLEI = span("no_nuclei", ("2", "3"), ("",))
NO_NUCLEI_ALL = span("no_nuclei", ("2", "3"), SPECTRA)
FIRST = span("first_stars", ("high", "low"), ("",))
FIRST_ALL = span("first_stars", ("high", "low"), SPECTRA)
CASES = sorted(out["model_%s_share" % k] for k in
               ("hd_cooling", "h2_fiducial", "h2_fast_rotation", "h2_turbulent", "h2_delayed"))
FLAGGED = out["model_h_cooling_share"]

W, H = 820, 400
LEFT, RIGHT, TOP, BOTTOM = 280, 64, 100, 54
LO, HI = 0.0003, 1.0
STEP = 60


def x(share):
    return LEFT + (math.log10(share) - math.log10(LO)) / (math.log10(HI) - math.log10(LO)) * (W - LEFT - RIGHT)


def pct(share):
    p = 100.0 * share
    if p < 0.1:
        return "%.2f%%" % p
    return ("%.1f%%" % p) if p < 10 else ("%.0f%%" % p)


def text(px, py, s, size=12, fill=INK, anchor="start", weight="400", halo=False):
    ring = " stroke='%s' stroke-width='4' paint-order='stroke' stroke-linejoin='round'" % SURFACE if halo else ""
    return ("<text x='%.1f' y='%.1f' font-size='%d' fill='%s' text-anchor='%s' font-weight='%s'%s %s>%s</text>"
            % (px, py, size, fill, anchor, weight, ring, FONT, s))


def bar(o, py, main, wide, what):
    o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='2' stroke-linecap='round'>"
             "<title>%s, all four mass spectra: %s to %s</title></line>"
             % (x(wide[0]), py, x(wide[1]), py, SERIES, what, pct(wide[0]), pct(wide[1])))
    for end in wide:
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='2'/>"
                 % (x(end), py - 5, x(end), py + 5, SERIES))
    o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='8' stroke-linecap='round'>"
             "<title>%s, adopted mass spectrum: %s to %s</title></line>"
             % (x(main[0]), py, x(main[1]), py, SERIES, what, pct(main[0]), pct(main[1])))
    o.append(text((x(main[0]) + x(main[1])) / 2, py - 11, "%s to %s" % (pct(main[0]), pct(main[1])), 12, INK,
                  "middle", "600", halo=True))
    o.append(text(x(wide[0]) - 8, py + 4, pct(wide[0]), 11, MUTED, "end", halo=True))
    o.append(text(x(wide[1]) + 8, py + 4, pct(wide[1]), 11, MUTED, halo=True))


def draw():
    rows = [TOP + 34 + STEP * i for i in range(4)]
    base = H - BOTTOM
    o = ["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' "
         "aria-labelledby='t d'>" % (W, H, W, H),
         "<title id='t'>Share of matter that must form into objects to match our count of black holes</title>",
         "<desc id='d'>Our universe has formed %s of its ordinary matter into stars. A world without nuclear bound "
         "states would match our count of black holes by forming between %s and %s of its matter into objects on "
         "the adopted mass spectrum and between %s and %s across four spectra. First-generation stars that burn "
         "would need between %s and %s on the adopted spectrum and between %s and %s across four. One model's "
         "worked cases for single episodes in small early halos give shares from %s to %s in five cases and %s in "
         "a sixth that its authors flag.</desc>"
         % (pct(OURS), pct(NO_NUCLEI[0]), pct(NO_NUCLEI[1]), pct(NO_NUCLEI_ALL[0]), pct(NO_NUCLEI_ALL[1]),
            pct(FIRST[0]), pct(FIRST[1]), pct(FIRST_ALL[0]), pct(FIRST_ALL[1]),
            pct(CASES[0]), pct(CASES[-1]), pct(FLAGGED)),
         "<rect width='%d' height='%d' fill='%s'/>" % (W, H, SURFACE),
         text(20, 28, "How much matter must form into objects to match our count of black holes", 16, INK, "start", "600"),
         text(20, 48, "Share of ordinary matter formed into stars or other compact objects. Thick bar: the mass spectrum", 12, MUTED),
         text(20, 64, "adopted from simulations of the first stars, on two counts of our own black holes. Thin line: the", 12, MUTED),
         text(20, 80, "same across four mass spectra. A threshold left of the dashed line: forming our share would beat our count.", 12, MUTED)]
    for tick in (0.001, 0.01, 0.1, 1.0):
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1'/>" % (x(tick), TOP, x(tick), base, GRID))
        o.append(text(x(tick), base + 18, ("%g%%" % (100.0 * tick)), 11, MUTED, "middle"))
    o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (LEFT, base, W - RIGHT, base, MUTED))
    o.append(text((LEFT + W - RIGHT) / 2, base + 38, "Share of ordinary matter, logarithmic scale", 11, MUTED, "middle"))
    px = x(OURS)
    o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1.5' stroke-dasharray='6 4'/>"
             % (px, TOP, px, base, MUTED))
    labels = (("Our universe", "share formed into stars so far"),
              ("To match us: no nuclear bound states", "everything above 2 to 3 solar masses collapses"),
              ("To match us: first-generation stars", "they burn, shown for comparison"),
              ("One model of small early halos", "share formed in one episode, six worked cases"))
    for (first, second), py in zip(labels, rows):
        o.append(text(20, py - 2, first, 12, INK, "start", "600"))
        o.append(text(20, py + 13, second, 11, MUTED))
    o.append("<circle cx='%.1f' cy='%d' r='6' fill='%s' stroke='%s' stroke-width='2'>"
             "<title>Our universe: %s of ordinary matter formed into stars</title></circle>"
             % (px, rows[0], SERIES, SURFACE, pct(OURS)))
    o.append(text(px + 12, rows[0] + 4, pct(OURS), 12, INK, "start", "600", halo=True))
    bar(o, rows[1], NO_NUCLEI, NO_NUCLEI_ALL, "No nuclear bound states")
    bar(o, rows[2], FIRST, FIRST_ALL, "First-generation stars")
    for share in CASES:
        o.append("<circle cx='%.1f' cy='%d' r='5' fill='%s' stroke='%s' stroke-width='2'>"
                 "<title>Worked case: %s</title></circle>" % (x(share), rows[3], SERIES, SURFACE, pct(share)))
    o.append("<circle cx='%.1f' cy='%d' r='5' fill='%s' stroke='%s' stroke-width='2'>"
             "<title>Worked case its authors flag: %s</title></circle>" % (x(FLAGGED), rows[3], SURFACE, SERIES, pct(FLAGGED)))
    o.append(text(x(CASES[0]), rows[3] - 12, pct(CASES[0]), 11, MUTED, "middle", halo=True))
    o.append(text(x(CASES[-1]), rows[3] - 12, pct(CASES[-1]), 11, MUTED, "middle", halo=True))
    o.append(text(x(FLAGGED), rows[3] - 12, pct(FLAGGED), 11, MUTED, "middle", halo=True))
    o.append(text(x(FLAGGED), rows[3] + 22, "flagged by its authors", 11, MUTED, "middle", halo=True))
    o.append("</svg>")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    (HERE / "black-hole-breakeven.svg").write_text(draw(), encoding="utf-8")
    print("wrote docs/examples/black-hole-breakeven.svg")
