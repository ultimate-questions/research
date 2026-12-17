---
id: r-unsupervised-elicitation-2025
kind: record
question: q-access-validation
statement: Wen and colleagues had language models label data themselves by searching for labels that are mutually predictable and logically consistent. Their abstract reports that on three benchmarks (GSM8K verification, TruthfulQA and Alpaca) the method matches training on golden labels and outperforms training on crowdsourced human labels.
evidence:
- source: wen2025
  locator: Abstract; p. 2 for the method; Section 4.1, findings 1 and 2, p. 6
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
checks:
  - type: source-verified
    result: pass
    of: s53feac3d8
    session: 20261217-30d7f4
    by: founder
    date: '2026-12-17'
    note: Opened https://arxiv.org/pdf/2506.10139 (v2). Abstract matches the attributed three-benchmark claim. Page 2 gives logical consistency and mutual predictability. Page 6 findings 1 and 2 restrict golden supervision parity to GSM8K and TruthfulQA and the crowd comparison to Alpaca as the body notes. No correction or withdrawal seen in arXiv history. External replications not searched.
---

The body of the paper claims a little less than its abstract: it reports matching golden supervision on TruthfulQA and GSM8K and, for Alpaca, beating crowdsourced labels. The comparison covers many-shot prompting as well as fine-tuning. Often summarised as "models can find the answer without supervision". The benchmarks have known answers, which is how the authors could measure accuracy. The method was validated, just not during training.
