---
id: r-gelderman-dutch-decay-series
kind: record
question: q-anomalies-tukdam-baseline
statement: Gelderman and colleagues (2018) scored decay from photographs in 91 Dutch cases with a known time since death, 79 of them found indoors, on a scale from 3 to 18. The median score was 6, and a score of 6 was found in 44% of cases. For 59 of 76 indoor cases the room temperature was not known and 18 °C was assumed. For indoor cases the score accounted for 67% of the variation in the log of time since death. The authors report that in all ten cases dead for 10 days or longer, up to 60 days, with scores between 8 and 12, their formulae did not give an accurate approximation of the time since death.
evidence:
  - source: gelderman2018
    locator: Europe PMC full text (PMC5920129). Table 1 for the scale. Materials and methods, 'Estimating the post-mortem interval using the decomposition scoring method and ADD', second paragraph, for the assumed temperature. Results, same heading, first three paragraphs for the 91, the 79, the median, the 44% and the 59 of 76, and the fifth paragraph with Table 3 for the 67%. Discussion, same heading, last paragraph, for the ten cases.
    quote: In all the cases with an actual PMI of 10 days or longer (n = 10), the formulas do not give an accurate approximation of the PMI.
created: {session: 20270102-fb6341, by: founder, date: 2027-01-02}
checks: []             # never typed by hand: use 'uq.py check --write'
---

[This study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5920129/) is one of the series `t-tukdam-comparison-class` asked for. The full text was read. Its online appendix with the characteristics of the cases was not opened.

**Who the bodies were.** Cases of two Dutch public health services from 2001 to 2016, adults, complete and photographed. People who died in a hospital or nursing home were excluded, "because often no decomposition phenomena are visible yet". Skeletonised bodies were excluded. Ages ran from 20 to 92 with a mean of 54.

**How the time since death was known.** From bystanders present at the death, the last newspaper or television guide used, mail, insects, the last contact or the last use of social media. The authors call this a possible bias and say the estimate "will always have a margin of error".

**Temperature.** For bodies indoors it was mostly not known. Where unknown, 18 °C was filled in. Humidity is not given.

**The scale.** Three regions, each scored from 1 to 6: 1 no visible change, 2 the early changes such as blood pooling and stiffness, 3 putrefaction, 4 caving in of tissue and leathery skin, 5 and 6 loss of soft tissue. Stage 3 holds grey to green discoloration, bloating, marbling, blisters and purge fluid together, because the authors found that these do not come in a fixed order. So the scale cannot tell a body with discoloration from a bloated one.

**Raters.** Forensic physicians scored photographs of cases they did not know. Twelve raters scored 45 test photographs. The kappa values ran from 0.74 to 0.97, and the authors call agreement moderate for two of the nine values and high for seven.

**The spread.** Most cases were recent: the summed temperature indoors had a median of 28.5 degree-days, and a score of 6 means early changes without putrefaction. Only ten cases had been dead 10 days or longer. Their scores ran from 8 to 12. A score of 8 cannot be reached with all three regions in putrefaction, so at least one body dead for 10 days or more had a region without visible putrefaction. That reading is mine. The formulae for indoor cases, from the paper's Table 3, are time in days = 10^(-1.18 + 0.22 × score) and summed temperature in degree-days = 10^(-0.05 + 0.23 × score).

**Can it stand as a comparison?** Only loosely. The bodies were found, not watched. The temperature was assumed and lower than in the monastery rooms. The scale merges the signs that matter here. Ten cases carry the whole range beyond ten days, and for those the authors' own formulae failed. It does show that a formula built on indoor bodies fits poorly once bodies have been dead for more than about ten days.

**Grading.** A retrospective series from routine practice with blinded scoring. MEDLINE lists one comment on it (PMID 30151627), which was not opened.
