---
id: c-covert-chance-budget
kind: computed
question: q-mind-physicalism
statement: If every participant without observable command-following at the four sites of Bodien et al. that list several paradigms received each listed paradigm once and every test erred independently at the same rate, chance alone would produce the observed 53 positives at a false-positive rate of 7.6% per test, at 3.9% if a best-of rule chose from two assessments of each paradigm and at 33% if each participant had received a single test.
calc: {script: calc/covert_chance_budget.py, key: break_even_multi_every_attempts1, value: 0.076013, rel_tol: 1.0e-04}
depends_on: [r-bodien-site-rates, r-bodien-site-paradigms]
created: {session: 20261219-531e56, by: founder, date: 2026-12-19}
checks:
  - type: recomputed
    result: pass
    of: s79a79c8d7
    session: 20261219-531e56
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Ran calc/covert_chance_budget.py: break_even_multi_every_attempts1 = 0.076013, as in the front matter. Script inputs match Bodien appendix Table S7 p. 15 (22/10, 39/6, 15/5, 70/26, 52/12, 43/1) and Table S3 p. 11 paradigm counts (4/2, 0/1, 1/1, 3/2, 2/4, 0/1), which I read in the PDF myself, and the two records. Wrote my own Newton-iteration code from those inputs: four sites give 159 and 53; break-even 0.076013, 0.038758, 0.026008 (every paradigm, 1-3 attempts) and 0.3333, 0.1835, 0.1264 (one test, also closed form); all 18 chance counts in the body table match to one decimal. Model text (independence, at least one positive, positive dependence lowering counts) is correct. One limit not stated: ''every listed paradigm is the most exposure the tables allow'' counts Hand (act,img) at Weill Cornell once; as two paradigms the break-even falls to 7.4%. Small, so pass with this note.'
---

Run `python3 calc/covert_chance_budget.py`. Inputs: participants and positives per site from the [site table](r-bodien-site-rates.md) and paradigms per site from the [paradigm table](r-bodien-site-paradigms.md). The four sites are Weill Cornell, Massachusetts General, Cambridge and Liège: 159 participants without observable command-following and 53 positives.

Chance positives at the four sites, against 53 observed:

| Tests per participant | Assessments per paradigm | 1% per test | 5% per test | 8% per test | Rate that gives 53 |
|---|---:|---:|---:|---:|---:|
| Every listed paradigm | 1 | 8.1 | 36.9 | 55.3 | 7.6% |
| Every listed paradigm | 2 | 15.7 | 64.9 | 90.6 | 3.9% |
| Every listed paradigm | 3 | 22.9 | 86.1 | 113.4 | 2.6% |
| One test | 1 | 1.6 | 8.0 | 12.7 | 33.3% |
| One test | 2 | 3.2 | 15.5 | 24.4 | 18.4% |
| One test | 3 | 4.7 | 22.7 | 35.2 | 12.6% |

“Every listed paradigm” counts each entry of the paradigm table as one test. That is the most exposure the published tables allow without repeats, unless “Hand (act,img)” at Weill Cornell is two paradigms: then the rate that gives 53 with one attempt is 7.4% instead of 7.6%. “One test” is the least. The truth lies between them and the published files do not say where. “Assessments per paradigm” stands for the three wordings of the [rule for repeats](r-bodien-repeat-rule.md): one for “the first assessment”, more for “the best response on the first day” or “the best response on each imaging technique”. The pooled study does not report how many assessments anyone had.

**The model.** A participant is positive when at least one test is positive. Every test has the same false-positive rate and tests are independent. On one person they are unlikely to be: the same brain, the same day, often the same recording. Positive dependence lowers every chance count in the table, so each row is the upper end for its rate and exposure. The script reports each site separately as well.

**What it shows.** Chance alone is a serious rival to real responses only if the rate per test is several percent or the rule for repeats chose the best of several attempts. With every listed paradigm once, a rate of 5% gives about 37 of the 53 and 8% gives all of them. With two attempts per paradigm a rate of 4% is enough. With one test per person even 8% gives fewer than 13.

**What it does not show.** It does not show that the positives are chance. It contains no measured false-positive rate: the pooled study reports none. Those rates have to come from the method papers that appendix Table S2 lists, and the task [t-covert-response-chance-budget](../../tasks/t-covert-response-chance-budget.md) asks for them. Rates measured in healthy people or in sham runs may not carry over to injured brains, whose recordings have more artefact and movement. The calculation also ignores real responses: in a population with some true positives, fewer of the 53 are left for chance to explain.
