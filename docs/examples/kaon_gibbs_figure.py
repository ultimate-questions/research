"""Draw kaon-gibbs-strange-quark.svg from the two kaon condensation calculations.

Standard library only. Run from the repository root:
    python3 docs/examples/kaon_gibbs_figure.py
Both panels show the change in the highest neutron star mass against the strange
quark mass relative to its present value, in the same model. Left: the transition
built with the Maxwell construction (calc/kaon_condensate_strange_quark.py).
Right: built with Gibbs conditions in bulk, which in this model is possible only if
the state at the end of the range of the condensate angle is admitted as a phase
(calc/kaon_condensate_gibbs.py). A line ends where its calculation stops being usable. Every number is an output of one
of the two calculations. Nothing here is anyone's estimate of a hypothesis.
"""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
INK, MUTED, GRID, SURFACE = "#191919", "#666666", "#e6e6e6", "#ffffff"
WEAKEST, LATTICE = "#257de0", "#00b894"
FONT = "font-family='system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif'"


def run(script):
    return json.loads(subprocess.run([sys.executable, str(ROOT / "calc" / script)],
                                     capture_output=True, text=True, check=True).stdout)


maxwell = run("kaon_condensate_strange_quark.py")
gibbs = run("kaon_condensate_gibbs.py")

# (stiffness, coupling, name, colour, dash pattern)
LEFT = (("180", "134", "softer force, weakest coupling", WEAKEST, "6 4"),
        ("240", "134", "stiff force, weakest coupling", WEAKEST, ""))
RIGHT = LEFT + (("180", "157", "softer force, lattice coupling", LATTICE, "6 4"),
                ("240", "157", "stiff force, lattice coupling", LATTICE, ""))

W, H = 900, 452
TOP, BASE = 150, 384
PANELS = {"left": (64, 404), "right": (520, 860)}
SLO, SHI, DLO, DHI = 0.5, 2.0, -0.08, 0.17


def px(panel, scale):
    x0, x1 = PANELS[panel]
    return x0 + (scale - SLO) / (SHI - SLO) * (x1 - x0)


def py(change):
    return BASE - (change - DLO) / (DHI - DLO) * (BASE - TOP)


def text(x, y, s, size=12, fill=INK, anchor="start", weight="400", halo=False):
    ring = " stroke='%s' stroke-width='4' paint-order='stroke' stroke-linejoin='round'" % SURFACE if halo else ""
    return ("<text x='%.1f' y='%.1f' font-size='%d' fill='%s' text-anchor='%s' font-weight='%s'%s %s>%s</text>"
            % (x, y, size, fill, anchor, weight, ring, FONT, s))


def signed(v):
    return ("+%.3f" % v) if v >= 0 else ("\u2212%.3f" % -v)


def tag(scale):
    return ("%.1f" % scale).replace(".", "p")


def points(out, prefix, k0, a3):
    """(strange quark mass over its present value, change in the highest mass) for every scale the calculation kept."""
    name = "k%s_a%s" % (k0, a3)
    present = out["%s_%s_1p0" % (prefix, name)]
    pts = []
    for i in range(16):
        s = round(0.5 + 0.1 * i, 1)
        key = "%s_%s_%s" % (prefix, name, tag(s))
        if key in out:
            pts.append((s, out[key] - present))
    return pts


def sample(x, y, colour, dash=""):
    extra = " stroke-dasharray='%s'" % dash if dash else ""
    return "<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='2'%s/>" % (x, y, x + 22, y, colour, extra)


def panel(o, which, heading, sub, series, out, prefix, markers):
    x0, x1 = PANELS[which]
    o.append(text(x0 - 44, TOP - 30, heading, 12, INK, "start", "600"))
    o.append(text(x0 - 44, TOP - 14, sub, 11, MUTED))
    for tick in (-0.05, 0.0, 0.05, 0.10, 0.15):
        colour = MUTED if tick == 0 else GRID
        o.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (x0, py(tick), x1, py(tick), colour))
        o.append(text(x0 - 8, py(tick) + 4, "0" if tick == 0 else signed(tick)[:-1], 11, MUTED, "end"))
    o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (x0, BASE, x1, BASE, MUTED))
    o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1' stroke-dasharray='2 3'/>"
             % (px(which, 1.0), TOP, px(which, 1.0), BASE, MUTED))
    for scale, label in ((0.5, "half"), (1.0, "present"), (1.5, "1.5 times"), (2.0, "twice")):
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1'/>" % (px(which, scale), BASE, px(which, scale), BASE + 5, MUTED))
        o.append(text(px(which, scale), BASE + 18, label, 11, MUTED, "middle"))
    o.append(text((x0 + x1) / 2, BASE + 38, "Strange quark mass relative to its present value", 11, MUTED, "middle"))
    for k0, a3, name, colour, dash in series:
        pts = points(out, prefix, k0, a3)
        extra = " stroke-dasharray='%s'" % dash if dash else ""
        o.append("<polyline points='%s' fill='none' stroke='%s' stroke-width='2' stroke-linejoin='round'%s/>"
                 % (" ".join("%.1f,%.1f" % (px(which, s), py(d)) for s, d in pts), colour, extra))
    if markers:
        for k0, a3, name, colour, dash in series:
            for s, d in points(out, prefix, k0, a3):
                o.append("<circle cx='%.1f' cy='%.1f' r='4' fill='%s' stroke='%s' stroke-width='2'><title>%s, strange quark at %.1f "
                         "times its present mass: %s solar masses from the present value</title></circle>"
                         % (px(which, s), py(d), colour, SURFACE, name, s, signed(d)))


def draw():
    lo, hi = gibbs["gibbs_change_lighter_10pc_min"], gibbs["gibbs_change_lighter_10pc_max"]
    o = ["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' "
         "aria-labelledby='t d'>" % (W, H, W, H),
         "<title id='t'>The strange quark mass and the highest neutron star mass in one model, with the transition built two ways</title>",
         "<desc id='d'>Two panels with the same axes. Left, Maxwell construction: the highest mass is lowest near the present "
         "strange quark mass in one case and at 0.7 times it in the other, and rises on both sides. Right, Gibbs conditions in "
         "bulk with the state at the end of the range of the condensate angle admitted as a phase: in all four cases shown the highest mass falls steadily as the strange quark gets heavier. A strange quark 10 "
         "percent lighter raises it in %d of %d cases, by %.3f to %.3f solar masses.</desc>"
         % (gibbs["gibbs_rises_when_lighter_cases"], gibbs["gibbs_cases"], lo, hi),
         "<rect width='%d' height='%d' fill='%s'/>" % (W, H, SURFACE),
         text(20, 28, "The 1994 model gives no firm answer: the direction depends on how the transition is built", 16, INK, "start", "600"),
         text(20, 48, "One published model of neutron stars with a kaon condensate (1994), recomputed with the strange quark mass scaled and", 12, MUTED),
         text(20, 64, "everything else held fixed. Vertical axis: change in the highest star mass, in solar masses. Model results, not measurements.", 12, MUTED)]
    x = 24
    for label, colour, dash, width in (("weakest published coupling", WEAKEST, "", 168),
                                       ("coupling from a lattice value (right panel only)", LATTICE, "", 286),
                                       ("stiff nuclear force", INK, "", 124), ("softer nuclear force", INK, "6 4", 0)):
        o.append(sample(x, 88, colour, dash))
        o.append(text(x + 28, 92, label, 12))
        x += width + 28
    panel(o, "left", "Maxwell construction", "each piece of matter neutral by itself; tested against the published tables",
          LEFT, maxwell, "curve", False)
    panel(o, "right", "Gibbs conditions, with the end state of the condensate angle", "a published analysis finds no mixed phase without that state",
          RIGHT, gibbs, "gibbs_curve", True)
    # one plain statement inside each panel
    o.append(text(px("left", 1.08), py(0.158), "no fixed direction:", 11, INK, "start", "600", halo=True))
    o.append(text(px("left", 1.08), py(0.158) + 14, "lowest at 0.7 and at 1.0 times present", 11, INK, "start", "600", halo=True))
    o.append(text(px("right", 1.08), py(0.158), "one direction in all cases:", 11, INK, "start", "600", halo=True))
    o.append(text(px("right", 1.08), py(0.158) + 14, "lighter quark, higher limit", 11, INK, "start", "600", halo=True))
    o.append(text(20, H - 10, "Right panel: dots are the computed points. Coulomb and surface energies are left out. A line ends where the "
                  "construction no longer exists or fails its own test.", 11, MUTED))
    o.append("</svg>")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    (HERE / "kaon-gibbs-strange-quark.svg").write_text(draw(), encoding="utf-8")
    print("wrote docs/examples/kaon-gibbs-strange-quark.svg")
