"""Draw njl-strange-quark.svg from the calculation with a computed vacuum term.

Standard library only. Run from the repository root:
    python3 docs/examples/njl_strange_quark_figure.py
Left panel: the highest mass of a compact star against the strange quark mass of the
Lagrangian, for two parameter sets of the quark model and two sets of nucleon couplings,
with the nucleon mass held fixed. Right panel: the change of that mass for a strange
quark one tenth lighter, against how far the nucleon mass is let follow the strange
quark mass.
Every number is an output of calc/njl_strange_quark_mass_limit.py. Nothing here is
anyone's estimate of a hypothesis.
"""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
INK, MUTED, GRID, SURFACE, GREY = "#191919", "#666666", "#e6e6e6", "#ffffff", "#9a9a9a"
BLUE, ORANGE = "#257de0", "#f47230"
BAND = "#f1f1f1"
FONT = "font-family='system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif'"

out = json.loads(subprocess.run([sys.executable, str(ROOT / "calc" / "njl_strange_quark_mass_limit.py")],
                                capture_output=True, text=True, check=True).stdout)

# colour is the parameter set of the quark model, the line style is the set of nucleon couplings
SERIES = (("rkh_gm1", BLUE, "", "RKH, GM1"), ("hk_gm1", ORANGE, "", "HK, GM1"),
          ("rkh_gm3", BLUE, " stroke-dasharray='7 4'", "RKH, GM3"), ("hk_gm3", ORANGE, " stroke-dasharray='7 4'", "HK, GM3"))
FACTORS = tuple(round(0.5 + 0.1 * i, 1) for i in range(11))
CONTENTS = tuple(10 * i for i in range(9))
SHORT = {"quark core": "a star with a quark core", "nucleon star at the transition": "a star of nucleons about to form a quark core",
         "nucleons": "a star of nucleons"}


def text(x, y, s, size=12, fill=INK, anchor="start", weight="400", halo=False):
    ring = " stroke='%s' stroke-width='4' paint-order='stroke' stroke-linejoin='round'" % SURFACE if halo else ""
    return ("<text x='%.1f' y='%.1f' font-size='%d' fill='%s' text-anchor='%s' font-weight='%s'%s %s>%s</text>"
            % (x, y, size, fill, anchor, weight, ring, FONT, s))


def tag(x):
    return ("%g" % x).replace(".", "p")


def spread(wanted, gap):
    """Move label heights apart so that neighbours are at least `gap` apart, keeping their order."""
    order = sorted(range(len(wanted)), key=lambda i: wanted[i])
    ys = [wanted[i] for i in order]
    for _ in range(200):
        moved = False
        for a in range(len(ys) - 1):
            if ys[a + 1] - ys[a] < gap:
                mid = 0.5 * (ys[a] + ys[a + 1])
                ys[a], ys[a + 1] = mid - gap / 2, mid + gap / 2
                moved = True
        if not moved:
            break
    placed = [0.0] * len(wanted)
    for rank, i in enumerate(order):
        placed[i] = ys[rank]
    return placed


W, H = 920, 600
TOP, BASE = 150, 450
LEFT, RIGHT = (64, 344), (520, 800)
MLO, MHI = 1.4, 2.2
DLO, DHI = -0.04, 0.06
MEASURED = 1.937                    # PSR J1614-2230, as in the calculation


def ly(mass):
    return BASE - (mass - MLO) / (MHI - MLO) * (BASE - TOP)


def lx(factor):
    return LEFT[0] + (factor - 0.5) * (LEFT[1] - LEFT[0])


def ry(change):
    return BASE - (change - DLO) / (DHI - DLO) * (BASE - TOP)


def rx(content):
    return RIGHT[0] + content / 80.0 * (RIGHT[1] - RIGHT[0])


def end_labels(parts, ends, x1):
    placed = spread([e[1] for e in ends], 15)
    for (x_end, y_line), y_text, (_, colour, dash, words) in zip(ends, placed, SERIES):
        parts.append("<line x1='%.1f' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (x_end + 4, y_line, x1 + 10, y_text, GREY))
        parts.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='2'%s/>" % (x1 + 13, y_text, x1 + 35, y_text, colour, dash))
        parts.append(text(x1 + 41, y_text + 4, words, 11))


parts = ["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' "
         "aria-labelledby='t1 d1'>" % (W, H, W, H),
         "<title id='t1'>The highest star mass against the strange quark mass when the vacuum term of quark matter is computed</title>",
         "<desc id='d1'>Left: four lines, all rising with the strange quark mass. Right: the change for a strange quark one tenth lighter "
         "rises with the strange content of the nucleon and crosses zero between 27 and 61 MeV. The two lattice averages, 41.0 and 44.9 MeV, lie among the crossings.</desc>",
         "<rect width='%d' height='%d' fill='%s'/>" % (W, H, SURFACE),
         text(24, 34, "With the vacuum term computed, a lighter strange quark lowers the limit, until the nucleon follows it", 17, weight="600"),
         text(24, 56, "Quark matter from the model of Nambu and Jona-Lasinio, with two parameter sets (blue RKH, orange HK), joined to nucleon matter",
              12, MUTED),
         text(24, 73, "with two sets of couplings (solid GM1, dashed GM3). Only the strange quark mass of the Lagrangian is changed.", 12, MUTED)]

# ---------------- left panel
x0, x1 = LEFT
parts.append(text(x0, TOP - 44, "Highest star mass, nucleon mass held fixed", 13, weight="600"))
parts.append(text(x0, TOP - 28, "solar masses", 11, MUTED))
for mass in (1.4, 1.6, 1.8, 2.0, 2.2):
    parts.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (x0, ly(mass), x1, ly(mass), GRID))
    parts.append(text(x0 - 8, ly(mass) + 4, "%.1f" % mass, 11, MUTED, "end"))
for f in (0.5, 0.75, 1.0, 1.25, 1.5):
    parts.append(text(lx(f), BASE + 18, "%g" % f, 11, MUTED, "middle"))
parts.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (x0, BASE, x1, BASE, GREY))
parts.append(text((x0 + x1) / 2, BASE + 38, "strange quark mass, in units of the fitted one", 12, MUTED, "middle"))
parts.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1' stroke-dasharray='2 3'/>" % (lx(1.0), TOP, lx(1.0), BASE, GREY))
parts.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (x0, ly(MEASURED), x1, ly(MEASURED), INK))
parts.append(text(x0 + 6, ly(MEASURED) - 6, "PSR J1614-2230: %.3f" % MEASURED, 11, INK, halo=True))
ends = []
for label, colour, dash, words in SERIES:
    masses = [out["highest_mass_%s_factor_%s" % (label, tag(f))] for f in FACTORS]
    pts = " ".join("%.1f,%.1f" % (lx(f), ly(m)) for f, m in zip(FACTORS, masses))
    parts.append("<polyline points='%s' fill='none' stroke='%s' stroke-width='2' stroke-linejoin='round'%s/>" % (pts, colour, dash))
    for f, m in zip(FACTORS, masses):
        kind = out["kind_%s_factor_%s" % (label, tag(f))]
        tip = "%s, %g times the fitted strange quark mass: %.3f solar masses, %s" % (words, f, m, SHORT[kind])
        parts.append("<circle cx='%.1f' cy='%.1f' r='8' fill='%s' fill-opacity='0'><title>%s</title></circle>" % (lx(f), ly(m), colour, tip))
        parts.append("<circle cx='%.1f' cy='%.1f' r='3' fill='%s' stroke='%s' stroke-width='1.5' pointer-events='none'/>"
                     % (lx(f), ly(m), colour if kind == "quark core" else SURFACE, colour))
    ends.append((lx(FACTORS[-1]), ly(masses[-1])))
end_labels(parts, ends, x1)

# ---------------- right panel
x0, x1 = RIGHT
parts.append(text(x0, TOP - 44, "Change for a strange quark one tenth lighter", 13, weight="600"))
parts.append(text(x0, TOP - 28, "solar masses, against how far the nucleon mass follows", 11, MUTED))
lo = min(out["three_light_quark_masses_response_rkh"], out["three_light_quark_masses_response_hk"])
hi = max(out["three_light_quark_masses_response_rkh"], out["three_light_quark_masses_response_hk"])
parts.append("<rect x='%.1f' y='%d' width='%.1f' height='%d' fill='%s'/>" % (rx(lo), TOP, rx(hi) - rx(lo), BASE - TOP, BAND))
for change in (-0.04, -0.02, 0.0, 0.02, 0.04, 0.06):
    parts.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>"
                 % (x0, ry(change), x1, ry(change), INK if change == 0.0 else GRID))
    parts.append(text(x0 - 8, ry(change) + 4, "%+.2f" % change if change else "0", 11, MUTED, "end"))
for c in (0, 20, 40, 60, 80):
    parts.append(text(rx(c), BASE + 18, "%d" % c, 11, MUTED, "middle"))
parts.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (x0, BASE, x1, BASE, GREY))
parts.append(text((x0 + x1) / 2, BASE + 38, "strange content of the nucleon in MeV", 12, MUTED, "middle"))
for which, where in (("smaller", "end"), ("larger", "start")):
    c = out["strange_content_%s" % which]
    parts.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1' stroke-dasharray='2 3'/>" % (rx(c), TOP, rx(c), BASE, GREY))
    parts.append(text(rx(c) + (-5 if where == "end" else 5), TOP + 12, "%.1f" % c, 11, MUTED, where, halo=True))
parts.append(text(rx(hi) + 5, BASE - 8, "%.0f to %.0f" % (lo, hi), 11, MUTED, halo=True))
averages = [out["strange_content_average_%s" % which] for which in ("four_flavours", "three_flavours")]
for c in averages:
    parts.append("<path d='M%.1f,%d l-5,-9 l10,0 z' fill='%s'/>" % (rx(c), BASE, INK))
parts.append(text(rx(min(averages)) - 9, BASE - 8, "averages %.1f, %.1f" % tuple(averages), 11, INK, "end", halo=True))
ends = []
for label, colour, dash, words in SERIES:
    changes = [out["change_lighter_%s_strange_content_%s" % (label, tag(c))] for c in CONTENTS]
    pts = " ".join("%.1f,%.1f" % (rx(c), ry(d)) for c, d in zip(CONTENTS, changes))
    parts.append("<polyline points='%s' fill='none' stroke='%s' stroke-width='2' stroke-linejoin='round'%s/>" % (pts, colour, dash))
    for c, d in zip(CONTENTS, changes):
        tip = "%s, strange content %d MeV: %+.4f solar masses" % (words, c, d)
        parts.append("<circle cx='%.1f' cy='%.1f' r='8' fill='%s' fill-opacity='0'><title>%s</title></circle>" % (rx(c), ry(d), colour, tip))
        parts.append("<circle cx='%.1f' cy='%.1f' r='2.6' fill='%s' stroke='%s' stroke-width='1' pointer-events='none'/>" % (rx(c), ry(d), colour, SURFACE))
    ends.append((rx(CONTENTS[-1]), ry(changes[-1])))
end_labels(parts, ends, x1)
parts.append(text(x0 + 6, ry(0.0) - 26, "limit higher", 11, MUTED, halo=True))
parts.append(text(rx(23), ry(-0.031), "limit lower", 11, MUTED, halo=True))

crossings = [out["strange_content_where_lighter_changes_sign_%s" % label] for label, _, _, _ in SERIES]
FOOT = ("Left: filled marks are stars with a quark core, open marks stars of nucleons about to form one. "
        "Every line rises with the strange quark mass.",
        "Right: at zero the nucleon mass does not move. Dotted lines: the two values of the nucleon's strange content named in the plan.",
        "Triangles: the two lattice averages of the FLAG review. Grey band: what the quark model itself gives for three light quarks.",
        "The lines cross zero between %.0f and %.0f MeV. Apart from the two dotted values, the right panel was computed after the planned "
        "numbers were seen. It is exploratory." % (min(crossings), max(crossings)),
        "Source: calc/njl_strange_quark_mass_limit.py. Model and parameter sets as printed in Buballa (2005). "
        "No quark pairing, no vector term. Maxwell construction.")
for k, line in enumerate(FOOT):
    parts.append(text(24, H - 14 - 16 * (len(FOOT) - 1 - k), line, 11, MUTED))
parts.append("</svg>")
(HERE / "njl-strange-quark.svg").write_text("\n".join(parts) + "\n", encoding="utf-8")
print("wrote njl-strange-quark.svg")
