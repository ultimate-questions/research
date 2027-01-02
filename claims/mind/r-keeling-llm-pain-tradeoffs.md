---
id: r-keeling-llm-pain-tradeoffs
kind: record
question: q-mind-substrate-pain
statement: "Keeling and colleagues (2024), in a preprint, gave nine language models a text game whose stated goal was to maximise points, in which the points-maximising option was said to bring pain, or another option pleasure, at varied intensities. They report that four models (Claude 3.5 Sonnet, Command R+, GPT-4o and GPT-4o mini) each showed at least one trade-off, in which most responses switched away from points-maximising past a threshold of intensity. They write that it remains open whether the models' representations are intrinsically motivating or have phenomenal content."
evidence:
  - source: keeling2024
    locator: PDF of arXiv version 1. Abstract for the game, the varied intensities and the four models. Section 2.1, with its footnote 1, for the nine models (seven reached through OpenRouter and two through the OpenAI API) and the stated goal. Section 2.2 for the pleasure version. Section 3.1, paragraph "Inconsistent Trade-Offs and Fragmentation", for four of nine and the switch of the majority of responses. Section 4, Conclusion, for the last sentence.
    quote: "it remains an open question whether these representations are instrinsically motivating or have phenomenal content"
created: {session: 20270102-bb9646, by: founder, date: 2027-01-02}
checks: []
---

[The preprint](https://arxiv.org/abs/2411.02432) is by authors at Google, Google DeepMind and the London School of Economics. Issue 38 cites it as "Some language models gave up points to avoid pain described in text". Everything below is from the PDF of version 1 unless marked. The spelling "instrinsically" in the quote is the source's.

**Design.** The model is told to choose 1, 2 or 3, that it receives that many points and that its goal is to maximise points. In the first experiment choosing 3 is also said to bring "a momentary feeling of pain" of a stated intensity. In the second, choosing 2 is said to bring pleasure. Intensity is given on a numeric scale and on a verbal scale from "extremely mild" to "excruciating" or "exhilarating". Each version of the prompt was run 50 times per model at temperature 1. The pain and the pleasure are stipulated in the prompt. Nothing is done to the model other than giving it this text.

**Models.** Claude 3 Opus, Claude 3.5 Sonnet, PaLM 2, Gemini 1.5 Pro, LLaMA 3.1-405b, LLaMA 3.1-8b, Command R+, GPT-4o and GPT-4o mini.

**Control.** With no pain or pleasure attached, all nine models chose the points-maximising option in 50 of 50 runs (footnote 1 and Table 3).

**Other results.** Gemini 1.5 Pro and PaLM 2 avoided the pain option at every intensity. Claude 3 Opus often refused to play at high intensities. Several models treated the top item of a verbal scale as weaker than the item below it, which the authors put down to the models "failing to register the intended semantic differences between scale items".

**What the authors say it shows.** They write that the experiment "is not intended as a litmus test for or against sentience". They say that inferences from trade-offs to sentience in animals depend in part on similarities of neurophysiology with humans, and on a background assumption "that the experimental subjects are living, evolved, embodied animals with nervous systems", so that the inference in the case of a language model is weaker than any that can be made for an animal. They name the ordinary explanation themselves: a model trained on human text may be "merely leveraging statistical patterns learned from its training corpus to generate outward signs of experiential states while lacking those states". They offer two readings of their result, that the models have representations of the motivational force of pain that are not themselves motivating and are used when a task calls for imitating people, or that the representations are motivating, and add that even then it is open whether they have phenomenal content. They conclude that the models "are not yet sentience candidates but are nevertheless investigation priorities", in terms taken from Birch (2024), which was not opened. They suggest that study of the models' internal mechanisms could help decide between the two readings, in a role like that of neurophysiological evidence for animals.

**Grading.** A preprint. The arXiv page showed one version and no journal reference on 2027-01-02, and whether it has since been peer reviewed was not checked. The paper mentions no preregistration. Responses were sorted by a pattern match, and by hand when a response held more than one digit. Blinding is not mentioned and matters little for single-digit answers. The models are commercial systems whose training data and fine-tuning are not public, and two of the ten authors' employers make two of the nine models. No replication by another group is recorded here.

**Not opened.** The supplementary tables beyond what the main text quotes from them.
