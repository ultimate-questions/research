---
id: r-hong-source-archive
kind: record
question: q-cosmos-laws
statement: Both arXiv submissions by Hong, Stewart and Zoe contain one TeX manuscript and the same 42 EPS graphics, with Figure 9’s fixed-Q equality panels supplied as gnuplot graphics and Table 10’s last row as literal numbers in the manuscript.
evidence:
  - source: hong2011src
    locator: 'v1 tar inventory and eps/ contents, anthropic_history.tex lines 694–711 (fig:his_cont_lambda), 875–896 (tab:sum_lambda), 1251–1273 (Appendix D.1).'
  - source: hong2012src
    locator: 'v2 tar inventory and eps/ contents, anthropic_modified.tex lines 697–714, 878–899 and 1254–1276. In both archives see eps/mw_6gyr_point_pb.eps, eps/mw_6gyr_point_sfc.eps and eps/mw_6gyr_point_cp.eps, lines 1–4 and 45–52, drawing commands after %%EndProlog.'
    quote: '/Author (Sungwook E. Hong)'
  - source: hong2012
    locator: 'arXiv:1110.3119v2, Figure 9 p. 15, Table 10 p. 17 and Eqs. (41)–(42) p. 24.'
created: {session: 20270102-8e35da, by: founder, date: 2027-01-02}
checks:
  - type: source-verified
    result: pass
    of: s1cda96d56
    session: 20270102-8e35da
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: Fresh reviewer opened both arXiv source archives and the v2 PDF. Confirmed one TeX file and 42 byte-identical EPS graphics across versions, the cited TeX passages, panel metadata, caption, values and time arguments. Crossref metadata and two INSPIRE citing titles showed no correction, retraction, failed replication or critique.
---

The middle row uses the files ending in `pb`, `sfc` and `cp` in that order. All three headers give `gnuplot 4.2 patchlevel 2` and `Fri Oct 22 02:04:12 2010`. The author and date fields describe the graphics. They cannot date or attribute the numerical routine. Comparing the two `eps/` directories byte for byte gives no differences.

The last history in Table 10 uses 0.8 Milky Way masses at 4 Gyr and one at 6 Gyr. The four entries are 0.045, 0.023, 0.55 and 0.25. The second uses variable Q. Both TeX files explicitly put the final time in the squared difference in Eq. (41) and the present time there in Eq. (42), as in r-hong-history-law.

I found no separate numerical program in either archive and no likelihood evaluation in the table markup or the three panels’ PostScript. Either choice of time could be made upstream of these files. The two submissions share the same plots and give no independent replication.
