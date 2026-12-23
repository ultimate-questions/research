"""Draw kaon-strange-quark.svg from calc/kaon_condensate_strange_quark.py.

Standard library only. Run from the repository root:
    python3 docs/examples/kaon_strange_quark_figure.py
Left panel: the density at which kaons first appear in the nine published cases
of one model, against the strange quark mass relative to its present value.
Right panel: the change in the highest neutron star mass against the same
quantity, for the four cases scanned over a wide range. Each line ends where the
model's own rule calls the solution unrealistic. Every number is an output of
the calculation. Nothing here is anyone's estimate of a hypothesis.
"""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
INK, MUTED, GRID, SURFACE = "#191919", "#666666", "#e6e6e6", "#ffffff"
WEAKEST, STRONGER, STRONGEST = "#257de0", "#f47230", "#9a9a9a"
FONT = "font-family='system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif'"

out = json.loads(subprocess.run([sys.executable, str(ROOT / "calc" / "kaon_condensate_strange_quark.py")],
                                capture_output=True, text=True, check=True).stdout)

FORMS = ("u", "2u2", "sqrt")
COUPLINGS = (("134", "weakest coupling", WEAKEST), ("222", "stronger", STRONGER), ("310", "strongest", STRONGEST))
# (stiffness, coupling, label at the end of the line, colour, dash pattern)
CURVES = (("180", "134", "softer force, weakest", WEAKEST, "6 4"), ("240", "134", "stiff force, weakest", WEAKEST, ""),
          ("180", "222", "softer force, stronger", STRONGER, "6 4"), ("240", "222", "stiff force, stronger", STRONGER, ""))

W, H = 900, 440
TOP, BASE = 132, 372
LX0, LX1 = 64, 300          # left panel, plot area
RX0, RX1 = 480, 760         # right panel, plot area
XLO, XHI, YLO, YHI = 0.5, 1.5, 1.5, 6.5
SLO, SHI, DLO, DHI = 0.3, 2.0, -0.08, 0.17


def lx(scale):
    return LX0 + (scale - XLO) / (XHI - XLO) * (LX1 - LX0)


def ly(density):
    return BASE - (density - YLO) / (YHI - YLO) * (BASE - TOP)


def rx(scale):
    return RX0 + (scale - SLO) / (SHI - SLO) * (RX1 - RX0)


def ry(change):
    return BASE - (change - DLO) / (DHI - DLO) * (BASE - TOP)


def text(px, py, s, size=12, fill=INK, anchor="start", weight="400", halo=False):
    ring = " stroke='%s' stroke-width='4' paint-order='stroke' stroke-linejoin='round'" % SURFACE if halo else ""
    return ("<text x='%.1f' y='%.1f' font-size='%d' fill='%s' text-anchor='%s' font-weight='%s'%s %s>%s</text>"
            % (px, py, size, fill, anchor, weight, ring, FONT, s))


def dot(px, py, fill, title, r=4.5):
    return ("<circle cx='%.1f' cy='%.1f' r='%.1f' fill='%s' stroke='%s' stroke-width='2'><title>%s</title></circle>"
            % (px, py, r, fill, SURFACE, title))


def signed(v):
    return ("+%.3f" % v) if v >= 0 else ("\u2212%.3f" % -v)


def thresholds(form, a3):
    key = "threshold_%s_a%s" % (form, a3)
    return [(0.5, out[key + "_scale_0p5"]), (0.9, out[key + "_scale_0p9"]), (1.0, out[key]),
            (1.1, out[key + "_scale_1p1"]), (1.5, out[key + "_scale_1p5"])]


def curve(k0, a3):
    """(strange quark mass over its present value, change in the highest mass), as far as the model's rule allows."""
    name = "k%s_a%s" % (k0, a3)
    present = out["curve_%s_1p0" % name]
    pts, i = [], 0
    while True:
        s = round(0.3 + 0.1 * i, 1)
        key = "curve_%s_%s" % (name, ("%.1f" % s).replace(".", "p"))
        if key not in out:
            return pts
        pts.append((s, out[key] - present))
        i += 1


def sample(px, py, colour, dash=""):
    extra = " stroke-dasharray='%s'" % dash if dash else ""
    return "<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='2'%s/>" % (px, py, px + 22, py, colour, extra)


def draw():
    lo, hi = out["threshold_change_pct_lighter_10pc_smallest"], out["threshold_change_pct_lighter_10pc_largest"]
    o = ["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' "
         "aria-labelledby='t d'>" % (W, H, W, H),
         "<title id='t'>The strange quark mass in one model of neutron stars with a kaon condensate</title>",
         "<desc id='d'>Left: in all %d published cases the density at which kaons first appear falls when the strange "
         "quark is made lighter, by %.1f to %.1f percent for a 10 percent change. Right: the highest neutron star mass "
         "against the strange quark mass in four cases. It is lowest at %.1f to %.1f times the present strange quark "
         "mass and no step of a tenth of the present mass moves it by more than %.3f solar masses. Over the eight "
         "published cases a strange quark 10 percent lighter lowers it in %d and raises it in %d.</desc>"
         % (out["threshold_cases"], -lo, -hi, out["curve_lowest_at_min"], out["curve_lowest_at_max"],
            out["curve_largest_step"], out["mmax_falls_when_lighter_cases"], out["mmax_rises_when_lighter_cases"]),
         "<rect width='%d' height='%d' fill='%s'/>" % (W, H, SURFACE),
         text(20, 28, "A lighter strange quark: kaons appear sooner, but the mass limit has no fixed direction", 16, INK, "start", "600"),
         text(20, 48, "One published model of neutron stars with a kaon condensate (1994), recomputed with the strange quark mass", 12, MUTED),
         text(20, 64, "scaled and everything else held fixed. A model result, benchmarked against the published tables. Not a measurement.", 12, MUTED)]
    # legend, shared by both panels: colour is the coupling, the dash is the nuclear force
    px = 24
    for label, colour, dash, width in (("weakest coupling", WEAKEST, "", 112), ("stronger", STRONGER, "", 64),
                                       ("strongest (left panel only)", STRONGEST, "", 190),
                                       ("stiff nuclear force", INK, "", 124), ("softer (right panel only)", INK, "6 4", 0)):
        o.append(sample(px, 88, colour, dash))
        o.append(text(px + 28, 92, label, 12))
        px += width + 28

    # ---- left panel
    o.append(text(LX0 - 44, TOP - 14, "Density at which kaons first appear (nuclear density = 1)", 12, INK, "start", "600"))
    for tick in (2, 3, 4, 5, 6):
        o.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (LX0, ly(tick), LX1, ly(tick), GRID))
        o.append(text(LX0 - 8, ly(tick) + 4, "%d" % tick, 11, MUTED, "end"))
    o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (LX0, BASE, LX1, BASE, MUTED))
    o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1' stroke-dasharray='2 3'/>" % (lx(1.0), TOP, lx(1.0), BASE, MUTED))
    for scale, label in ((0.5, "half"), (1.0, "present"), (1.5, "1.5 times")):
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1'/>" % (lx(scale), BASE, lx(scale), BASE + 5, MUTED))
        o.append(text(lx(scale), BASE + 18, label, 11, MUTED, "middle"))
    o.append(text((LX0 + LX1) / 2, BASE + 38, "Strange quark mass relative to its present value", 11, MUTED, "middle"))
    for a3, label, colour in COUPLINGS:
        ends = []
        for form in FORMS:
            pts = thresholds(form, a3)
            o.append("<polyline points='%s' fill='none' stroke='%s' stroke-width='2' stroke-linejoin='round'/>"
                     % (" ".join("%.1f,%.1f" % (lx(s), ly(d)) for s, d in pts), colour))
            ends.append(pts[-1][1])
        o.append(text(LX1 + 8, ly(sum(ends) / len(ends)) + 4, label, 11, INK))
    for a3, _, colour in COUPLINGS:
        for form in FORMS:
            pts = dict(thresholds(form, a3))
            o.append("<circle cx='%.1f' cy='%.1f' r='4' fill='%s' stroke='%s' stroke-width='2'><title>Present strange "
                     "quark mass: %.2f times nuclear density. 10%% lighter: %.2f. 10%% heavier: %.2f.</title></circle>"
                     % (lx(1.0), ly(pts[1.0]), colour, SURFACE, pts[1.0], pts[0.9], pts[1.1]))
    o.append(text(LX0 + 6, TOP + 14, "falls in all %d cases:" % out["threshold_cases"], 11, INK, "start", "600", halo=True))
    o.append(text(LX0 + 6, TOP + 28, "by %.1f to %.1f%% for 10%% lighter" % (-lo, -hi), 11, INK, "start", "600", halo=True))

    # ---- right panel
    o.append(text(RX0 - 44, TOP - 14, "Change in the highest star mass (solar masses)", 12, INK, "start", "600"))
    for tick in (-0.05, 0.0, 0.05, 0.10, 0.15):
        colour = MUTED if tick == 0 else GRID
        o.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (RX0, ry(tick), RX1, ry(tick), colour))
        o.append(text(RX0 - 8, ry(tick) + 4, "0" if tick == 0 else signed(tick)[:-1], 11, MUTED, "end"))
    o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (RX0, BASE, RX1, BASE, MUTED))
    o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1' stroke-dasharray='2 3'/>" % (rx(1.0), TOP, rx(1.0), BASE, MUTED))
    for scale, label in ((0.5, "half"), (1.0, "present"), (1.5, "1.5 times"), (2.0, "twice")):
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1'/>" % (rx(scale), BASE, rx(scale), BASE + 5, MUTED))
        o.append(text(rx(scale), BASE + 18, label, 11, MUTED, "middle"))
    o.append(text((RX0 + RX1) / 2, BASE + 38, "Strange quark mass relative to its present value", 11, MUTED, "middle"))
    lows = []
    for k0, a3, label, colour, dash in CURVES:
        pts = curve(k0, a3)
        extra = " stroke-dasharray='%s'" % dash if dash else ""
        o.append("<polyline points='%s' fill='none' stroke='%s' stroke-width='2' stroke-linejoin='round'%s/>"
                 % (" ".join("%.1f,%.1f" % (rx(s), ry(d)) for s, d in pts), colour, extra))
        nudge = 16 if abs(pts[-1][1]) < 0.01 else 4      # keep a label that ends on the zero line clear of it
        o.append(text(rx(pts[-1][0]) + 8, ry(pts[-1][1]) + nudge, label, 11, INK, "start", "400", halo=True))
        lows.append((min(pts, key=lambda r: r[1]), colour, label))
    for (s, d), colour, label in lows:
        o.append("<circle cx='%.1f' cy='%.1f' r='5' fill='%s' stroke='%s' stroke-width='2.5'><title>%s: lowest at %.1f times "
                 "the present strange quark mass, %s solar masses from the present value</title></circle>"
                 % (rx(s), ry(d), SURFACE, colour, label, s, signed(d)))
    o.append(text(20, H - 10, "Rings mark the lowest point of each line. A line ends where the model's own rule calls the solution unrealistic. "
                  "The calculation sits up to %.3f above the published tables." % out["mmax_published_max_abs_dev"], 11, MUTED))
    o.append("</svg>")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    (HERE / "kaon-strange-quark.svg").write_text(draw(), encoding="utf-8")
    print("wrote docs/examples/kaon-strange-quark.svg")
