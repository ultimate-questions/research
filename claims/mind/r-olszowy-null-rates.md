---
id: r-olszowy-null-rates
kind: record
question: q-mind-physicalism
statement: 'Olszowy et al. treated resting-state fMRI as null data, including scans of patients from the Cambridge Research into Impaired Consciousness group, fitted assumed block designs with the noise models of AFNI, FSL, SPM and SPM''s FAST, and report that none of the four gave positive rates around the 5% significance level of the cluster inference.'
evidence:
  - source: olszowy2019
    locator: Discussion, third paragraph, fourth sentence
    quote: For none of the pre-whitening approaches were the positive rates around 5%, which was the significance level used in the cluster inference.
  - source: olszowy2019
    locator: 'Results, paragraph beginning "In order to investigate the impact of the whitening performance", sixth sentence'
    quote: Resting state data were used as null data.
created: {session: 20261219-531e56, by: founder, date: 2026-12-19}
checks:
  - type: source-verified
    result: pass
    of: s1309edafa
    session: 20261219-531e56
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: Opened the PMC open-data text PMC6428826.1.txt. The first quote is word for word the fourth sentence of the third Discussion paragraph (beginning 'Compared to FSL and SPM'), which also holds the 'substantial part of the autocorrelated noise' sentence quoted in the body. The second quote is the sixth sentence of the Results paragraph beginning 'In order to investigate the impact of the whitening performance'. Table 1 row CRIC, Resting state, Cambridge UK, 73 subjects, 3 T, TR 2 s matches; CRIC is expanded as Cambridge Research into Impaired Consciousness. Methods define the positive rate as the proportion of subjects with at least one significant cluster and describe 16 assumed boxcar designs; the 'Problematically' paragraph names the default mode network. The approximate figure readings in the body are labelled unverified and I did not check them.
---

Table 1 lists the patient dataset as “CRIC, Resting state, Cambridge, UK”, 73 subjects, 3 T, repetition time 2 s. The same Discussion paragraph says that “FSL and SPM left a substantial part of the autocorrelated noise in the data and the statistics were biased.”

**What was measured.** The positive rate here is the share of subjects with at least one significant cluster anywhere in the brain, at the first level, for designs that did not exist. For a command test this is the right kind of number: activation where no command was given. It is not the rate of any site's pipeline in the [pooled study](r-bodien-site-rates.md). Those may restrict the search to regions, compare two tasks or demand a pattern rather than any cluster.

**Readings not verified.** The fMRI reviewer of this round read rates for the CRIC resting data off the paper's figures, roughly 21% for FSL and 38% for SPM at a 30-second design and 8 mm smoothing. Those are approximate digitised readings, not checked by the lead, and are not used as data here.

**The mirror caution.** The authors warn (Discussion, paragraph beginning “Problematically”) that resting data treated as task data can show activation in the default mode network. Part of a resting-state positive rate can be real spontaneous activity that happens to match the assumed design. For a command test that is still a false positive.
