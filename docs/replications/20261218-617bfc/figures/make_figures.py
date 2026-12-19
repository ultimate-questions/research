"""Draw the figures used in ../README.md. Standard library only. Run: python3 make_figures.py"""

import pathlib
from math import asinh, sqrt

HERE = pathlib.Path(__file__).parent
INK, MUTED, GRID, SURFACE = "#191919", "#666666", "#e6e6e6", "#ffffff"
BLUE, ORANGE = "#257de0", "#f47230"
FONT = "font-family='system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif'"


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


def detuning():
    """c-ellis-detuning-lifetime: time from a = 0 to a = 2 against the excess radiation."""
    def t(delta):
        return (asinh(3 / sqrt(delta)) + asinh(1 / sqrt(delta))) / sqrt(2)
    width, height = 720, 400
    left, right, top, bottom = 64, 560, 84, 330
    exps = [2, 4, 6, 8, 10]
    def px(e):
        return left + (e - 2) / 8 * (right - left)
    def py(v):
        return bottom - v / 20 * (bottom - top)
    body = []
    for v in (0, 5, 10, 15, 20):
        body.append(f"<line x1='{left}' x2='{right}' y1='{py(v):.1f}' y2='{py(v):.1f}' stroke='{GRID}' stroke-width='1'/>")
        body.append(text(left - 10, py(v) + 4, str(v), 11, MUTED, "end"))
    sup = {2: "10⁻²", 4: "10⁻⁴", 6: "10⁻⁶", 8: "10⁻⁸", 10: "10⁻¹⁰"}
    for e in exps:
        body.append(text(px(e), bottom + 20, sup[e], 11, MUTED, "middle"))
    body.append(text((left + right) / 2, bottom + 44, "Excess radiation over the exactly tuned value (finer tuning to the right)", 12, MUTED, "middle"))
    body.append(text(24, top - 14, "Time from zero size to twice the static radius", 12, MUTED))
    pts = " ".join(f"{px(e):.1f},{py(t(10.0 ** -e)):.1f}" for e in exps)
    body.append(f"<polyline points='{pts}' fill='none' stroke='{BLUE}' stroke-width='2' stroke-linejoin='round' stroke-linecap='round'/>")
    for e in exps:
        body.append(f"<circle cx='{px(e):.1f}' cy='{py(t(10.0 ** -e)):.1f}' r='4.5' fill='{BLUE}' stroke='{SURFACE}' stroke-width='2'/>")
    body.append(text(px(2) + 10, py(t(1e-2)) + 16, "5.0", 12, INK))
    body.append(text(px(10) + 12, py(t(1e-10)) + 4, "18.0", 12, INK))
    note_x, note_y = px(6) + 24, py(5) - 30
    body.append(text(note_x, note_y, "Each 100-fold finer tuning adds only 3.26.", 12, INK, weight="600"))
    body.append(text(note_x, note_y + 17, "Only exact tuning gives an unlimited past.", 12, MUTED))
    (HERE / "fig_detuning.svg").write_text(frame(
        width, height, "An unlimited static past needs exact tuning",
        "Closed model with radiation and a cosmological constant. Times in units of the static radius.", body))


def overlap():
    """c-bodien-technique-overlap: who was positive among the 79 tested with both techniques."""
    aqua, neutral = "#00b894", "#d9d9d9"
    width, height = 720, 372
    left, right = 24, 696
    counts = [("fMRI only", 21, BLUE), ("Both", 5, aqua), ("EEG only", 10, ORANGE), ("Neither", 43, neutral)]
    total = sum(n for _, n, _ in counts)
    unit = (right - left) / total
    body = []
    x, y, h = left, 84, 30
    for name, n, colour in counts:
        w = n * unit
        body.append(f"<rect x='{x + 1:.1f}' y='{y}' width='{w - 2:.1f}' height='{h}' rx='4' fill='{colour}'/>")
        body.append(text(x + w / 2, y + h + 18, name, 12, INK, "middle"))
        body.append(text(x + w / 2, y + h + 34, str(n), 12, MUTED, "middle"))
        x += w
    body.append(text(left, y + h + 62, "Unrelated tests would give about 5 positive on both. The count was 5.", 12, INK, weight="600"))
    top = 232
    body.append(text(left, top, "Positive on at least one test, by how many tests a person had", 12, MUTED))
    bar_left, bar_right = 130, 520
    rows = [("One test", 24, 162), ("Both tests", 36, 79)]
    for i, (name, k, n) in enumerate(rows):
        yy = top + 22 + i * 40
        w = k / n / 0.5 * (bar_right - bar_left)
        body.append(f"<line x1='{bar_left}' x2='{bar_left}' y1='{yy - 4}' y2='{yy + 22}' stroke='{GRID}' stroke-width='1'/>")
        body.append(f"<path d='M{bar_left},{yy} h{w - 4:.1f} a4,4 0 0 1 4,4 v10 a4,4 0 0 1 -4,4 h-{w - 4:.1f} z' fill='{BLUE}'/>")
        body.append(text(bar_left - 10, yy + 13, name, 12, INK, "end"))
        body.append(text(bar_left + w + 10, yy + 13, f"{k} of {n} ({100 * k / n:.0f}%)", 12, INK))
    (HERE / "fig_overlap.svg").write_text(frame(
        width, height, "The two brain tests rarely flag the same person",
        "79 people with no bedside response to commands who had both fMRI and EEG. Appendix Table S11b.", body))


if __name__ == "__main__":
    detuning()
    overlap()
    print("wrote", ", ".join(sorted(p.name for p in HERE.glob("*.svg"))))
