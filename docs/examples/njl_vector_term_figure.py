"""Draw njl-vector-term.svg from the calculation with a vector term between quarks.

Standard library only. Run from the repository root:
    python3 docs/examples/njl_vector_term_figure.py
Four panels against the strength of the vector term, for two parameter sets of the quark
model and two sets of nucleon couplings. Top left: the highest mass of a compact star.
Top right: the change of that mass for a strange quark one tenth lighter with the nucleon
mass held fixed. Bottom left: the same change when the nucleon mass follows the strange
quark mass by a strange content of 41 MeV, in solar masses. Bottom right: that change
measured against the mass scale of stars, which moves with the nucleon mass.
Every number is an output of calc/njl_vector_term_mass_limit.py. Nothing here is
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
FONT = "font-family='system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif'"

out = json.loads(subprocess.run([sys.executable, str(ROOT / "calc" / "njl_vector_term_mass_limit.py")],
                                capture_output=True, text=True, check=True).stdout)

# colour is the parameter set of the quark model, the line style is the set of nucleon couplings
SERIES = (("rkh_gm1", BLUE, "", "RKH, GM1"), ("hk_gm1", ORANGE, "", "HK, GM1"),
          ("rkh_gm3", BLUE, " stroke-dasharray='7 4'", "RKH, GM3"), ("hk_gm3", ORANGE, " stroke-dasharray='7 4'", "HK, GM3"))
STRENGTHS = (0.0, 0.25, 0.5, 1.0)
CONTENT = "41"                      # the four-flavour lattice average, as the calculation names it
MEASURED = 1.937                    # PSR J1614-2230, as in the calculation


def text(x, y, s, size=12, fill=INK, anchor="start", weight="400", halo=False):
    ring = " stroke='%s' stroke-width='4' paint-order='stroke' stroke-linejoin='round'" % SURFACE if halo else ""
    return ("<text x='%.1f' y='%.1f' font-size='%d' fill='%s' text-anchor='%s' font-weight='%s'%s %s>%s</text>"
            % (x, y, size, fill, anchor, weight, ring, FONT, s))


def tag(x):
    return ("%g" % x).replace(".", "p")


def mass(label, g):
    if g == 0.0:
        return out["control_sixth_calculation_%s_factor_1_mine" % label]
    return out["highest_mass_%s_vector_%s_factor_1" % (label, tag(g))]


def fixed(label, g):
    if g == 0.0:
        return (out["control_sixth_calculation_%s_factor_0p9_mine" % label]
                - out["control_sixth_calculation_%s_factor_1_mine" % label])
    return out["change_lighter_%s_vector_%s" % (label, tag(g))]


def following(label, g):
    return out["change_lighter_%s_vector_%s_strange_content_%s" % (label, tag(g), CONTENT)]


def against_scale(label, g):
    return out["change_lighter_against_the_mass_scale_%s_vector_%s_strange_content_%s" % (label, tag(g), CONTENT)]


W, H = 1000, 900
ROWS = ((178, 400), (520, 742))      # top and base of the two rows of panels
COLS = ((70, 470), (560, 960))
MLO, MHI = 1.8, 2.4
DLO, DHI = -0.04, 0.02


def box(panel):
    (top, base), (x0, x1) = ROWS[panel // 2], COLS[panel % 2]
    return x0, x1, top, base


def px(panel, g):
    x0, x1, top, base = box(panel)
    return x0 + 18 + g * (x1 - x0 - 36)


def my(panel, m):
    x0, x1, top, base = box(panel)
    return base - (m - MLO) / (MHI - MLO) * (base - top)


def dy(panel, d):
    x0, x1, top, base = box(panel)
    return base - (d - DLO) / (DHI - DLO) * (base - top)


def frame(parts, panel, title, sub):
    x0, x1, top, base = box(panel)
    parts.append(text(x0, top - 44, title, 13, weight="600"))
    parts.append(text(x0, top - 28, sub, 11, MUTED))
    parts.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (x0, base, x1, base, GREY))
    for g in STRENGTHS:
        parts.append(text(px(panel, g), base + 18, "%g" % g, 11, MUTED, "middle"))
    parts.append(text((x0 + x1) / 2, base + 38, "vector coupling over scalar coupling", 12, MUTED, "middle"))


def lines(parts, panel, value, height, digits, unit):
    for label, colour, dash, words in SERIES:
        pts = " ".join("%.1f,%.1f" % (px(panel, g), height(panel, value(label, g))) for g in STRENGTHS)
        parts.append("<polyline points='%s' fill='none' stroke='%s' stroke-width='2' stroke-linejoin='round'%s/>" % (pts, colour, dash))
    for label, colour, dash, words in SERIES:
        for g in STRENGTHS:
            v = value(label, g)
            quark = out["quark_matter_sets_the_limit_%s_vector_%s" % (label, tag(g))]
            tip = "%s, strength %g: %s %s, %s" % (words, g, digits % v, unit,
                                                 "quark matter sets the limit" if quark else "a star of nucleons alone")
            parts.append("<circle cx='%.1f' cy='%.1f' r='8' fill='%s' fill-opacity='0'><title>%s</title></circle>"
                         % (px(panel, g), height(panel, v), colour, tip))
            parts.append("<circle cx='%.1f' cy='%.1f' r='3.2' fill='%s' stroke='%s' stroke-width='1.5' pointer-events='none'/>"
                         % (px(panel, g), height(panel, v), colour if quark else SURFACE, colour))


parts = ["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' "
         "aria-labelledby='t1 d1'>" % (W, H, W, H),
         "<title id='t1'>The highest star mass and its answer to the strange quark mass when quarks repel through a vector term</title>",
         "<desc id='d1'>Top left: the highest mass rises with the strength of the vector term to the value for nucleons alone. Top right: "
         "with the nucleon mass fixed, the fall of the limit for a lighter strange quark shrinks to zero as the term grows. Bottom left: when "
         "the nucleon mass follows by 41 MeV, the limit in solar masses rises for a lighter strange quark at every strength above zero. "
         "Bottom right: measured against the mass scale of stars the same change is a fall at every strength.</desc>",
         "<rect width='%d' height='%d' fill='%s'/>" % (W, H, SURFACE),
         text(24, 34, "Repulsion between quarks closes the quark route. The sign of what is left depends on the yardstick.", 17, weight="600"),
         text(24, 56, "The quark model of the sixth calculation with a vector term of three strengths. Strength zero is the sixth calculation itself.",
              12, MUTED)]
# one legend for the four panels
x = 24
for label, colour, dash, words in SERIES:
    parts.append("<line x1='%d' y1='84' x2='%d' y2='84' stroke='%s' stroke-width='2'%s/>" % (x, x + 26, colour, dash))
    parts.append(text(x + 32, 88, words, 11))
    x += 118
parts.append("<circle cx='%d' cy='84' r='3.2' fill='%s' stroke='%s' stroke-width='1.5'/>" % (x + 8, MUTED, MUTED))
parts.append(text(x + 17, 88, "quark matter sets the limit", 11))
parts.append("<circle cx='%d' cy='84' r='3.2' fill='%s' stroke='%s' stroke-width='1.5'/>" % (x + 180, SURFACE, MUTED))
parts.append(text(x + 189, 88, "nucleons alone", 11))

# ---------------- top left
frame(parts, 0, "Highest star mass", "solar masses, fitted strange quark mass")
x0, x1, top, base = box(0)
for m in (1.8, 2.0, 2.2, 2.4):
    parts.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (x0, my(0, m), x1, my(0, m), GRID))
    parts.append(text(x0 - 8, my(0, m) + 4, "%.1f" % m, 11, MUTED, "end"))
parts.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (x0, my(0, MEASURED), x1, my(0, MEASURED), INK))
parts.append(text(x1 - 4, my(0, MEASURED) + 15, "PSR J1614-2230: %.3f" % MEASURED, 11, INK, "end", halo=True))
lines(parts, 0, mass, my, "%.3f", "solar masses")

# ---------------- the three panels of changes, on one scale
for panel, value, title, sub in (
        (1, fixed, "Change for a strange quark one tenth lighter", "solar masses, nucleon mass held fixed"),
        (2, following, "The same when the nucleon mass follows", "solar masses, strange content 41 MeV (a lattice average)"),
        (3, against_scale, "That change against the mass scale of stars", "solar masses of our world, strange content 41 MeV")):
    frame(parts, panel, title, sub)
    x0, x1, top, base = box(panel)
    for d in (-0.04, -0.02, 0.0, 0.02):
        parts.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>"
                     % (x0, dy(panel, d), x1, dy(panel, d), INK if d == 0.0 else GRID))
        parts.append(text(x0 - 8, dy(panel, d) + 4, "%+.2f" % d if d else "0", 11, MUTED, "end"))
    lines(parts, panel, value, dy, "%+.4f", "solar masses")
    parts.append(text(x1 - 4, dy(panel, 0.0165), "limit higher", 11, MUTED, "end", halo=True))
    parts.append(text(x1 - 4, dy(panel, -0.0375), "limit lower", 11, MUTED, "end", halo=True))

FOOT = ("Top: every case with a vector term reaches the measured mass. With the nucleon mass fixed, a lighter strange quark lowers the limit only where",
        "quark matter still sets it. Bottom left: with the nucleon mass following, the limit in solar masses rises at every strength above zero.",
        "Bottom right: a lighter nucleon raises every mass that gravity and the nucleon set, as its inverse square. Against that scale the limit falls.",
        "Under a pure change of scale the nucleon's share would be nil and the top right panel would stand. The calculation cannot say which holds.",
        "Source: calc/njl_vector_term_mass_limit.py. The form of the vector term in three flavours and the strength 0.25 are this project's choices.")
for k, line in enumerate(FOOT):
    parts.append(text(24, H - 14 - 16 * (len(FOOT) - 1 - k), line, 11, MUTED))
parts.append("</svg>")
(HERE / "njl-vector-term.svg").write_text("\n".join(parts) + "\n")
print("wrote njl-vector-term.svg")
