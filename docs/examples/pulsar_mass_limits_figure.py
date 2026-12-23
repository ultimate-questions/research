"""Draw pulsar-mass-limits.svg from the inputs of calc/pulsar_mass_limits.py.

Standard library only. Run from the repository root:
    python3 docs/examples/pulsar_mass_limits_figure.py
The dashed lines are levels one author stated. The bars are published
measurements with their quoted uncertainty. Nothing here is anyone's estimate.
"""
import importlib.util
import pathlib

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
INK, MUTED, GRID, SURFACE, SERIES = "#191919", "#666666", "#e6e6e6", "#ffffff", "#257de0"
FONT = "font-family='system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif'"

spec = importlib.util.spec_from_file_location("pulsar_mass_limits", ROOT / "calc" / "pulsar_mass_limits.py")
calc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(calc)

# (value, first label line, second label line, side of the line the label sits on)
LEVELS = (
    (1.5, "1997", "limit about 1.5", "end"),              # r-smolin-heavy-pulsar-1997
    (calc.LIMITS["1p6"], "2006", "limit about 1.6", "start"),   # r-smolin-mass-limit-2006
    (calc.LIMITS["2p0"], "2012", "limit below 2", "start"),     # r-smolin-mass-limit-2012
    (calc.LIMITS["2p5"], "1997", "above 2.5 refutes", "start"),  # r-smolin-heavy-pulsar-1997
)
STARS = (
    ("PSR J0740+6620", "radio timing", calc.MASSES["j0740"]),     # r-psr-j0740-mass
    ("PSR J0952-0607", "companion model", calc.MASSES["j0952"]),  # r-psr-j0952-mass
)
BOUND = 2.09   # r-romani-maximum-mass-bound, at three standard errors

W, H = 760, 330
LEFT, RIGHT, TOP, BOTTOM = 170, 40, 112, 52
LO, HI = 1.3, 2.8


def x(mass):
    return LEFT + (mass - LO) / (HI - LO) * (W - LEFT - RIGHT)


def text(px, py, s, size=12, fill=INK, anchor="start", weight="400", halo=False):
    ring = " stroke='%s' stroke-width='4' paint-order='stroke' stroke-linejoin='round'" % SURFACE if halo else ""
    return ("<text x='%.1f' y='%.1f' font-size='%d' fill='%s' text-anchor='%s' font-weight='%s'%s %s>%s</text>"
            % (px, py, size, fill, anchor, weight, ring, FONT, s))


def draw():
    rows = [TOP + 34, TOP + 80, TOP + 126]
    base = H - BOTTOM
    o = ["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' "
         "aria-labelledby='t d'>" % (W, H, W, H),
         "<title id='t'>Three stated limits and two measured neutron star masses</title>",
         "<desc id='d'>Stated upper mass limits at about 1.5, about 1.6 and below 2 solar masses, and a level of 2.5 "
         "above which one star was said to refute the proposal. PSR J0740+6620 measured at 2.08 plus or minus 0.07. "
         "PSR J0952-0607 measured at 2.35 plus or minus 0.17. The highest neutron star mass is reported to be above "
         "2.09 at three standard errors.</desc>",
         "<rect width='%d' height='%d' fill='%s'/>" % (W, H, SURFACE),
         text(20, 28, "Three stated limits, two measured neutron stars", 16, INK, "start", "600"),
         text(20, 48, "Dashed: the upper mass limits Smolin stated for a universe at a local maximum of black holes.", 12, MUTED),
         text(20, 64, "Bars: published masses with one standard error.", 12, MUTED)]
    tick = 1.4
    while tick < HI + 1e-9:
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1'/>" % (x(tick), TOP, x(tick), base, GRID))
        o.append(text(x(tick), base + 18, "%.1f" % tick, 11, MUTED, "middle"))
        tick += 0.2
    o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (LEFT, base, W - RIGHT, base, MUTED))
    o.append(text((LEFT + W - RIGHT) / 2, base + 38, "Mass in solar masses", 11, MUTED, "middle"))
    for value, first, second, side in LEVELS:
        px = x(value)
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1.5' stroke-dasharray='6 4'/>"
                 % (px, TOP - 6, px, base, MUTED))
        shift = -6 if side == "end" else 6
        o.append(text(px + shift, TOP - 22, first, 11, INK, side, "600"))
        o.append(text(px + shift, TOP - 8, second, 11, MUTED, side))
    for (name, how, (mass, error)), py in zip(STARS, rows):
        o.append(text(20, py - 2, name, 12, INK, "start", "600"))
        o.append(text(20, py + 13, how, 11, MUTED))
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='2' stroke-linecap='round'/>"
                 % (x(mass - error), py, x(mass + error), py, SERIES))
        o.append("<circle cx='%.1f' cy='%d' r='5' fill='%s' stroke='%s' stroke-width='2'/>" % (x(mass), py, SERIES, SURFACE))
        o.append(text(x(mass + error) + 10, py + 4, "%.2f ± %.2f" % (mass, error), 12, INK, halo=True))
    py = rows[2]
    o.append(text(20, py - 2, "Highest mass", 12, INK, "start", "600"))
    o.append(text(20, py + 13, "bound by the measurers", 11, MUTED))
    end = W - RIGHT - 4
    o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='2'/>" % (x(BOUND), py, end - 6, py, SERIES))
    o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='2' stroke-linecap='round'/>"
             % (x(BOUND), py - 7, x(BOUND), py + 7, SERIES))
    o.append("<path d='M %.1f %d L %.1f %d L %.1f %d Z' fill='%s'/>" % (end, py, end - 9, py - 5, end - 9, py + 5, SERIES))
    o.append(text(x(BOUND) + 10, py - 10, "above %.2f at three standard errors" % BOUND, 12, INK, halo=True))
    o.append("</svg>")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    (HERE / "pulsar-mass-limits.svg").write_text(draw(), encoding="utf-8")
    print("wrote docs/examples/pulsar-mass-limits.svg")
