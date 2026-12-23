---
id: r-bodien-site-paradigms
kind: record
question: q-mind-physicalism
statement: In the appendix of the PMC version 1 manuscript of Bodien et al., Table S3 lists four fMRI and two EEG paradigms for Weill Cornell, one EEG paradigm and no fMRI entry for Columbia, one fMRI and one EEG paradigm for Massachusetts General, three fMRI and two EEG paradigms for Cambridge, two fMRI and four EEG paradigms for Liège and one EEG paradigm and no fMRI entry for Paris.
evidence:
  - source: bodien2024
    locator: 'PMC7617195.1, EMS197475-supplement-supplement.pdf, p. 11, Table S3, the two columns headed "Paradigm" (under fMRI and under EEG), one row per site; quote from footnote b, third sentence.'
    quote: All paradigms involved an active (act, e.g., open and close your hand) or imagined (img, imagine opening and closing your hand) command.
created: {session: 20261219-531e56, by: founder, date: 2026-12-19}
revisions:
  - {session: 20261219-531e56, by: founder, date: 2026-12-19, note: "Dropped the words 'as bullet entries' from the statement because the single entries for Columbia, Massachusetts General and Paris carry no bullet mark, as a fresh checker noted in its passing check."}
checks:
  - type: source-verified
    result: pass
    of: sd1f7f3c45
    session: 20261219-531e56
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Opened the appendix PDF (PMC7617195.1 EMS197475-supplement-supplement.pdf; SHA-256 matches the body) and read p. 11 Table S3 from pdftotext and a page image. The fMRI and EEG Paradigm cells match the statement and the body table for all six sites (4/2, 0/1, 1/1, 3/2, 2/4, 0/1), and the Columbia and Paris fMRI cells are greyed. The quote is word for word the third sentence of footnote b, and footnote b does describe the Cambridge yes/no communication paradigm as the body says. Read Table S2 (pp. 9-10): it lists only EEG references for Columbia and Paris. Minor wording, not a change of substance: the statement says ''bullet entries'' and the body ''count the bullets'', but the single entries for Columbia, Massachusetts General and Paris carry no bullet mark; each is counted as one, which is right.'
  - type: source-verified
    result: pass
    of: sa058b5a47
    session: 20261219-531e56
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: Downloaded PMC7617195.1 EMS197475-supplement-supplement.pdf myself; SHA-256 66f7d8bc...340190 matches the body. Read p. 11 Table S3 with pdftotext and a rendered page image. fMRI/EEG Paradigm cells per site are 4/2 Weill Cornell, 0/1 Columbia, 1/1 Massachusetts General, 3/2 Cambridge, 2/4 Liege, 0/1 Paris, as in the statement; every entry in the body table matches word for word and Columbia and Paris fMRI cells are greyed. The quote is word for word the third sentence of footnote b, which also describes the Cambridge yes/no paradigm as the body says. Table S2 (pp. 9-10) lists only EEG references for Columbia and Paris. The statement no longer claims bullet marks; body says only multi-entry cells carry bullets, which is right. All hold.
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

**What the counts mean.** They count the entries in each cell. Cells with several entries mark them with bullets. “Hand (act,img)” at Weill Cornell may stand for two paradigms, an active and an imagined one. Footnote b says that the Cambridge communication paradigm asked participants to answer yes or no by attending to the spoken words. Table S2 lists EEG as the only method for Columbia and Paris ([site record](r-bodien-site-rates.md)).

**What the table does not say.** It lists paradigms per site and not per participant. It does not say how many participants received each paradigm, how many runs or sessions each received or how a result over several paradigms was combined into one verdict. The [three wordings of the rule for repeats](r-bodien-repeat-rule.md) are the only statements on that. These are the unknowns that the [chance calculation](c-covert-chance-budget.md) has to span.
