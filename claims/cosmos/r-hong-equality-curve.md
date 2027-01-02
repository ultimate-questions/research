---
id: r-hong-equality-curve
kind: record
question: q-cosmos-laws
statement: Hong, Stewart and Zoe plot Λ times the comoving likelihood for exactly 0.8 Milky Way masses at 4 Gyr and one Milky Way mass at 6 Gyr as the green curve in the upper right of Figure 5.
evidence:
  - source: hong2012
    locator: 'arXiv:1110.3119v2, rendered p. 11, Figure 5 upper right, axes and colour-coded caption (green equals sign). Vector path at Λ/Λ₀ = 1, 10 and 100.'
created: {session: 20270102-023eb8, by: founder, date: 2027-01-02}
checks:
  - type: source-verified
    result: pass
    of: scc2651d28
    session: 20270102-023eb8
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: Fresh-context reviewer opened arXiv:1110.3119v2 (12 Jan 2012), rendered p. 11, Figure 5 upper right. Verified the Λ factor, final one Milky Way mass at 6 Gyr, green equality 0.8 at 4 Gyr and SVG readings 35.24, 377.07, 73.17 above 5910.78. Locator and body supported. No linked Crossref notices or updates, no apparent critique or failed replication in two INSPIRE citing titles, metadata search only.
---

Run `pdftocairo -f 11 -l 11 -svg paper.pdf page11.svg`. Follow the green stroke starting near horizontal coordinate 3952.27, before its SVG transform. The logarithmic axis covers −1 to 3 from about 3952.27 to 4923.05. Take the nearest vertex at each tick and subtract the rounded baseline 5910.78 as in [the other curve readings](r-hong-history-curves.md).

| Λ/Λ₀ | Horizontal | Vertical | Height in tenths of a PDF point |
|---:|---:|---:|---:|
| 1 | 4194.96 | 5946.02 | 35.24 |
| 10 | 4437.66 | 6287.85 | 377.07 |
| 100 | 4680.35 | 5983.95 | 73.17 |

These are measurements of the drawing in arbitrary units. They carry no estimate of plotting accuracy. The three points come from one model curve in the same figure as the inequality inputs. They provide an internal check only.
