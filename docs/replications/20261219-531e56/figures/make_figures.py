"""Draw the figures used in ../README.md. Standard library only. Run: python3 make_figures.py"""

import pathlib

HERE = pathlib.Path(__file__).parent
INK, MUTED, GRID, SURFACE = "#191919", "#666666", "#e6e6e6", "#ffffff"
BLUE, ORANGE, AQUA, BAND = "#257de0", "#f47230", "#00b894", "#f1f1f1"
FONT = "font-family='system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif'"

# Same inputs as calc/covert_chance_budget.py: the four sites that list more than one
# paradigm. (participants without observable command-following, fMRI paradigms, EEG paradigms)
SITES = ((22, 4, 2), (15, 1, 1), (70, 3, 2), (52, 2, 4))
OBSERVED = 53


def text(x, y, s, size=12, fill=INK, anchor="start", weight="400"):
    return (f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{fill}' "
            f"text-anchor='{anchor}' font-weight='{weight}' {FONT}>{s}</text>")


def frame(width, height, title, subtitle, body):
    return "\n".join([
        f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {width} {height}' "
        f"width='{width}' height='{height}' role='img' aria-label='{title}'>",
        f"<rect width='{width}' height='{height}' fill='{SURFACE}'/>",
        text(24, 30, title, 16, INK, weight="600"),
        text(24, 50, subtitle, 12, MUTED),
        *body, "</svg>", ""])


def chance(rate, every, attempts):
    """Expected positives from chance alone, independent tests, positive if any test is."""
    total = 0.0
    for n, fmri, eeg in SITES:
        tests = (fmri + eeg if every else 1) * attempts
        total += n * (1 - (1 - rate) ** tests)
    return total


def budget():
    """c-covert-chance-budget against r-noirhomme-binomial-null and the nominal level."""
    width, height = 720, 470
    left, right, top, bottom = 64, 560, 84, 380
    xmax, ymax = 0.12, 100

    def px(r):
        return left + r / xmax * (right - left)

    def py(v):
        return bottom - min(v, ymax) / ymax * (bottom - top)

    body = []
    # measured on random data: binomial test after leave-one-out cross-validation, 8 to 10%
    body.append(f"<rect x='{px(0.08):.1f}' y='{top}' width='{px(0.10) - px(0.08):.1f}' "
                f"height='{bottom - top}' fill='{BAND}'/>")
    for v in (0, 20, 40, 60, 80, 100):
        body.append(f"<line x1='{left}' x2='{right}' y1='{py(v):.1f}' y2='{py(v):.1f}' stroke='{GRID}' stroke-width='1'/>")
        body.append(text(left - 10, py(v) + 4, str(v), 11, MUTED, "end"))
    for r in (0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12):
        body.append(text(px(r), bottom + 20, f"{round(r * 100)}%", 11, MUTED, "middle"))
    body.append(text((left + right) / 2, bottom + 44,
                     "False-positive rate of one test, if every test errs independently at that rate", 12, MUTED, "middle"))
    body.append(text(24, top - 14, "Positives expected from chance alone", 12, MUTED))
    # nominal level
    body.append(f"<line x1='{px(0.05):.1f}' x2='{px(0.05):.1f}' y1='{top}' y2='{bottom}' "
                f"stroke='{MUTED}' stroke-width='1' stroke-dasharray='4 4'/>")
    body.append(text(px(0.05) + 6, top + 14, "Nominal 5%", 11, MUTED))
    for i, line in enumerate(("Measured on", "random data,", "one method:", "8 to 10%")):
        body.append(text(px(0.09), py(45) + 14 * i, line, 11, MUTED, "middle"))
    # observed
    body.append(f"<line x1='{left}' x2='{right}' y1='{py(OBSERVED):.1f}' y2='{py(OBSERVED):.1f}' "
                f"stroke='{INK}' stroke-width='1.5'/>")
    body.append(text(right + 8, py(OBSERVED) + 4, "53 observed", 12, INK, weight="600"))
    lines = (("Every paradigm, best of two", True, 2, ORANGE, 0.038758),
             ("Every paradigm once", True, 1, BLUE, 0.076013),
             ("One test per person", False, 1, AQUA, None))
    steps = [i / 400 * xmax for i in range(401)]
    for name, every, attempts, colour, cross in lines:
        pts = [(px(r), py(chance(r, every, attempts))) for r in steps if chance(r, every, attempts) <= ymax + 0.5]
        body.append("<polyline points='" + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) +
                    f"' fill='none' stroke='{colour}' stroke-width='2' stroke-linejoin='round' stroke-linecap='round'/>")
        if cross:
            body.append(f"<circle cx='{px(cross):.1f}' cy='{py(OBSERVED):.1f}' r='4.5' fill='{colour}' "
                        f"stroke='{SURFACE}' stroke-width='2'/>")
    # direct labels in text ink, a colour swatch carries identity
    labels = (("Every paradigm, best of two", ORANGE, px(0.004) + 16, py(92), "reaches 53 at 3.9%"),
              ("Every paradigm once", BLUE, right + 24, py(chance(xmax, True, 1)) + 4, "reaches 53 at 7.6%"),
              ("One test per person", AQUA, right + 24, py(chance(xmax, False, 1)) + 4, "reaches 53 only at 33%"))
    for name, colour, x, y, sub in labels:
        body.append(f"<rect x='{x - 16:.1f}' y='{y - 9:.1f}' width='10' height='10' rx='2' fill='{colour}'/>")
        body.append(text(x, y, name, 12, INK, weight="600"))
        body.append(text(x, y + 15, sub, 11, MUTED))
    (HERE / "fig_budget.svg").write_text(frame(
        width, height, "How many of the 53 positives chance can explain",
        "159 people without observable command-following at the four sites that list several paradigms.", body))


def control():
    """c-null-control-size: null runs needed, against the one published not-following control."""
    width, height = 720, 280
    left, right = 250, 600
    rows = (("Published not-following control", 6, "0 positives: rate below 39%", AQUA),
            ("Bound the rate below 6%", 49, "if none is positive", BLUE),
            ("Tell 5% from 10%", 233, "5% error, 90% power", BLUE),
            ("Tell 5% from the break-even 7.6%", 746, "5% error, 90% power", BLUE))
    body = [text(24, 76, "Independent null recordings needed", 12, MUTED)]
    for i, (name, n, note, colour) in enumerate(rows):
        y = 96 + i * 46
        w = max(n / 800 * (right - left), 3)
        body.append(f"<line x1='{left}' x2='{left}' y1='{y - 4}' y2='{y + 26}' stroke='{GRID}' stroke-width='1'/>")
        body.append(f"<path d='M{left},{y} h{w - 4:.1f} a4,4 0 0 1 4,4 v14 a4,4 0 0 1 -4,4 h-{w - 4:.1f} z' fill='{colour}'/>")
        body.append(text(left - 12, y + 15, name, 12, INK, "end"))
        body.append(text(left + w + 10, y + 10, str(n), 12, INK, weight="600"))
        body.append(text(left + w + 10, y + 25, note, 11, MUTED))
    (HERE / "fig_control.svg").write_text(frame(
        width, height, "A negative control has to be large to say anything",
        "Exact binomial, one-sided. The published control had six healthy people.", body))


if __name__ == "__main__":
    budget()
    control()
    print("wrote", ", ".join(sorted(p.name for p in HERE.glob("*.svg"))))
