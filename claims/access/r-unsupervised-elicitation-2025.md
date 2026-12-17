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
checks: []
---

The body of the paper claims a little less than its abstract: it reports matching golden supervision on TruthfulQA and GSM8K and, for Alpaca, beating crowdsourced labels. The comparison covers many-shot prompting as well as fine-tuning. Often summarised as "models can find the answer without supervision". The benchmarks have known answers, which is how the authors could measure accuracy. The method was validated, just not during training.
