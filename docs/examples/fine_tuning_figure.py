"""Draw fine-tuning-model.svg from the output of calc/fine_tuning_model.py.

Standard library only. Run from the repository root:
    python3 docs/examples/fine_tuning_figure.py
Every bar is a conditional output of the model with equal priors as a convention.
None is anyone's estimate.
"""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
INK, MUTED, GRID, SURFACE = "#191919", "#666666", "#e6e6e6", "#ffffff"
COLOURS = {"design": "#257de0", "multiverse": "#f47230", "necessity": "#00b894", "brute": "#f2a600"}
NAMES = {"design": "Design", "multiverse": "Multiverse", "necessity": "Necessity", "brute": "Brute fact"}
ORDER = ("design", "multiverse", "necessity", "brute")
FONT = "font-family='system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif'"

# (group heading or None, row label, f, d, m, q)
ROWS = (
    ("A multiverse makes life-permitting constants certain: the window hardly matters",
     "1 in 2.6 permits life", 0.382265, "certain", "some universe", "open"),
    (None, "1 in 1,000", 1.0e-3, "certain", "some universe", "open"),
    (None, "1 in 10⁶⁰", 1.0e-60, "certain", "some universe", "open"),
    ("No rival makes them likely: the window is the whole argument",
     "1 in 2.6 permits life", 0.382265, "certain", "this universe", "open"),
    (None, "1 in 1,000", 1.0e-3, "certain", "this universe", "open"),
    (None, "1 in 10⁶⁰", 1.0e-60, "certain", "this universe", "open"),
    ("Other readings, changed from the first case with the window fixed at 1 in 4 × 10¹³",
     "A deeper theory would fix these values", 2.37806e-14, "certain", "some universe", "fixed to permit"),
    (None, "Life is one aim in a hundred", 2.37806e-14, "one aim in a hundred", "some universe", "open"),
    (None, "A designer's aims are unknown", 2.37806e-14, "same as brute", "some universe", "open"),
    (None, "All three objections at once", 2.37806e-14, "same as brute", "this universe", "open"),
)


def text(x, y, s, size=12, fill=INK, anchor="start", weight="400"):
    return (f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{fill}' "
            f"text-anchor='{anchor}' font-weight='{weight}' {FONT}>{s}</text>")


def main():
    out = json.loads(subprocess.run([sys.executable, "-I", str(ROOT / "calc" / "fine_tuning_model.py")],
                                    capture_output=True, text=True, check=True).stdout)
    table = {(r["f"], r["d"], r["m"], r["q"]): r["posterior"] for r in out["rows"]}
    width, left, right = 800, 290, 770
    body, y = [], 98
    # legend
    lx = left
    for a in ORDER:
        body.append(f"<rect x='{lx}' y='70' width='12' height='12' rx='2' fill='{COLOURS[a]}'/>")
        body.append(text(lx + 18, 81, NAMES[a], 12, INK))
        lx += 112
    for group, label, f, d, m, q in ROWS:
        if group:
            y += 14
            body.append(text(24, y, group, 12, INK, weight='600'))
            y += 14
        post = table[(f, d, m, q)]
        x = left
        for a in ORDER:
            w = post[a] * (right - left)
            if w >= 1.0:
                body.append(f"<rect x='{x + 1:.1f}' y='{y}' width='{max(w - 2, 1):.1f}' height='24' rx='3' fill='{COLOURS[a]}'/>")
                if w >= 34:
                    ink = "#0b0b0b" if a == "brute" else "#ffffff"
                    body.append(text(x + w / 2, y + 16, f"{post[a]:.2f}", 11, ink, "middle", "600"))
            x += w
        body.append(text(left - 12, y + 16, label, 12, INK, "end"))
        y += 34
    height = y + 34
    body.append(text(24, height - 14, "Every bar starts from equal weight on the four answers, as a convention. A designer is taken to want life for certain unless a row says otherwise.", 11, MUTED))
    svg = "\n".join([
        f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {width} {height}' width='{width}' height='{height}' "
        f"role='img' aria-label='When the size of the window matters'>",
        f"<rect width='{width}' height='{height}' fill='{SURFACE}'/>",
        text(24, 30, "When the size of the window matters", 16, INK, weight="600"),
        text(24, 50, "Posterior share of each answer once life-permitting constants are taken into account.", 12, MUTED),
        *body, "</svg>", ""])
    (HERE / "fine-tuning-model.svg").write_text(svg)
    print("wrote fine-tuning-model.svg")


if __name__ == "__main__":
    main()
