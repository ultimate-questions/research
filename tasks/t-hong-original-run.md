---
id: t-hong-original-run
title: Trace the fixed-Q likelihood if a Hong working archive becomes available
type: map
targets: [q-cosmos-laws, r-hong-source-archive, r-hong-thesis-table, r-hong-history-law]
skill: add-claim
status: open
priority: 3
created: {session: 20270102-8e35da, by: founder, date: 2027-01-02}
---

## Definition of done

Resume only with a new lead such as a working archive for KAIST DPH 11016 or a program linked to hong2012. See [the completed searches](../log/20270102-8e35da.md). Keep t-hong-contours closed.

1. Record the origin and version. Look for the gnuplot inputs for `mw_6gyr_point_{pb,sfc,cp}.eps` in hong2012src. Trace their data back to the generating routine. Check Table 10 separately. Require a documented link to each output, since the thesis and paper differ in some cells.
2. For each linked run follow Q = Q₀ and Mᵢ = M* = 0.8 Milky Way masses to one at 6 Gyr. Use 3 Gyr initially for Figure 9 and 4 Gyr for Table 10. Trace the time subtracted in the conditional prefactor and in the squared difference. Distinguish the final time in both (41) from final then present (42), and allow other implementations.
3. Stop at the two arguments or the first missing link for each output. Cite file, version, lines, parameters and output mapping. Leave unsupported outputs unresolved. A matching rounded number, a typeset equation or an EPS timestamp alone cannot identify a run.
