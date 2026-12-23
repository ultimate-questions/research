"""Draw kaon-strange-quark.svg from calc/kaon_condensate_strange_quark.py.

Standard library only. Run from the repository root:
    python3 docs/examples/kaon_strange_quark_figure.py
Left panel: the density at which kaons condense in the nine published cases of
one model, against the strange quark mass relative to its present value.
Right panel: the change in the maximum neutron star mass in the four cases with
a published value, for a strange quark 10% lighter, 10% heavier and for no
condensate at all. Every number is an output of the calculation. Nothing here
is anyone's estimate of a hypothesis.
"""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
INK, MUTED, GRID, SURFACE = "#191919", "#666666", "#e6e6e6", "#ffffff"
LIGHTER, HEAVIER, LINE = "#257de0", "#f47230", "#9a9a9a"
FONT = "font-family='system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif'"

out = json.loads(subprocess.run([sys.executable, str(ROOT / "calc" / "kaon_condensate_strange_quark.py")],
                                capture_output=True, text=True, check=True).stdout)

FORMS = ("u", "2u2", "sqrt")
COUPLINGS = (("134", "weakest coupling"), ("222", "stronger"), ("310", "strongest"))
CASES = (("240", "134", "Stiff nuclear force, weakest coupling"), ("180", "134", "Softer nuclear force, weakest coupling"),
         ("240", "222", "Stiff nuclear force, stronger coupling"), ("180", "222", "Softer nuclear force, stronger coupling"))

W, H = 900, 440
TOP, BASE = 132, 372
LX0, LX1 = 64, 318          # left panel, plot area
RX0, RX1 = 664, 876         # right panel, plot area
XLO, XHI, YLO, YHI = 0.5, 1.5, 1.5, 6.5
DLO, DHI = -0.06, 0.42


def lx(scale):
    return LX0 + (scale - XLO) / (XHI - XLO) * (LX1 - LX0)


def ly(density):
    return BASE - (density - YLO) / (YHI - YLO) * (BASE - TOP)


def rx(change):
    return RX0 + (change - DLO) / (DHI - DLO) * (RX1 - RX0)


def text(px, py, s, size=12, fill=INK, anchor="start", weight="400", halo=False):
    ring = " stroke='%s' stroke-width='4' paint-order='stroke' stroke-linejoin='round'" % SURFACE if halo else ""
    return ("<text x='%.1f' y='%.1f' font-size='%d' fill='%s' text-anchor='%s' font-weight='%s'%s %s>%s</text>"
            % (px, py, size, fill, anchor, weight, ring, FONT, s))


def dot(px, py, fill, title, r=4.5):
    return ("<circle cx='%.1f' cy='%.1f' r='%.1f' fill='%s' stroke='%s' stroke-width='2'><title>%s</title></circle>"
            % (px, py, r, fill, SURFACE, title))


def diamond(px, py, title, r=6):
    pts = "%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" % (px, py - r, px + r, py, px, py + r, px - r, py)
    return "<polygon points='%s' fill='%s' stroke='%s' stroke-width='2'><title>%s</title></polygon>" % (pts, SURFACE, INK, title)


def signed(v):
    return ("+%.3f" % v) if v >= 0 else ("\u2212%.3f" % -v)


def thresholds(form, a3):
    key = "threshold_%s_a%s" % (form, a3)
    return [(0.5, out[key + "_scale_0p5"]), (0.9, out[key + "_scale_0p9"]), (1.0, out[key]),
            (1.1, out[key + "_scale_1p1"]), (1.5, out[key + "_scale_1p5"])]


def draw():
    lo, hi = out["threshold_change_pct_lighter_10pc_smallest"], out["threshold_change_pct_lighter_10pc_largest"]
    o = ["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' "
         "aria-labelledby='t d'>" % (W, H, W, H),
         "<title id='t'>A lighter strange quark in one model of neutron stars with a kaon condensate</title>",
         "<desc id='d'>Left: in all %d published cases the density at which kaons condense falls when the strange "
         "quark is made lighter, by %.1f to %.1f percent for a 10 percent change. Right: in the four cases with a "
         "published maximum mass, a 10 percent lighter strange quark changes the maximum neutron star mass by "
         "between %s and %s solar masses, while having no condensate at all raises it by %.2f to %.2f.</desc>"
         % (out["threshold_cases"], -lo, -hi,
            signed(min(out["mmax_change_lighter_10pc_k%s_a%s" % (k, a)] for k, a, _ in CASES)),
            signed(max(out["mmax_change_lighter_10pc_k%s_a%s" % (k, a)] for k, a, _ in CASES)),
            out["mmax_drop_from_condensate_min"], out["mmax_drop_from_condensate_max"]),
         "<rect width='%d' height='%d' fill='%s'/>" % (W, H, SURFACE),
         text(20, 28, "A lighter strange quark: kaons condense sooner, the mass limit barely moves", 16, INK, "start", "600"),
         text(20, 48, "One published model of neutron stars with a kaon condensate (1994), recomputed with the strange quark mass", 12, MUTED),
         text(20, 64, "scaled and everything else held fixed. A model result, benchmarked against the published tables. Not a measurement.", 12, MUTED)]
    # legend, shared by both panels
    o.append(dot(28, 88, LIGHTER, "10% lighter strange quark"))
    o.append(text(40, 92, "strange quark 10% lighter", 12))
    o.append(dot(206, 88, HEAVIER, "10% heavier strange quark"))
    o.append(text(218, 92, "10% heavier", 12))
    o.append(diamond(310, 88, "No condensate at all"))
    o.append(text(322, 92, "no condensate at all", 12))

    # ---- left panel
    o.append(text(LX0 - 44, TOP - 14, "Density at which kaons condense (nuclear density = 1)", 12, INK, "start", "600"))
    o.append("<rect x='%.1f' y='%d' width='%.1f' height='%d' fill='#f3f3f3'/>" % (lx(0.9), TOP, lx(1.1) - lx(0.9), BASE - TOP))
    for tick in (2, 3, 4, 5, 6):
        o.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (LX0, ly(tick), LX1, ly(tick), GRID))
        o.append(text(LX0 - 8, ly(tick) + 4, "%d" % tick, 11, MUTED, "end"))
    o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (LX0, BASE, LX1, BASE, MUTED))
    for scale, label in ((0.5, "half"), (1.0, "present"), (1.5, "1.5 times")):
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1'/>" % (lx(scale), BASE, lx(scale), BASE + 5, MUTED))
        o.append(text(lx(scale), BASE + 18, label, 11, MUTED, "middle"))
    o.append(text((LX0 + LX1) / 2, BASE + 38, "Strange quark mass relative to its present value", 11, MUTED, "middle"))
    for a3, label in COUPLINGS:
        ends = []
        for form in FORMS:
            pts = thresholds(form, a3)
            key = "threshold_%s_a%s" % (form, a3)
            o.append("<polyline points='%s' fill='none' stroke='%s' stroke-width='2' stroke-linejoin='round'/>"
                     % (" ".join("%.1f,%.1f" % (lx(s), ly(d)) for s, d in pts), LINE))
            ends.append(pts[-1][1])
        o.append(text(LX1 + 8, ly(sum(ends) / len(ends)) + 4, label, 11, INK))
    for a3, _ in COUPLINGS:
        for form in FORMS:
            pts = dict(thresholds(form, a3))
            o.append(dot(lx(0.9), ly(pts[0.9]), LIGHTER, "10%% lighter: %.2f times nuclear density" % pts[0.9], 3.5))
            o.append(dot(lx(1.1), ly(pts[1.1]), HEAVIER, "10%% heavier: %.2f times nuclear density" % pts[1.1], 3.5))
            o.append("<circle cx='%.1f' cy='%.1f' r='3' fill='%s' stroke='%s' stroke-width='1.5'><title>Present strange "
                     "quark mass: %.2f times nuclear density</title></circle>" % (lx(1.0), ly(pts[1.0]), INK, SURFACE, pts[1.0]))
    o.append(text(LX0 + 6, TOP + 14, "lower in all %d cases: by %.1f to %.1f%% for 10%% lighter" % (out["threshold_cases"], -lo, -hi),
                  11, INK, "start", "600", halo=True))

    # ---- right panel
    o.append(text(452, TOP - 14, "Change in the maximum star mass (solar masses)", 12, INK, "start", "600"))
    rows = [TOP + 30 + 60 * i for i in range(4)]
    for tick in (0.0, 0.1, 0.2, 0.3, 0.4):
        colour = MUTED if tick == 0 else GRID
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1'/>" % (rx(tick), TOP, rx(tick), BASE, colour))
        o.append(text(rx(tick), BASE + 18, "0" if tick == 0 else "+%.1f" % tick, 11, MUTED, "middle"))
    o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (RX0, BASE, RX1, BASE, MUTED))
    o.append(text((RX0 + RX1) / 2, BASE + 38, "Compared with the present strange quark mass", 11, MUTED, "middle"))
    for (k0, a3, label), py in zip(CASES, rows):
        first, second = label.split(", ")
        o.append(text(452, py - 2, first, 12, INK, "start", "600"))
        o.append(text(452, py + 13, second, 11, MUTED))
        lighter = out["mmax_change_lighter_10pc_k%s_a%s" % (k0, a3)]
        heavier = out["mmax_change_heavier_10pc_k%s_a%s" % (k0, a3)]
        none = out["mmax_normal_k%s" % k0] - out["mmax_k%s_a%s_1p0" % (k0, a3)]
        o.append(diamond(rx(none), py, "No condensate: %s solar masses" % signed(none)))
        o.append(text(rx(none), py - 12, "+%.2f" % none, 11, MUTED, "middle", halo=True))
        o.append(dot(rx(heavier), py + 5, HEAVIER, "10%% heavier: %s solar masses" % signed(heavier)))
        o.append(dot(rx(lighter), py - 5, LIGHTER, "10%% lighter: %s solar masses" % signed(lighter)))
        o.append(text(RX0 - 10, py - 1, signed(lighter), 11, INK, "end"))
        o.append(text(RX0 - 10, py + 13, signed(heavier), 11, INK, "end"))
        o.append("<circle cx='%.1f' cy='%.1f' r='3' fill='%s'/>" % (RX0 - 54, py - 5, LIGHTER))
        o.append("<circle cx='%.1f' cy='%.1f' r='3' fill='%s'/>" % (RX0 - 54, py + 9, HEAVIER))
    o.append("</svg>")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    (HERE / "kaon-strange-quark.svg").write_text(draw(), encoding="utf-8")
    print("wrote docs/examples/kaon-strange-quark.svg")
