---
id: r-bodien-site-paradigms
kind: record
question: q-mind-physicalism
statement: In the appendix of the PMC version 1 manuscript of Bodien et al., Table S3 lists as bullet entries four fMRI and two EEG paradigms for Weill Cornell, one EEG paradigm and no fMRI entry for Columbia, one fMRI and one EEG paradigm for Massachusetts General, three fMRI and two EEG paradigms for Cambridge, two fMRI and four EEG paradigms for Liège and one EEG paradigm and no fMRI entry for Paris.
evidence:
  - source: bodien2024
    locator: 'PMC7617195.1, EMS197475-supplement-supplement.pdf, p. 11, Table S3, the two columns headed "Paradigm" (under fMRI and under EEG), one row per site; quote from footnote b, third sentence.'
    quote: All paradigms involved an active (act, e.g., open and close your hand) or imagined (img, imagine opening and closing your hand) command.
created: {session: 20261219-531e56, by: founder, date: 2026-12-19}
checks: []             # never typed by hand: use 'uq.py check --write'
---

[Open appendix](https://pmc-oa-opendata.s3.amazonaws.com/PMC7617195.1/EMS197475-supplement-supplement.pdf), SHA-256 `66f7d8bcbfbfde805ac4842a277cb605cf17a10f3b5269bbf4107b8c5e340190`.

| Site | fMRI paradigms | EEG paradigms |
|---|---|---|
| Weill Cornell | Hand (act,img); Tennis (img); Swim (img); Spatial navigation (img) | Tennis (img); Swim (img) |
| Columbia | none listed, cells greyed | Hand (act) |
| Massachusetts General | Hand (img) | Hand (img) |
| Cambridge | Tennis (img); Spatial navigation (img); Communication | Hand (act); Toes (act) |
| Liège | Tennis (img); Spatial navigation (img) | Hand (act); Toes (act); Counting targets; Attending to color |
| Paris | none listed, cells greyed | Hand (act) |

**What the counts mean.** They count the bullets in each cell. “Hand (act,img)” at Weill Cornell may stand for two paradigms, an active and an imagined one. Footnote b says that the Cambridge communication paradigm asked participants to answer yes or no by attending to the spoken words. Table S2 lists EEG as the only method for Columbia and Paris ([site record](r-bodien-site-rates.md)).

**What the table does not say.** It lists paradigms per site and not per participant. It does not say how many participants received each paradigm, how many runs or sessions each received or how a result over several paradigms was combined into one verdict. The [three wordings of the rule for repeats](r-bodien-repeat-rule.md) are the only statements on that. These are the unknowns that the [chance calculation](c-covert-chance-budget.md) has to span.
