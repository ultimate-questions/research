"""Draw pulsar-mass-limits.svg from the inputs of calc/pulsar_mass_limits.py.

Standard library only. Run from the repository root:
    python3 docs/examples/pulsar_mass_limits_figure.py
The dashed lines are levels that sources stated. The bars are published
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

# (value, first label line, second label line, side of the line the label sits on, label tier)
LEVELS = (
    (1.5, "1997", "limit about 1.5", "end", 0),                       # r-smolin-heavy-pulsar-1997
    (calc.LIMITS["1p6"], "2004, 2006", "limit below 1.6", "start", 1),   # r-smolin-2004-conditions, r-smolin-mass-limit-2006
    (calc.LIMITS["2p0"], "2008, 2012", "obstacle at 2", "start", 0),     # r-brown-lee-rho-two-tests, r-smolin-mass-limit-2012
    (calc.LIMITS["2p4"], "2010 review", "2.4 excludes exotica", "end", 1),  # r-lattimer-prakash-two-solar-mass
    (calc.LIMITS["2p5"], "1997, 2004", "2.5 certainly refutes", "start", 0),  # r-smolin-heavy-pulsar-1997
)
STARS = (
    ("PSR J1614-2230", "radio timing", calc.MASSES["j1614"]),            # r-romani-2025-mass-bound
    ("PSR J0740+6620", "radio timing", calc.MASSES["j0740"]),            # r-psr-j0740-mass
    ("PSR J0952-0607", "companion model, 2025", calc.MASSES["j0952"]),   # r-romani-2025-mass-bound
)
# r-romani-2025-mass-bound, at three standard errors
BOUNDS = (
    ("Highest mass", "radio timing only", calc.BOUNDS["radio_only"][1]),
    ("Highest mass", "all pulsars", calc.BOUNDS["all_pulsars"][1]),
)

W, H = 760, 440
LEFT, RIGHT, TOP, BOTTOM = 170, 40, 150, 52
LO, HI = 1.3, 2.8
STEP = 44


def x(mass):
    return LEFT + (mass - LO) / (HI - LO) * (W - LEFT - RIGHT)


def text(px, py, s, size=12, fill=INK, anchor="start", weight="400", halo=False):
    ring = " stroke='%s' stroke-width='4' paint-order='stroke' stroke-linejoin='round'" % SURFACE if halo else ""
    return ("<text x='%.1f' y='%.1f' font-size='%d' fill='%s' text-anchor='%s' font-weight='%s'%s %s>%s</text>"
            % (px, py, size, fill, anchor, weight, ring, FONT, s))


def draw():
    rows = [TOP + 30 + STEP * i for i in range(len(STARS) + len(BOUNDS))]
    base = H - BOTTOM
    o = ["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' "
         "aria-labelledby='t d'>" % (W, H, W, H),
         "<title id='t'>Stated levels and measured neutron star masses</title>",
         "<desc id='d'>Stated upper mass limits for neutron stars at about 1.5 and below 1.6 solar masses, a level "
         "of 2 named as a serious obstacle, a level of 2.4 said to exclude exotic matter and a level of 2.5 said to "
         "refute the proposal for certain. PSR J1614-2230 measured at 1.937 plus or minus 0.014. PSR J0740+6620 at "
         "2.08 plus or minus 0.07. PSR J0952-0607 at 2.35 plus or minus 0.11. The highest neutron star mass is "
         "reported to be above 1.93 from radio timing alone and above 2.12 from all pulsars, at three standard "
         "errors.</desc>",
         "<rect width='%d' height='%d' fill='%s'/>" % (W, H, SURFACE),
         text(20, 28, "Stated levels and measured neutron stars", 16, INK, "start", "600"),
         text(20, 48, "Dashed: levels named for the upper mass limit of neutron stars, with the year each was stated.", 12, MUTED),
         text(20, 64, "Bars: published masses with one standard error. Arrows: the measurers' lower bounds.", 12, MUTED)]
    tick = 1.4
    while tick < HI + 1e-9:
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1'/>" % (x(tick), TOP, x(tick), base, GRID))
        o.append(text(x(tick), base + 18, "%.1f" % tick, 11, MUTED, "middle"))
        tick += 0.2
    o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1'/>" % (LEFT, base, W - RIGHT, base, MUTED))
    o.append(text((LEFT + W - RIGHT) / 2, base + 38, "Mass in solar masses", 11, MUTED, "middle"))
    for value, first, second, side, tier in LEVELS:
        px = x(value)
        top = TOP - 6 - 30 * tier
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1.5' stroke-dasharray='6 4'/>"
                 % (px, top, px, base, MUTED))
        shift = -6 if side == "end" else 6
        o.append(text(px + shift, top - 16, first, 11, INK, side, "600", True))
        o.append(text(px + shift, top - 2, second, 11, MUTED, side, "400", True))
    for (name, how, (mass, error)), py in zip(STARS, rows):
        o.append(text(20, py - 2, name, 12, INK, "start", "600"))
        o.append(text(20, py + 13, how, 11, MUTED))
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='2' stroke-linecap='round'/>"
                 % (x(mass - error), py, x(mass + error), py, SERIES))
        o.append("<circle cx='%.1f' cy='%d' r='5' fill='%s' stroke='%s' stroke-width='2'/>" % (x(mass), py, SERIES, SURFACE))
        places = 3 if error < 0.05 else 2
        label = "%.*f ± %.*f" % (places, mass, places, error)
        if mass < 2.0:   # keep the label clear of the dashed line at 2.0
            o.append(text(x(mass - error) - 12, py + 4, label, 12, INK, "end", halo=True))
        else:
            o.append(text(x(mass + error) + 12, py + 4, label, 12, INK, halo=True))
    end = W - RIGHT - 4
    for (name, how, bound), py in zip(BOUNDS, rows[len(STARS):]):
        o.append(text(20, py - 2, name, 12, INK, "start", "600"))
        o.append(text(20, py + 13, how, 11, MUTED))
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='2'/>" % (x(bound), py, end - 6, py, SERIES))
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='2' stroke-linecap='round'/>"
                 % (x(bound), py - 7, x(bound), py + 7, SERIES))
        o.append("<path d='M %.1f %d L %.1f %d L %.1f %d Z' fill='%s'/>" % (end, py, end - 9, py - 5, end - 9, py + 5, SERIES))
        o.append(text(x(bound) + 10, py - 10, "above %.2f at three standard errors" % bound, 12, INK, halo=True))
    o.append("</svg>")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    (HERE / "pulsar-mass-limits.svg").write_text(draw(), encoding="utf-8")
    print("wrote docs/examples/pulsar-mass-limits.svg")
