---
id: r-smith-megyesi-corrected-model
kind: record
question: q-anomalies-tukdam-baseline
statement: Smith and colleagues (2023) correct the equation of Megyesi and colleagues for estimating summed temperature from the Total Body Score. Refitting the 68 original cases they obtain log10 of accumulated degree-days = 0.00155 × score² + 1.81, with a residual standard deviation of 0.201, so the 95% prediction interval multiplies or divides the point estimate by 2.52. Their table gives 269 degree-days for a score of 20, interval 106 to 683, and 601 for a score of 25, interval 235 to 1530. They warn that the interval could be entirely unreliable where circumstances differ enough from those cases.
evidence:
  - source: smith2023megyesi
    locator: Europe PMC full text (PMC10092795), a letter without section headings. The paragraph beginning 'Performing OLS regression as described above' for the coefficients and the factor. Table 1 for the two rows. The last paragraph but one, beginning 'Both Megyesi et al.', for the warning.
    quote: Thus, the result of model uncertainty is to multiply or divide the point estimate by a constant factor of 2.52.
created: {session: 20270102-fb6341, by: founder, date: 2027-01-02}
checks:
  - type: source-verified
    result: pass
    of: s2d554f588
    session: 20270102-fb6341
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: 'Fresh-context reviewer. Europe PMC full-text XML of PMC10092795, the open copy of the published letter, and the MEDLINE record (PMID 36183150). Matched, in the paragraph beginning ''Performing OLS regression as described above'', ''on the full set of 68 cases from the original report yields A = 0.00155, B = 1.81, and σ = 0.201'', and the quote, exact. Table 1 rows ''20 | 269 | 106–683'' and ''25 | 601 | 235–1530''. In the paragraph beginning ''Both Megyesi et al.'', ''if the environmental circumstances are sufficiently different from those represented in the sample of 68 cases, the computed PI could be entirely unreliable''. Recomputed: 10^(2.00 × 0.201) is 2.523, and the point estimates for scores of 20 and 25 are 269.2 and 600.8. Every pinpoint of the locator is right. The closest call of the three: the factor of 2.52 neglects the uncertainty in the estimated mean while the table rows include it, and the statement pairs the two without saying so. No figure differs from its source, so it passes, and a stricter reading of a dropped qualifier would fail it. Body notes: the words fresh and skeleton for the ends of the scale are in neither source, and the review cited in the body shares an author with the letter. MEDLINE lists two ''Comment on'' links and nothing else. Four citing articles, none a reply. Publisher pages and Crossref were refused by the network.'
---

[This letter](https://pmc.ncbi.nlm.nih.gov/articles/PMC10092795/) corrects a widely used formula for reading time since death from visible decay. The letter says the original paper has been cited more than 550 times. The forensic report on two tukdam cases names that formula as one of two that did not give accurate assessments of its cases and prints no value (`r-tidwell-forensic-report-conditions`). The letter is recorded so that the values can be computed. The paper of Megyesi and colleagues itself was not opened, and neither was its table of what each score means.

**The score.** The Total Body Score adds scores for the head, the trunk and the limbs and runs from 3 to 35. That range is from the letter's Table 1 and from a review read in this session (Weisensee and Atwell, PMC11898555). Weisensee is also the letter's corresponding author, so the review is not an independent description.

**What was wrong.** The original paper gave the uncertainty as a fixed number of degree-days to add or subtract. Since the fit was made on the logarithm, the uncertainty has to multiply and divide. The original interval included negative values and was too wide for low scores and too narrow for high ones. The letter says it leaves the other assumptions of the original study in place. It also puts back two cases that the original had excluded as outliers, and it replaces a multiplier of 1, which gives a 68% interval, with 2.00.

**The sample behind the model.** Sixty-eight cases. The letter says a later reanalysis by others left out "all cases with entomologically derived PMIs, indoor cases, and cases with ADD values greater than 3000", which means the 68 include indoor cases. The letter does not say how many. A thesis on indoor decay gives the number as 11 (`r-ceciliason-thesis-indoor-courses`, p. 34 of its source). The review describes the 68 as retrospective forensic cases from various settings across the United States, dead for 2 to 200 days.

**The authors' own caution.** They call the sample small and unrepresentative. They write that the interval is valid only if future cases come from the same distribution of circumstances, that this assumption "is likely to be violated in important ways", and that investigators should use it "with great care". They add that in practice the interval "may provide reasonable ranges of uncertainty" if the change in circumstances does not alter the relation much.

**How the interval is built.** The bounds lie 2.00 residual standard deviations either side of the fitted logarithm, 2.00 being the value for 66 degrees of freedom. This leaves out the uncertainty of the fitted line itself, which the letter says is "less than 5% for TBS values less than 32". The printed table includes it, so its intervals are slightly wider: for a score of 19 it gives 234 degree-days with an interval of 92.4 to 594.

**How wide the interval is.** A given score goes with a range of summed temperature of more than sixfold, since 2.52 squared is 6.35. Read the other way, bodies with the same summed temperature can differ by many points of score and still be ordinary for this sample. That restatement is mine.

**A note in the letter.** It carries the line "Correction added on 29 December 2022, after first online publication: The authors have made further revisions."

**Grading.** A letter to the editor that corrects a published equation. MEDLINE links it as a comment on the two papers it discusses and lists no reply.
