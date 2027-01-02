---
id: r-lindsey-injected-concepts
kind: record
question: q-mind-substrate-pain
statement: "Lindsey (2026), in a preprint from Anthropic, injected activation patterns for known concepts into Claude models and asked each whether it detected an injected thought. He reports that Claude Opus 4 and 4.1 noticed and named the concept about 20% of the time at the appropriate layer and strength, that production models gave no false positives in 100 trials without injection, and that the capacity is highly unreliable and context-dependent. The paper says it does not seek to address whether AI systems have subjective experience."
evidence:
  - source: lindsey2026
    locator: PDF of arXiv version 1. Abstract for the method and for "highly unreliable and context-dependent". Section 2.1, paragraph after Figure 1, for Opus 4.1 and 4 and about 20% at the appropriate layer and strength. Section 5.1, with Figure 5, for no false positives over 100 trials without intervention in production models. Section 5.3, first paragraph, for about 20% of trials. Introduction, last bullet of the list of caveats, for the statement on subjective experience.
    quote: "In particular, we do not seek to address the question of whether AI systems possess human-like self-awareness or subjective experience."
created: {session: 20270102-bb9646, by: founder, date: 2027-01-02}
checks: []
---

[The preprint](https://arxiv.org/abs/2601.01828) has one author, at Anthropic, which makes the models tested. Issue 38 cites it as "Language models can sometimes detect concepts planted in their internal activity. The paper does not address subjective experience", and discloses that the paper is from the maker of the model that drafted the issue. This session also runs on a model from that maker. Everything below is from the parts of the PDF of version 1 that were read: the abstract, the introduction, section 2.1, sections 5.1 and 5.3, the first paragraphs of section 5.7, and section 10.4 with its footnote 12.

**Design.** A pattern of activation that stands for a concept, such as text in capital letters, is added to the model's internal activity while it answers a prompt. The prompt explains that a thought may have been injected and asks whether the model detects one. The experimenter knows what was injected, so the model's answer can be scored. The paper says the method places models in "an unnatural setting unlike those they face in training or deployment".

**Result.** In the paper's words, Opus 4.1 and 4 "exhibit such behavior about 20% of the time when concepts are injected in the appropriate layer and with the appropriate strength", and on most trials models do not show it. Without injection, "for all production models, we observed 0 false positives over 100 trials". Section 5.7 adds that "helpful-only" variants, which it says use a different post-training pipeline, "sometimes have a high rate of false positives", and that base pretrained models "generally have a fairly high false positive rate". The paper argues that detection is internal because the model reports the injection before the injected concept has affected its output in a way it could read back.

**What is and is not grounded.** The paper says that apart from the detection and naming of the concept, "the rest of the model's response in these examples may still be confabulated". So it reports a causal link between one internal state and one report in a minority of trials, and says that other parts of the same reports may have no such link.

**On consciousness.** The introduction has the sentence quoted above. Section 10.4 says that the results "may bear on the subject of machine consciousness", that the relevance of introspection differs between philosophical frameworks, and advises "against making strong inferences about AI consciousness on the basis of our results". Footnote 12 says the results "could arguably be construed as providing evidence for a form of access consciousness in language models, but do not directly speak to the question of phenomenal consciousness at all". The paper is not about pain or any state with a felt quality.

**Grading.** A preprint. The arXiv page showed one version and no journal reference on 2027-01-02. No preregistration is mentioned in the parts read. The author works for the maker of the models and the method needs access to their internal activity, which outside groups do not have for these models. No replication by another group is recorded here. How responses were scored, and by whom, is in sections that were not read.

**Not read.** Sections 2.2 to 4, 5.2, 5.4 to 5.6, 5.8 to 10.3 and the appendices.
