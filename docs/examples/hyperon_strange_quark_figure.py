"""Draw hyperon-strange-quark.svg and hyperon-repulsion-scan.svg from the calculation with hyperons.

Standard library only. Run from the repository root:
    python3 docs/examples/hyperon_strange_quark_figure.py
Left: the highest neutron star mass against the strange quark mass relative to its
present value, for four of the eight cases. Right: the change in the highest mass
when the strange quark is 10 percent lighter, for the eight main cases and the variants.
The second figure shows the scan in which hyperons are repelled more and more strongly:
the change for a 10 percent lighter strange quark against how much hyperons lower the limit.
Every number is an output of calc/hyperon_strange_quark_mass_limit.py. Nothing here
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
FONT = "font-family='system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif'"

out = json.loads(subprocess.run([sys.executable, str(ROOT / "calc" / "hyperon_strange_quark_mass_limit.py")],
                                capture_output=True, text=True, check=True).stdout)

# group: (heading, colour, [(case, row label)])
GROUPS = (("one coupling for all hyperons", BLUE, (("universal_gm1", "GM1"), ("universal_gm2", "GM2"), ("universal_gm3", "GM3"))),
          ("couplings from the quark model", ORANGE, (("quark_gm1", "GM1"),)),
          ("the same with the phi meson", GREEN, (("quark_phi_gm1", "GM1"), ("quark_phi_adopted_gm1", "GM1, other depths"),
                                                  ("quark_phi_adopted_gm3", "GM3, other depths"))),
          ("couplings in proportion to mass", GREY, (("by_mass_gm2", "GM2"),)))
LINES = (("by_mass_gm2", GREY, "in proportion to mass"), ("quark_phi_gm1", GREEN, "quark model with phi"),
         ("universal_gm1", BLUE, "one coupling for all"), ("quark_gm1", ORANGE, "quark model, no phi"))
SCALES = (0.5, 0.7, 0.9, 1.0, 1.1, 1.3, 1.5, 2.0, 3.0)
W, H = 900, 540
TOP, BASE = 158, 458
LX0, LX1 = 64, 372
RX0, RX1 = 590, 868
SLO, SHI, MLO, MHI = 0.5, 3.0, 1.3, 2.4
CLO, CHI = -0.115, 0.015


def text(x, y, s, size=12, fill=INK, anchor="start", weight="400", halo=False):
    ring = " stroke='%s' stroke-width='4' paint-order='stroke' stroke-linejoin='round'" % SURFACE if halo else ""
    return ("<text x='%.1f' y='%.1f' font-size='%d' fill='%s' text-anchor='%s' font-weight='%s'%s %s>%s</text>"
            % (x, y, size, fill, anchor, weight, ring, FONT, s))


def signed(v, digits=3):
    return ("+%.*f" % (digits, v)) if v >= 0 else ("\u2212%.*f" % (digits, -v))


def tag(scale):
    return ("%.1f" % scale).replace(".", "p")


def lx(scale):
    return LX0 + (scale - SLO) / (SHI - SLO) * (LX1 - LX0)


def ly(mass):
    return BASE - (mass - MLO) / (MHI - MLO) * (BASE - TOP)


def rx(change):
    return RX0 + (change - CLO) / (CHI - CLO) * (RX1 - RX0)


def mark(x, y, kind, colour, title):
    tip = "<title>%s</title>" % title
    if kind == "main":
        return "<circle cx='%.1f' cy='%.1f' r='5' fill='%s' stroke='%s' stroke-width='2'>%s</circle>" % (x, y, colour, SURFACE, tip)
    if kind == "nucleon":
        return "<circle cx='%.1f' cy='%.1f' r='4' fill='%s' stroke='%s' stroke-width='2'>%s</circle>" % (x, y, SURFACE, colour, tip)
    if kind == "lattice":
        return ("<rect x='%.1f' y='%.1f' width='7' height='7' fill='%s' stroke='%s' stroke-width='2' transform='rotate(45 %.1f %.1f)'>%s</rect>"
                % (x - 3.5, y - 3.5, SURFACE, colour, x, y, tip))
    return ("<rect x='%.1f' y='%.1f' width='7' height='7' fill='%s' stroke='%s' stroke-width='1.5' transform='rotate(45 %.1f %.1f)'>%s</rect>"
            % (x - 3.5, y - 3.5, colour, SURFACE, x, y, tip))


def left(o):
    o.append(text(LX0 - 44, TOP - 30, "Highest star mass, in solar masses", 12, INK, "start", "600"))
    o.append(text(LX0 - 44, TOP - 14, "four of the eight cases; nucleon part GM1 except the grey line (GM2)", 11, MUTED))
    for tick in (1.4, 1.6, 1.8, 2.0, 2.2, 2.4):
        o.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (LX0, ly(tick), LX1, ly(tick), GRID))
        o.append(text(LX0 - 8, ly(tick) + 4, "%.1f" % tick, 11, MUTED, "end"))
    o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (LX0, BASE, LX1, BASE, MUTED))
    o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1' stroke-dasharray='2 3'/>" % (lx(1.0), TOP, lx(1.0), BASE, MUTED))
    for scale, label in ((0.5, "half"), (1.0, "present"), (2.0, "twice"), (3.0, "3 times")):
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1'/>" % (lx(scale), BASE, lx(scale), BASE + 5, MUTED))
        o.append(text(lx(scale), BASE + 18, label, 11, MUTED, "middle"))
    o.append(text((LX0 + LX1) / 2, BASE + 38, "Strange quark mass relative to its present value", 11, MUTED, "middle"))
    for name, label in (("gm1", "no hyperons, GM1"), ("gm2", "no hyperons, GM2")):
        m = out["rebuilt_without_hyperons_" + name]
        o.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1' stroke-dasharray='1 3'/>" % (LX0, ly(m), LX1, ly(m), MUTED))
        if name == "gm1":
            o.append(text(LX0 + 6, ly(m) - 6, "%s: %.2f" % (label, m), 11, MUTED, "start", "400", halo=True))
        else:
            o.append(text(LX1 - 4, ly(m) - 8, "%s: %.2f" % (label, m), 11, MUTED, "end", "400", halo=True))
    for case, colour, label in LINES:
        pts = [(s, out["curve_%s_%s" % (case, tag(s))]) for s in SCALES if "curve_%s_%s" % (case, tag(s)) in out]
        o.append("<polyline points='%s' fill='none' stroke='%s' stroke-width='2' stroke-linejoin='round'/>"
                 % (" ".join("%.1f,%.1f" % (lx(s), ly(m)) for s, m in pts), colour))
        for s, m in pts:
            o.append(mark(lx(s), ly(m), "main", colour, "%s, strange quark at %.1f times its present mass: %.3f solar masses" % (label, s, m)))
    # the names sit in the empty lower right of the panel, each beside a sample of its line
    y = ly(1.80)
    o.append(text(lx(1.72), y - 18, "Hyperon couplings", 11, MUTED))
    for case, colour, label in LINES:
        o.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='2'/>" % (lx(1.72), y, lx(1.72) + 22, y, colour))
        o.append("<circle cx='%.1f' cy='%.1f' r='4' fill='%s' stroke='%s' stroke-width='2'/>" % (lx(1.72) + 11, y, colour, SURFACE))
        o.append(text(lx(1.72) + 30, y + 4, label, 11, INK))
        y += 20


def right(o):
    o.append(text(RX0 - 126, TOP - 30, "Change when the strange quark is 10% lighter", 12, INK, "start", "600"))
    o.append(text(RX0 - 126, TOP - 14, "solar masses; left of the line the limit falls", 11, MUTED))
    for tick in (-0.10, -0.08, -0.06, -0.04, -0.02, 0.0):
        colour = MUTED if tick == 0 else GRID
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1'/>" % (rx(tick), TOP, rx(tick), BASE, colour))
        o.append(text(rx(tick), BASE + 18, "0" if tick == 0 else signed(tick, 2), 11, MUTED, "middle"))
    o.append(text((RX0 + RX1) / 2, BASE + 38, "Change in the highest star mass", 11, MUTED, "middle"))
    rows = sum(len(g[2]) for g in GROUPS) + len(GROUPS)
    step = (BASE - TOP - 8) / rows
    y = TOP + 14
    for heading, colour, cases in GROUPS:
        o.append("<rect x='%d' y='%.1f' width='10' height='10' rx='2' fill='%s'/>" % (RX0 - 126, y - 9, colour))
        o.append(text(RX0 - 112, y, heading, 11, INK, "start", "600", halo=True))
        y += step
        for case, label in cases:
            o.append(text(RX0 - 10, y + 4, label, 11, MUTED, "end"))
            o.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1' stroke-dasharray='1 4'/>" % (RX0, y, RX1, y, GRID))
            for kind, key, what in (("lattice", "change_lighter_10pc_%s_lattice_rule_with_nucleon_mass", "second rule, every baryon by its own lattice value"),
                                    ("nucleon", "change_lighter_10pc_%s_with_nucleon_mass", "nucleon mass moved as well"),
                                    ("phi", "change_lighter_10pc_%s_phi_moves", "phi mass moved as well"),
                                    ("main", "change_lighter_10pc_%s", "hyperon masses alone")):
                if key % case in out:
                    o.append(mark(rx(out[key % case]), y, kind, colour, "%s, %s, %s: %s solar masses" % (heading, label, what, signed(out[key % case], 4))))
            y += step


def draw():
    o = ["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' aria-labelledby='t d'>" % (W, H, W, H),
         "<title id='t'>The strange quark mass and the highest neutron star mass in models of neutron stars with hyperons</title>",
         "<desc id='d'>Left: in four cases the highest neutron star mass against the strange quark mass from half to three times its present "
         "value. In three it rises steadily and reaches the value without hyperons at three times the present mass. In the fourth, where "
         "hyperons play a minor role, it barely moves. Right: with a strange quark 10 percent lighter the highest mass falls in %d of %d "
         "cases, by %.3f to %.3f solar masses. With the nucleon mass moved as well it falls in %d of %d. Under a second rule, in which every "
         "baryon moves by its own lattice value, it falls in the seven cases with plentiful hyperons and changes by %.4f in the eighth.</desc>"
         % (out["falls_when_lighter_cases"], out["cases"], -out["change_lighter_10pc_smallest"], -out["change_lighter_10pc_largest"],
            out["falls_when_lighter_cases_with_nucleon_mass"], out["cases"],
            out["change_lighter_10pc_by_mass_gm2_lattice_rule_with_nucleon_mass"]),
         "<rect width='%d' height='%d' fill='%s'/>" % (W, H, SURFACE),
         text(20, 28, "With hyperons in the core, a lighter strange quark lowers the neutron star mass limit", 16, INK, "start", "600"),
         text(20, 48, "Two published models of neutron stars with hyperons (1995, 2012), rebuilt here and set beside their printed masses. Model results,", 12, MUTED),
         text(20, 64, "not measurements. Both rules for how baryon masses follow the strange quark mass are this project's additions.", 12, MUTED)]
    x = 24
    for kind, label, width in (("main", "hyperon masses alone", 140), ("nucleon", "nucleon mass moved as well", 174), ("phi", "phi mass moved as well", 148),
                               ("lattice", "second rule, every baryon by its lattice value", 0)):
        o.append(mark(x + 6, 88, kind, INK, label))
        o.append(text(x + 18, 92, label, 12))
        x += width + 28
    left(o)
    right(o)
    o.append(text(20, H - 10, "GM1, GM2 and GM3 are three published sets of nucleon couplings. Rows on the right are the eight main cases. "
                  "Lines on the left show the first variant only.", 11, MUTED))
    o.append("</svg>")
    return "\n".join(o) + "\n"


SCAN_RATIOS = ("0p4", "0p5", "0p6", "0p7", "0p8", "0p9", "1p0", "1p1", "1p2")
SCAN_SETS = (("gm1", BLUE, "GM1"), ("gm3", ORANGE, "GM3"))


def draw_scan():
    w, h = 900, 500
    top, base, x0, x1 = 150, 410, 90, 600
    xlo, xhi, ylo, yhi = 0.0, 1.0, -0.10, 0.02

    def sx(v):
        return x0 + (v - xlo) / (xhi - xlo) * (x1 - x0)

    def sy(v):
        return base - (v - ylo) / (yhi - ylo) * (base - top)

    falls, flat, total = out["scan_falls_when_lighter_cases"], out["scan_no_change_cases"], out["scan_cases"]
    o = ["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' aria-labelledby='t d'>" % (w, h, w, h),
         "<title id='t'>The response to a lighter strange quark against how much hyperons lower the neutron star mass limit</title>",
         "<desc id='d'>For two nucleon parts the hyperons are repelled more strongly in nine steps, keeping the binding of the Lambda. "
         "The more they are repelled the less they lower the limit, and the less a 10 percent lighter strange quark lowers it. The change is "
         "negative in %d of %d steps and zero in the %d steps in which hyperons are absent from the heaviest star. It is never positive. "
         "With the nucleon mass moved as well, the points lie about 0.01 higher and cross zero where hyperons lower the limit by about 0.02.</desc>"
         % (falls, total, flat),
         "<rect width='%d' height='%d' fill='%s'/>" % (w, h, SURFACE),
         text(20, 28, "The more hyperons lower the limit, the more a lighter strange quark lowers it", 16, INK, "start", "600"),
         text(20, 48, "The 1995 model with hyperons repelled more strongly step by step, the binding of the Lambda kept. Each point is one step.", 12, MUTED),
         text(20, 64, "Model results, not measurements. The rule for the strange quark mass is this project's addition.", 12, MUTED)]
    x = 24
    for kind, label, width in (("main", "hyperon masses alone", 172), ("nucleon", "nucleon mass moved as well", 0)):
        o.append(mark(x + 6, 88, kind, INK, label))
        o.append(text(x + 18, 92, label, 12))
        x += width + 28
    o.append(text(x0 - 70, top - 30, "Change in the highest star mass when the strange quark is 10% lighter", 12, INK, "start", "600"))
    o.append(text(x0 - 70, top - 14, "solar masses; below the line the limit falls", 11, MUTED))
    for tick in (-0.10, -0.08, -0.06, -0.04, -0.02, 0.0, 0.02):
        colour = MUTED if tick == 0 else GRID
        o.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (x0, sy(tick), x1, sy(tick), colour))
        o.append(text(x0 - 8, sy(tick) + 4, "0" if tick == 0 else signed(tick, 2), 11, MUTED, "end"))
    for tick in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0):
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1'/>" % (sx(tick), base, sx(tick), base + 5, MUTED))
        o.append(text(sx(tick), base + 18, "%.1f" % tick if tick else "0", 11, MUTED, "middle"))
    o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (x0, base, x1, base, MUTED))
    o.append(text((x0 + x1) / 2, base + 38, "How much hyperons lower the highest star mass, in solar masses", 11, MUTED, "middle"))
    for name, colour, label in SCAN_SETS:
        pts = [(out["scan_lowering_by_hyperons_%s_%s" % (name, r)], out["scan_change_lighter_10pc_%s_%s" % (name, r)],
                out["scan_change_lighter_10pc_with_nucleon_mass_%s_%s" % (name, r)], out["scan_omega_ratio_%s_%s" % (name, r)]) for r in SCAN_RATIOS]
        pts.sort()
        o.append("<polyline points='%s' fill='none' stroke='%s' stroke-width='2' stroke-linejoin='round'/>"
                 % (" ".join("%.1f,%.1f" % (sx(a), sy(b)) for a, b, _, _ in pts), colour))
        o.append("<polyline points='%s' fill='none' stroke='%s' stroke-width='1' stroke-dasharray='3 3' stroke-linejoin='round'/>"
                 % (" ".join("%.1f,%.1f" % (sx(a), sy(c)) for a, _, c, _ in pts), colour))
        for a, b, c, ratio in pts:
            tip = "%s, omega coupling of the hyperons %.2f of the nucleon's: hyperons lower the limit by %.3f" % (label, ratio, a)
            o.append(mark(sx(a), sy(c), "nucleon", colour, "%s, change %s with the nucleon mass moved as well" % (tip, signed(c, 4))))
            o.append(mark(sx(a), sy(b), "main", colour, "%s, change %s" % (tip, signed(b, 4))))
    ly0 = sy(-0.074)
    o.append(text(sx(0.03), ly0 - 18, "Nucleon part", 11, MUTED))
    for i, (name, colour, label) in enumerate(SCAN_SETS):
        yy = ly0 + 20 * i
        o.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='2'/>" % (sx(0.03), yy, sx(0.03) + 22, yy, colour))
        o.append("<circle cx='%.1f' cy='%.1f' r='4' fill='%s' stroke='%s' stroke-width='2'/>" % (sx(0.03) + 11, yy, colour, SURFACE))
        o.append(text(sx(0.03) + 30, yy + 4, label, 11, INK))
    # notes at the right
    nx = x1 + 34
    for i, line in enumerate(("Towards the left the hyperons are repelled",
                              "more strongly. They appear later and",
                              "lower the limit less.",
                              "",
                              "At the far left they are absent from the",
                              "heaviest star and a 10% lighter strange",
                              "quark changes nothing: %d of %d steps." % (flat, total),
                              "",
                              "In the other %d the limit falls. With" % falls,
                              "hyperon masses alone it rises in none.",
                              "",
                              "Open points: the nucleon mass is moved as",
                              "well. A lighter nucleon raises the limit in",
                              "this model, so the sign turns where",
                              "hyperons lower the limit by little.")):
        o.append(text(nx, top + 6 + 17 * i, line, 11, MUTED))
    o.append(text(20, h - 12, "GM1 and GM3 are two published sets of nucleon couplings. The third point from the right of each line is the published case.", 11, MUTED))
    o.append("</svg>")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    (HERE / "hyperon-strange-quark.svg").write_text(draw(), encoding="utf-8")
    print("wrote docs/examples/hyperon-strange-quark.svg")
    (HERE / "hyperon-repulsion-scan.svg").write_text(draw_scan(), encoding="utf-8")
    print("wrote docs/examples/hyperon-repulsion-scan.svg")
