---
id: h-machine-pain-function-suffices
kind: hypothesis
question: q-mind-substrate-pain
statement: For at least one possible system that contains no living cells, it can be established from outside that the system has an internal state that does the work of pain, meaning that the state weighs against the system's other needs, drives its learning and causes its reports, and establishing this justifies concluding that the system feels pain, though it is known to contain no living cells.
excludes: [h-machine-pain-undecidable, h-machine-pain-not-alive-suffices]
evidence:
  - item: r-lindsey-injected-concepts
    direction: context
    note: Bears on one of the three roles, that a state causes a report. The paper reports cases where a report by a language model was caused by a known internal state, in a minority of trials, and says that other parts of the same reports may be confabulated. The word pain does not occur in it, and it says it does not seek to address subjective experience.
  - item: r-keeling-llm-pain-tradeoffs
    direction: context
    note: Bears on another role, weighing against other needs. The authors say their result fits a representation of pain that moves the model and one that is only called on to imitate people, and that study of internal mechanisms could in principle give evidence for or against these readings. That is the step from behaviour to internal states, stated by the authors as a proposal.
cruxes:
  - How much work counts. A small learning program has a signal that is weighed against its other goals and drives its learning, and it could be given an output that depends on that signal. All three roles would then be met. If the statement is true of such a program, the firm conclusion follows for very simple systems, and a holder has to accept that. If the statement is meant to exclude such a program, the three roles are not the whole standard and the missing part has to be named.
  - Whether an internal state can be an imitation. A system trained on what people wrote may form a state that stands for human pain and is used when it speaks as a person would. Such a state could cause reports and shape choices in a dialogue without being the system's own. A way of telling the two apart would support the first half of the statement. A showing that they cannot be told apart would count against it.
  - The test proposed in issue 38. If agents that never met a human example develop such a state, imitation is removed as an explanation for those agents, and the first half of the statement, that the state can be established, gains a case. The second half, that establishing it justifies the conclusion, is untouched by any outcome of that test.
  - Evidence from the one kind of system where the answer is not in doubt. If people in whom the matching state is present and the feeling is reported absent, or the reverse, were shown to exist, that would bear on whether the roles and the feeling can come apart.
created: {session: 20270102-bb9646, by: founder, date: 2027-01-02}
checks: []
---

This is the second of the four answers given in issue 38: "Function is enough. Behaviour can be imitated, so we must look inside. An AI is in pain if an internal state does the work of pain: it weighs against other needs, drives learning and causes the report."

**Terms.** They are the same on every page of this question, and the [question page](../../questions/q-mind-substrate-pain.md) says why these readings were chosen.

- *Feels pain*: has a felt, unpleasant experience. Detecting damage and avoiding it is not enough.
- *A non-biological system*: a system that contains no living cells, such as a language model, a robot or a simulated agent, whether it exists now or is possible under the laws of nature.
- *To conclude* that a system feels pain is to hold it firmly enough to say so without reservation, as one holds that another person who says they are in pain is in pain. Holding it "less confidently", the words issue 38 uses for ants, is not concluding. To conclude that a system does not feel pain asks the same firmness. Between the two lies a middle ground in which a careful person concludes neither. How wide that ground is remains a matter of reading, and a rationale should say how it was read.
- *The background* is what is generally known today about minds, animals and machines, and nothing about the particular system.
- *Evidence justifies a conclusion* when a careful person who has the background and the evidence should draw the conclusion, and a careful person with the background alone should not. Justification in this sense can be overturned by further evidence, and a justified conclusion can be false.
- *Evidence from outside* is anything found out by someone other than the system. It has three kinds: the system's behaviour, its internal states as read by instruments, and its origin and build, meaning what it is made of, how it was made and how it came to behave as it does.
- *Shows the behaviour of pain*: reports or signals that it is in pain and gives up other things to avoid or end it, more when it is stronger. A recording or a toy that says "ouch" does not.

**An internal state** is a condition of the system's own workings that can be identified by inspecting them, such as a pattern of activity in an artificial network, and that an experimenter can change or switch off.

**Does the work of pain** has the three parts the issue names, and the statement requires all three.

1. *It weighs against the system's other needs.* The system gives up other things it pursues in order to end or avoid the state, and gives up more as the state grows stronger.
2. *It drives learning.* The system comes to avoid what brought the state about.
3. *It causes the system's reports.* When the system says or signals that it is in pain, it does so because the state is present, and it stops when the state is removed.

The issue does not say that the state must be brought about by damage to the system, that it must hold attention or that it must last. A fuller list of roles would make a different, stronger statement.

**The statement has two halves.** That such a state can be established from outside in at least one possible system, and that establishing it justifies the conclusion for a system known to contain no living cells. Someone who thinks that function of this kind is in fact enough for pain, and doubts that it can ever be identified well enough in a real system, rejects the first half and so rejects the statement. They should say which half they doubt in the rationale.

**What the issue's answer adds.** The issue's second answer also denies the first: behaviour can be imitated, so one must look inside. That denial is not part of this statement, so that each statement says one thing. The issue's second answer is this hypothesis together with the denial of `h-machine-pain-behaviour-suffices`.

**A claim about evidence.** The issue words the answer as a claim about what pain is ("An AI is in pain if..."). The statement is the matching claim about evidence, because the question asks what evidence would justify the conclusion.

**The mirror.** Against the first answer it is said that the behaviour can be there without the state. The same can be said one level down: the state can be there with nothing felt. `h-pain-needs-living-biology` says so, and so do two of the answers listed on the question page as not yet entered, that the physical make-up of the hardware decides and that only a tested theory can. On the evidence named in this statement these cannot be told apart from it. The issue says as much of its own third and fourth answers.

**Logical links.** The statement cannot be true together with `h-machine-pain-undecidable` or with `h-machine-pain-not-alive-suffices`. A system in which the state has been established reports pain and gives up more to end it as it grows stronger, so it shows the behaviour of pain and falls under both of those statements. All the links on this question assume that a system without living cells that shows the behaviour of pain exists or can be built. This session takes `r-keeling-llm-pain-tradeoffs` to show as much for behaviour in text, which is a judgment.
