"""Draw kaon-meson-exchange-strange-quark.svg from the third kaon condensation calculation.

Standard library only. Run from the repository root:
    python3 docs/examples/kaon_meson_exchange_figure.py
Left: the highest neutron star mass against the strange quark mass relative to its
present value, for two nucleon parts and two rules. Right: the change in the highest
mass when the strange quark is 10 percent lighter, for eleven cases and three rules.
Every number is an output of calc/kaon_condensate_meson_exchange.py. Nothing here is
anyone's estimate of a hypothesis.
"""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
INK, MUTED, GRID, SURFACE, GREY = "#191919", "#666666", "#e6e6e6", "#ffffff", "#9a9a9a"
PAPER, STIFF = "#257de0", "#f47230"
FONT = "font-family='system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif'"
COLOUR = {"paper": PAPER, "stiff": STIFF}
NAME = {"paper": "nucleon part of the paper", "stiff": "stiffer nucleon part"}
RULE = {"mass": "kaon mass alone", "sigma": "kaon mass and scalar coupling in step", "strong": "a stronger rule"}

out = json.loads(subprocess.run([sys.executable, str(ROOT / "calc" / "kaon_condensate_meson_exchange.py")],
                                capture_output=True, text=True, check=True).stdout)

W, H = 900, 520
TOP, BASE = 158, 440
LX0, LX1 = 64, 372                  # left panel
RX0, RX1 = 560, 868                 # right panel
SLO, SHI, MLO, MHI = 0.5, 2.0, 1.3, 2.4
CLO, CHI = -0.11, 0.03
SCALES = (0.5, 0.7, 0.9, 1.0, 1.1, 1.3, 1.5, 2.0)
ROWS = [(name, depth) for name in ("paper", "stiff") for depth in (60, 80, 100, 120, 140, 160)
        if "mmax_%s_%d" % (name, depth) in out]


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


def mark(x, y, rule, colour, title):
    tip = "<title>%s</title>" % title
    if rule == "mass":
        return "<circle cx='%.1f' cy='%.1f' r='5' fill='%s' stroke='%s' stroke-width='2'>%s</circle>" % (x, y, colour, SURFACE, tip)
    if rule == "sigma":
        return "<circle cx='%.1f' cy='%.1f' r='4' fill='%s' stroke='%s' stroke-width='2'>%s</circle>" % (x, y, SURFACE, colour, tip)
    return ("<rect x='%.1f' y='%.1f' width='7' height='7' fill='%s' stroke='%s' stroke-width='1.5' transform='rotate(45 %.1f %.1f)'>%s</rect>"
            % (x - 3.5, y - 3.5, GREY, SURFACE, x, y, tip))


def left(o):
    o.append(text(LX0 - 44, TOP - 30, "Highest star mass, in solar masses", 12, INK, "start", "600"))
    o.append(text(LX0 - 44, TOP - 14, "kaon potential 120 MeV deep, both nucleon parts", 11, MUTED))
    for tick in (1.4, 1.6, 1.8, 2.0, 2.2, 2.4):
        o.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1'/>" % (LX0, ly(tick), LX1, ly(tick), GRID))
        o.append(text(LX0 - 8, ly(tick) + 4, "%.1f" % tick, 11, MUTED, "end"))
    o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (LX0, BASE, LX1, BASE, MUTED))
    o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1' stroke-dasharray='2 3'/>" % (lx(1.0), TOP, lx(1.0), BASE, MUTED))
    for scale, label in ((0.5, "half"), (1.0, "present"), (1.5, "1.5 times"), (2.0, "twice")):
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1'/>" % (lx(scale), BASE, lx(scale), BASE + 5, MUTED))
        o.append(text(lx(scale), BASE + 18, label, 11, MUTED, "middle"))
    o.append(text((LX0 + LX1) / 2, BASE + 38, "Strange quark mass relative to its present value", 11, MUTED, "middle"))
    for name in ("paper", "stiff"):
        for rule, dash in (("mass", ""), ("sigma", "6 4")):
            pts = [(s, out["curve_mmax_%s_120_%s_%s" % (name, rule, tag(s))]) for s in SCALES
                   if "curve_mmax_%s_120_%s_%s" % (name, rule, tag(s)) in out]
            extra = " stroke-dasharray='%s'" % dash if dash else ""
            o.append("<polyline points='%s' fill='none' stroke='%s' stroke-width='2' stroke-linejoin='round'%s/>"
                     % (" ".join("%.1f,%.1f" % (lx(s), ly(m)) for s, m in pts), COLOUR[name], extra))
            for s, m in pts:
                o.append(mark(lx(s), ly(m), rule, COLOUR[name], "%s, %s, strange quark at %.1f times its present mass: %.3f solar masses"
                              % (NAME[name], RULE[rule], s, m)))
    # the limit without kaons, which the lines approach on the right
    for name in ("paper", "stiff"):
        m = out["%s_set_mmax_without_kaons" % name]
        o.append("<line x1='%.1f' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1' stroke-dasharray='1 3'/>" % (lx(1.35), ly(m), LX1 + 6, ly(m), COLOUR[name]))
        o.append(text(LX1 + 10, ly(m) + 4, "no kaons: %.2f" % m, 11, MUTED))
    o.append(text(lx(0.56), ly(2.19), NAME["stiff"], 11, INK, "start", "600", halo=True))
    o.append(text(lx(1.08), ly(1.43), NAME["paper"], 11, INK, "start", "600", halo=True))


def right(o):
    o.append(text(RX0 - 96, TOP - 30, "Change when the strange quark is 10% lighter", 12, INK, "start", "600"))
    o.append(text(RX0 - 96, TOP - 14, "solar masses; left of the line the limit falls", 11, MUTED))
    step = (BASE - TOP - 26) / (len(ROWS) - 1 + 1)
    y = TOP + 10
    for tick in (-0.10, -0.08, -0.06, -0.04, -0.02, 0.0, 0.02):
        colour = MUTED if tick == 0 else GRID
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1'/>" % (rx(tick), TOP, rx(tick), BASE, colour))
        o.append(text(rx(tick), BASE + 18, "0" if tick == 0 else signed(tick, 2), 11, MUTED, "middle"))
    o.append(text((RX0 + RX1) / 2, BASE + 38, "Change in the highest star mass", 11, MUTED, "middle"))
    previous = None
    for name, depth in ROWS:
        if previous is not None and previous != name:
            y += step
        if previous != name:
            o.append("<rect x='%d' y='%.1f' width='10' height='10' rx='2' fill='%s'/>" % (RX0 - 96, y - 9, COLOUR[name]))
            o.append(text(RX0 - 82, y, NAME[name], 11, INK, "start", "600"))
            y += step * 0.9
        previous = name
        o.append(text(RX0 - 10, y + 4, "%d MeV" % depth, 11, MUTED, "end"))
        o.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1' stroke-dasharray='1 4'/>" % (RX0, y, RX1, y, GRID))
        for rule in ("strong", "sigma", "mass"):
            key = "change_lighter_10pc_%s_%d_%s" % (name, depth, rule)
            if key in out:
                o.append(mark(rx(out[key]), y, rule, COLOUR[name], "%s, potential %d MeV deep, %s: %s solar masses"
                              % (NAME[name], depth, RULE[rule], signed(out[key], 4))))
        y += step * 0.86


def draw():
    falls = out["falls_when_lighter_cases_mass_and_sigma_rules"]
    cases = out["cases_mass_and_sigma_rules"]
    o = ["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' aria-labelledby='t d'>" % (W, H, W, H),
         "<title id='t'>The strange quark mass and the highest neutron star mass in a model whose kaon-condensed phase is stable</title>",
         "<desc id='d'>Left: the highest neutron star mass rises steadily with the strange quark mass from half to twice its present value, "
         "for two nucleon parts and two rules, and approaches the value without kaons. Right: with a strange quark 10 percent lighter "
         "the highest mass falls in %d of %d combinations of case and rule under the two main rules, by up to %.2f solar masses. "
         "Under a third, stronger rule it rises in %d of %d cases.</desc>"
         % (falls, cases, -out["mass_rule_change_lighter_largest"], out["strong_rule_rises_lighter"], out["strong_rule_cases"]),
         "<rect width='%d' height='%d' fill='%s'/>" % (W, H, SURFACE),
         text(20, 28, "Where kaon matter is a stable phase, a lighter strange quark lowers the neutron star mass limit", 16, INK, "start", "600"),
         text(20, 48, "A published model of neutron stars with a kaon condensate (1999), rebuilt here and matched to its printed numbers. How the strange", 12, MUTED),
         text(20, 64, "quark mass enters the model is this project's addition, tried under three rules. Model results, not measurements.", 12, MUTED)]
    x = 24
    for rule, width in (("mass", 150), ("sigma", 268), ("strong", 0)):
        o.append(mark(x + 6, 88, rule, INK if rule != "strong" else GREY, RULE[rule]))
        if rule != "strong":
            dash = " stroke-dasharray='6 4'" if rule == "sigma" else ""
            o.append("<line x1='%d' y1='88' x2='%d' y2='88' stroke='%s' stroke-width='2'%s/>" % (x + 14, x + 36, INK, dash))
        label = RULE[rule] + (" (right panel only)" if rule == "strong" else "")
        o.append(text(x + (42 if rule != "strong" else 16), 92, label, 12))
        x += width + 28
    left(o)
    right(o)
    o.append(text(20, H - 10, "Mixed phase built with Gibbs conditions in bulk: Coulomb and surface energies are left out. Rows on the right are "
                  "depths of the kaon potential in nuclear matter.", 11, MUTED))
    o.append("</svg>")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    (HERE / "kaon-meson-exchange-strange-quark.svg").write_text(draw(), encoding="utf-8")
    print("wrote docs/examples/kaon-meson-exchange-strange-quark.svg")
