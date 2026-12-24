"""Draw strange-quark-matter-valley.svg, strange-quark-matter-floor.svg and strange-quark-matter-two-ways.svg
from the calculation with quark matter.

Standard library only. Run from the repository root:
    python3 docs/examples/strange_quark_matter_figure.py
First figure: the highest mass of a compact star against the strange quark mass, at
fixed bag constants, without the correction for the strong interaction (a4 = 1) and
with a strong one (a4 = 0.6). Second figure: the highest mass in a world whose bag
constant puts the lowest point of such a curve at the present strange quark mass,
against a4. Third figure: the highest mass against the strange quark mass when the
density of the transition is held fixed and the bag constant is retuned.
Every number is an output of calc/strange_quark_matter_mass_limit.py. Nothing here
is anyone's estimate of a hypothesis.
"""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
INK, MUTED, GRID, SURFACE, GREY = "#191919", "#666666", "#e6e6e6", "#ffffff", "#9a9a9a"
BLUE, ORANGE, GREEN = "#257de0", "#f47230", "#00b894"
RAMP = ("#84b9f3", "#519ced", "#257de0", "#1b64be", "#0e3d7e")      # one hue, light to dark, for rising bag constant
FONT = "font-family='system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif'"
MEASURED = 1.937                    # PSR J1614-2230, as in the calculation
HEAVIER = (2.08, 0.07)              # PSR J0740+6620

out = json.loads(subprocess.run([sys.executable, str(ROOT / "calc" / "strange_quark_matter_mass_limit.py")],
                                capture_output=True, text=True, check=True).stdout)

PANELS = (("No correction from the strong interaction (a4 = 1)", "1", (145, 160, 175, 190, 210), "right"),
          ("A strong correction (a4 = 0.6)", "0p6", (128, 135, 145, 155, 175), "left"))
MS = tuple(range(0, 301, 25))
SHORT = {"quark star": "a quark star", "quark core": "a star with a quark core",
         "nucleon star at the transition": "a star of nucleons about to form a quark core",
         "nucleons": "a star of nucleons", "layered": "a star of alternating layers"}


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


# ------------------------------------------------------------------ first figure: the valley
W, H = 900, 560
TOP, BASE = 150, 470
MLO, MHI = 1.3, 2.6
FRAMES = ((64, 364), (536, 836))


def y_of(mass):
    return BASE - (mass - MLO) / (MHI - MLO) * (BASE - TOP)


parts = ["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' "
         "aria-labelledby='t1 d1'>" % (W, H, W, H),
         "<title id='t1'>The highest star mass against the strange quark mass when the dense phase is quark matter</title>",
         "<desc id='d1'>Two panels. Each line is one bag constant. The lines fall with the strange quark mass where "
         "the star is mostly quark matter and rise where it is mostly nucleons, with a lowest point between.</desc>",
         "<rect width='%d' height='%d' fill='%s'/>" % (W, H, SURFACE),
         text(24, 34, "With quark matter the highest star mass has a valley in the strange quark mass", 17, weight="600"),
         text(24, 56, "Highest mass of a compact star in solar masses. Bag model of quark matter joined to matter of nucleons (set GM1)."
              , 12, MUTED),
         text(24, 73, "Each line holds the bag constant fixed. Rings mark the lowest point of a line. The dashed line is a measured pulsar.",
              12, MUTED)]
nucleons = out["nucleons_mass_gm1"]
for (x0, x1), (heading, a4, bags, side) in zip(FRAMES, PANELS):
    def x_of(ms, x0=x0, x1=x1):
        return x0 + ms / 300.0 * (x1 - x0)

    parts.append(text(x0, TOP - 44, heading, 13, weight="600"))
    for mass in (1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6):
        parts.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (x0, y_of(mass), x1, y_of(mass), GRID))
        if side == "right":
            parts.append(text(x0 - 8, y_of(mass) + 4, "%.1f" % mass, 11, MUTED, "end"))
        else:
            parts.append(text(x1 + 8, y_of(mass) + 4, "%.1f" % mass, 11, MUTED))
    for ms in (0, 100, 200, 300):
        parts.append(text(x_of(ms), BASE + 18, "%d" % ms, 11, MUTED, "middle"))
    parts.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (x0, BASE, x1, BASE, GREY))
    parts.append(text((x0 + x1) / 2, BASE + 38, "strange quark mass in MeV", 12, MUTED, "middle"))
    # reference lines: stars of nucleons alone, and the measured pulsar
    parts.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1' stroke-dasharray='2 4'/>"
                 % (x0, y_of(nucleons), x1, y_of(nucleons), MUTED))
    parts.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1.5' stroke-dasharray='6 4'/>"
                 % (x0, y_of(MEASURED), x1, y_of(MEASURED), INK))
    ends, labels = [], []
    for colour, bag in zip(RAMP, bags):
        label = "gm1_a4_%s_b_%d" % (a4, bag)
        masses = [out["limit_%s_ms_%d" % (label, ms)] for ms in MS]
        pts = " ".join("%.1f,%.1f" % (x_of(ms), y_of(m)) for ms, m in zip(MS, masses))
        parts.append("<polyline points='%s' fill='none' stroke='%s' stroke-width='2' stroke-linejoin='round'/>" % (pts, colour))
        for ms, m in zip(MS, masses):
            tip = ("bag constant %d MeV, strange quark mass %d MeV: %.3f solar masses, %s"
                   % (bag, ms, m, SHORT[out["kind_%s_ms_%d" % (label, ms)]]))
            parts.append("<circle cx='%.1f' cy='%.1f' r='7' fill='%s' fill-opacity='0'><title>%s</title></circle>"
                         % (x_of(ms), y_of(m), colour, tip))
            parts.append("<circle cx='%.1f' cy='%.1f' r='2.2' fill='%s' pointer-events='none'/>" % (x_of(ms), y_of(m), colour))
        if out["floor_inside_range_" + label]:
            fx, fy = x_of(out["floor_strange_quark_mass_" + label]), y_of(out["floor_" + label])
            parts.append("<circle cx='%.1f' cy='%.1f' r='6' fill='%s' stroke='%s' stroke-width='2.5'><title>lowest point of the line for "
                         "bag constant %d MeV: %.3f solar masses at a strange quark mass of %.0f MeV</title></circle>"
                         % (fx, fy, SURFACE, colour, bag, out["floor_" + label], out["floor_strange_quark_mass_" + label]))
        ends.append(y_of(masses[-1] if side == "right" else masses[0]))
        labels.append((colour, bag))
    placed = spread(ends, 14)
    for y_line, y_text, (colour, bag) in zip(ends, placed, labels):
        if side == "right":
            parts.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (x1 + 3, y_line, x1 + 12, y_text, colour))
            parts.append("<circle cx='%d' cy='%.1f' r='4' fill='%s'/>" % (x1 + 17, y_text, colour))
            parts.append(text(x1 + 26, y_text + 4, "%d MeV" % bag, 11))
        else:
            parts.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (x0 - 3, y_line, x0 - 40, y_text, colour))
            parts.append("<circle cx='%d' cy='%.1f' r='4' fill='%s'/>" % (x0 - 45, y_text, colour))
            parts.append(text(x0 - 53, y_text + 4, "%d MeV" % bag, 11, anchor="end"))
    if side == "right":
        parts.append(text(450, TOP - 18, "bag constant", 11, MUTED, "middle"))
        parts.append(text(x0 + 6, y_of(nucleons) - 6, "stars of nucleons alone, %.2f" % nucleons, 11, MUTED, halo=True))
    else:
        parts.append(text(x1 - 4, y_of(MEASURED) + 15, "pulsar PSR J1614-2230, %.3f" % MEASURED, 11, INK, "end", halo=True))
parts.append(text(24, H - 30, "The bag constant is given as its fourth root. A lighter strange quark raises the highest mass on the falling side "
                  "of a line and lowers it on the rising side.", 11, MUTED))
parts.append(text(24, H - 14, "Source: calc/strange_quark_matter_mass_limit.py. Maxwell construction, no hyperons in the outer phase.", 11, MUTED))
parts.append("</svg>")
(HERE / "strange-quark-matter-valley.svg").write_text("\n".join(parts) + "\n", encoding="utf-8")

# ------------------------------------------------------------------ second figure: the floor against a4
W, H = 900, 560
TOP, BASE, X0, X1 = 138, 456, 70, 640
ALO, AHI = 1.0, 0.5                 # a4 runs from 1 on the left to 0.5 on the right
MLO, MHI = 1.2, 2.4


def fx_of(a4):
    return X0 + (ALO - a4) / (ALO - AHI) * (X1 - X0)


def fy_of(mass):
    return BASE - (mass - MLO) / (MHI - MLO) * (BASE - TOP)


SERIES = (("gm1", 100, "printed", BLUE, "circle", "present strange quark mass 100 MeV"),
          ("gm1", 150, "printed", ORANGE, "circle", "present strange quark mass 150 MeV"),
          ("gm3", 100, "printed", GREEN, "diamond", "100 MeV, softer nucleon set (GM3)"),
          ("gm1", 100, "scaled", GREY, "square", "100 MeV, a4 applied to each flavour"))
parts = ["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' "
         "aria-labelledby='t2 d2'>" % (W, H, W, H),
         "<title id='t2'>The highest star mass in a world that sits at the lowest point of the valley, against a4</title>",
         "<desc id='d2'>The highest mass at the lowest point rises from about 1.4 solar masses without the correction "
         "to about 1.9 at a4 = 0.6 and above 2.1 at a4 = 0.5.</desc>",
         "<rect width='%d' height='%d' fill='%s'/>" % (W, H, SURFACE),
         text(24, 34, "A world at the bottom of the valley has heavy enough stars only if the correction is strong", 17, weight="600"),
         text(24, 56, "Highest star mass, in solar masses, when the bag constant is such that neither a 10 percent lighter nor a 10 percent heavier",
              12, MUTED),
         text(24, 73, "strange quark lowers it. This is where the number of black holes cannot be raised by changing the strange quark mass.",
              12, MUTED)]
lo, hi = HEAVIER[0] - HEAVIER[1], HEAVIER[0] + HEAVIER[1]
parts.append("<rect x='%d' y='%.1f' width='%d' height='%.1f' fill='%s' fill-opacity='0.55'/>" % (X0, fy_of(hi), X1 - X0, fy_of(lo) - fy_of(hi), GRID))
for mass in (1.4, 1.6, 1.8, 2.0, 2.2, 2.4):
    parts.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (X0, fy_of(mass), X1, fy_of(mass), GRID))
    parts.append(text(X0 - 8, fy_of(mass) + 4, "%.1f" % mass, 11, MUTED, "end"))
for a4 in (1.0, 0.9, 0.8, 0.7, 0.6, 0.5):
    parts.append(text(fx_of(a4), BASE + 18, "%g" % a4, 11, MUTED, "middle"))
parts.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (X0, BASE, X1, BASE, GREY))
parts.append(text(X0, BASE + 40, "a4 = 1: no correction", 12, MUTED))
parts.append(text(X1, BASE + 40, "stronger correction from the strong interaction \u2192", 12, MUTED, "end"))
parts.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1.5' stroke-dasharray='6 4'/>"
             % (X0, fy_of(MEASURED), X1, fy_of(MEASURED), INK))
parts.append(text(X1 + 10, fy_of(MEASURED) + 4, "PSR J1614-2230, %.3f" % MEASURED, 11))
parts.append(text(X1 + 10, fy_of(HEAVIER[0]) + 4, "PSR J0740+6620, %.2f \u00b1 %.2f" % HEAVIER, 11))


def marker(x, y, shape, colour, hollow, tip):
    fill, stroke, width = (SURFACE, colour, 2.5) if hollow else (colour, SURFACE, 2)
    title = "<title>%s</title>" % tip
    if shape == "circle":
        return "<circle cx='%.1f' cy='%.1f' r='5.5' fill='%s' stroke='%s' stroke-width='%s'>%s</circle>" % (x, y, fill, stroke, width, title)
    turn = " transform='rotate(45 %.1f %.1f)'" % (x, y) if shape == "diamond" else ""
    return ("<rect x='%.1f' y='%.1f' width='9' height='9' fill='%s' stroke='%s' stroke-width='%s'%s>%s</rect>"
            % (x - 4.5, y - 4.5, fill, stroke, width, turn, title))


for name, ms0, form, colour, shape, legend in SERIES:
    pts = []
    for a4 in (1.0, 0.9, 0.8, 0.7, 0.6, 0.5):
        label = "%s_%s_ms_%d_a4_%s" % (name, form, ms0, tag(a4))
        if out.get("floor_found_" + label):
            pts.append((a4, out["floor_height_" + label], out["floor_bag_" + label], out["floor_crossings_" + label]))
    if shape == "circle":
        parts.append("<polyline points='%s' fill='none' stroke='%s' stroke-width='2' stroke-linejoin='round'/>"
                     % (" ".join("%.1f,%.1f" % (fx_of(a), fy_of(h)) for a, h, b, c in pts), colour))
    for a, h, b, c in pts:
        tip = "a4 = %g, %s: bag constant %.1f MeV, highest mass %.3f solar masses" % (a, legend, b, h)
        if c > 1:
            tip += ". The two phases alternate here, a case the 2011 paper leaves out"
        parts.append(marker(fx_of(a), fy_of(h), shape, colour, c > 1, tip))
    if shape == "circle":
        a, h, b, c = pts[-1]
        parts.append(text(fx_of(a) + 10, fy_of(h) + 4, "%.2f" % h, 11, halo=True))
        a, h, b, c = pts[0]
        parts.append(text(fx_of(a) + 6, fy_of(h) + (20 if ms0 == 100 else -11), "%.2f" % h, 11, halo=True))
# legend
for i, (name, ms0, form, colour, shape, legend) in enumerate(SERIES):
    lx, ly = X0 + 300 * (i % 2), 100 + 18 * (i // 2)
    parts.append(marker(lx + 6, ly - 4, shape, colour, False, legend))
    parts.append(text(lx + 18, ly, legend, 11))
parts.append(marker(X1 + 16, BASE - 60, "circle", MUTED, True, "phases alternate"))
parts.append(text(X1 + 28, BASE - 56, "open marker: the two phases", 11, MUTED))
parts.append(text(X1 + 28, BASE - 42, "alternate in the star, a case", 11, MUTED))
parts.append(text(X1 + 28, BASE - 28, "the 2011 paper leaves out", 11, MUTED))
parts.append(text(24, H - 30, "Without the correction a world at the bottom of the valley has no star above about 1.4 solar masses. "
                  "The measured pulsars need a4 of about 0.6 or less.", 11, MUTED))
parts.append(text(24, H - 14, "Source: calc/strange_quark_matter_mass_limit.py. Maxwell construction, nucleon set GM1 unless marked, "
                  "no hyperons in the outer phase.", 11, MUTED))
parts.append("</svg>")
(HERE / "strange-quark-matter-floor.svg").write_text("\n".join(parts) + "\n", encoding="utf-8")
print("wrote strange-quark-matter-valley.svg and strange-quark-matter-floor.svg")

# ------------------------------------------------------------------ third figure: the rival way of changing the mass
W, H = 900, 590
TOP, BASE = 150, 450
MLO, MHI = 1.2, 2.2
FRAMES = ((64, 334), (504, 774))
RIVAL = (("1", BLUE, "no correction (a4 = 1)"), ("0p7", ORANGE, "a correction (a4 = 0.7)"))
RIVAL_MS = (50, 100, 150, 200, 250, 300)


def ry_of(mass):
    return BASE - (mass - MLO) / (MHI - MLO) * (BASE - TOP)


parts = ["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' "
         "aria-labelledby='t3 d3'>" % (W, H, W, H),
         "<title id='t3'>The highest star mass against the strange quark mass when the transition density is held fixed</title>",
         "<desc id='d3'>Two panels, one for each set of nucleon couplings. Each line holds fixed the density at which nucleons "
         "give way to quark matter and retunes the bag constant. No line falls as the strange quark mass grows.</desc>",
         "<rect width='%d' height='%d' fill='%s'/>" % (W, H, SURFACE),
         text(24, 34, "Hold the transition density fixed and the valley is gone", 17, weight="600"),
         text(24, 56, "Highest mass of a compact star in solar masses, against the strange quark mass. The bag constant is retuned at each point",
              12, MUTED),
         text(24, 73, "so that nucleons give way to quark matter at a fixed density: 2 times that of nuclei (dashed) or 3 times (solid).",
              12, MUTED)]
for (x0, x1), name in zip(FRAMES, ("gm1", "gm3")):
    def x_of(ms, x0=x0, x1=x1):
        return x0 + (ms - 50) / 250.0 * (x1 - x0)

    parts.append(text(x0, TOP - 44, "Nucleon set %s" % name.upper(), 13, weight="600"))
    for mass in (1.2, 1.4, 1.6, 1.8, 2.0, 2.2):
        parts.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (x0, ry_of(mass), x1, ry_of(mass), GRID))
        parts.append(text(x0 - 8, ry_of(mass) + 4, "%.1f" % mass, 11, MUTED, "end"))
    for ms in RIVAL_MS:
        parts.append(text(x_of(ms), BASE + 18, "%d" % ms, 11, MUTED, "middle"))
    parts.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (x0, BASE, x1, BASE, GREY))
    parts.append(text((x0 + x1) / 2, BASE + 38, "strange quark mass in MeV", 12, MUTED, "middle"))
    ends, labels = [], []
    for a4, colour, words in RIVAL:
        for density, dash in ((2, " stroke-dasharray='7 4'"), (3, "")):
            label = "%s_a4_%s_density_%d" % (name, a4, density)
            kept = [ms for ms in RIVAL_MS if out.get("fixed_density_as_set_%s_ms_%d" % (label, ms))]
            masses = [out["fixed_density_limit_%s_ms_%d" % (label, ms)] for ms in kept]
            pts = " ".join("%.1f,%.1f" % (x_of(ms), ry_of(m)) for ms, m in zip(kept, masses))
            parts.append("<polyline points='%s' fill='none' stroke='%s' stroke-width='2' stroke-linejoin='round'%s/>" % (pts, colour, dash))
            for ms, m in zip(kept, masses):
                tip = ("%s, transition at %d times the density of nuclei, strange quark mass %d MeV: %.3f solar masses, %s, "
                       "bag constant %.1f MeV" % (words, density, ms, m, SHORT[out["fixed_density_kind_%s_ms_%d" % (label, ms)]],
                                                  out["fixed_density_bag_%s_ms_%d" % (label, ms)]))
                parts.append("<circle cx='%.1f' cy='%.1f' r='7' fill='%s' fill-opacity='0'><title>%s</title></circle>"
                             % (x_of(ms), ry_of(m), colour, tip))
                parts.append("<circle cx='%.1f' cy='%.1f' r='2.6' fill='%s' stroke='%s' stroke-width='1' pointer-events='none'/>"
                             % (x_of(ms), ry_of(m), colour, SURFACE))
            ends.append((x_of(kept[-1]), ry_of(masses[-1])))
            labels.append((colour, "a4 = %s, %d times" % (a4.replace("p", "."), density)))
    placed = spread([e[1] for e in ends], 15)
    for (x_end, y_line), y_text, (colour, words) in zip(ends, placed, labels):
        parts.append("<line x1='%.1f' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (x_end + 4, y_line, x1 + 12, y_text, colour))
        parts.append("<circle cx='%d' cy='%.1f' r='4' fill='%s'/>" % (x1 + 17, y_text, colour))
        parts.append(text(x1 + 26, y_text + 4, words, 11))
parts.append(text(24, H - 62, "Blue: no correction from the strong interaction. Orange: a4 = 0.7. No line falls as the strange quark mass grows.", 11, MUTED))
parts.append(text(24, H - 46, "A line ends where the retuned bag constant is no longer allowed or the transition is no longer where it was set.", 11, MUTED))
parts.append(text(24, H - 30, "A flat line: the heaviest star is the star of nucleons whose centre has just reached the fixed density, "
                  "so the strange quark mass does nothing.", 11, MUTED))
parts.append(text(24, H - 14, "Source: calc/strange_quark_matter_mass_limit.py, part four. Convention of Alford, Braby, Paris and Reddy (2005). "
                  "Maxwell construction.", 11, MUTED))
parts.append("</svg>")
(HERE / "strange-quark-matter-two-ways.svg").write_text("\n".join(parts) + "\n", encoding="utf-8")
print("wrote strange-quark-matter-two-ways.svg")
