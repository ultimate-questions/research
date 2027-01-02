---
id: r-hong-history-curves
kind: record
question: q-cosmos-laws
statement: Hong, Stewart and Zoe plot a fixed final mass of one Milky Way mass at 6 Gyr in Figure 2 and histories with that final mass and an earlier mass at most or at least 0.8 Milky Way masses at 4 Gyr in Figure 5.
evidence:
  - source: hong2012
    locator: 'arXiv:1110.3119v2, Figure 2 left p. 7 blue curve and caption, Figure 5 upper right p. 11 red (≤) and blue (≥) curves and caption. Use the vector PDF at the source URL.'
created: {session: 20270102-6685f1, by: founder, date: 2027-01-02}
checks:
  - type: source-verified
    result: pass
    of: saebad0423
    session: 20270102-6685f1
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: Fresh-context reviewer opened arXiv:1110.3119v2 (12 Jan 2012). Figure 2 p. 7 blue fixes one Milky Way mass at 6 Gyr. Figure 5 p. 11 right uses that final mass and red ≤, green = and blue ≥ 0.8 Milky Way masses at 4 Gyr. Reproduced all 15 heights to hundredths via the documented SVG procedure. No updates found in Crossref or apparent critique or replication failure in two INSPIRE citing titles, a limited search.
---

These are readings of plotted lines, with arbitrary vertical units for each curve. The paper does not tabulate these heights. No equality history from Figure 5 enters the extraction.

| log₁₀(Λ/Λ₀) | Fig. 2 blue | Fig. 5 red | Fig. 5 blue |
|---:|---:|---:|---:|
| 0 | 51.49 | 60.70 | 8.67 |
| 0.5 | 156.06 | 178.79 | 32.50 |
| 1 | 417.70 | 431.80 | 144.69 |
| 1.5 | 709.14 | 474.57 | 561.80 |
| 2 | 320.20 | 49.34 | 456.17 |

To repeat the reading, run `pdftocairo -f 7 -l 7 -svg paper.pdf page7.svg` and repeat for page 11. In the colored stroke paths before the SVG transform, use tenths of a PDF point. The horizontal spans are approximately 1774.61–2745.39 (log range −2 to 3) and 3952.27–4923.05 (−1 to 3). Take the nearest path vertex at each requested abscissa, subtract the rounded baseline 5910.78 from its upward y coordinate and round to hundredths. For example at log value 1 the y values are about 6328.48, 6342.58 and 6055.47. Coordinate precision exceeds the accuracy of the plotted curves.

The panels share a paper and modelling assumptions. They are auxiliary data for an internal comparison, with no independent empirical replication implied.
