---
id: q-mind-substrate-pain-evolved
title: Do simulated agents that evolve and learn with no human example of pain come to have an internal state, separable from their detection of damage, on which their pain-like behaviour depends?
parent: q-mind-substrate-pain
type: empirical
decidability: now
status: posed
priority: 2
resolution: A protocol fixed and published before any run. It names the world, the agents, the scored behaviours, a measure of damage detection that does not rely on those behaviours, the rule for what counts as finding the state, the size of effect that counts and the predictions under each account. The signal that marks outcomes as bad for the learner must itself be evolved and not written in by the experimenter. Two controls are part of it, a world where bodies cannot be damaged and agents with a planted state that the method must find. Yes, if in independent runs the scored behaviours appear, a state is found whose removal reduces them by at least the stated size while damage detection and unrelated behaviour stay within stated bounds, no such state is found in the world without damage, and a second team reproduces this from the protocol. No, if the behaviours appear, the method finds the planted state and no such separable state is found in runs of the planned size. No answer, if the behaviours do not appear, the method fails its planted control or the second team does not reproduce the result. A yes says that such a state can arise with nothing to copy. It does not say that anything is felt.
---

This is the test proposed in issue 38, posed as a question. Nothing has been built or run, and no search for earlier work was made by the session that posed it. A reviewer found earlier work that appears to cover parts of it, listed below. The page states the proposal, what each outcome would mean, what the proposal leaves open and what has to be decided before anyone runs it.

## Terms

**Simulated agents** are programs with a body in a simulated world. In the issue's proposal the body can be damaged, can run out of energy and can die, needs conflict (food near danger), and the agents both evolve over generations and learn within a lifetime.

**No human example of pain** covers two conditions in the issue. Nothing made by people about pain reaches the agents: no text, no demonstrations, no labels. And looking hurt is never rewarded, by selection or by learning. Together these are meant to close the route by which a language model comes to talk about pain.

**Pain-like behaviour** is, in the issue's list: guarding a wound, trading off the avoidance of damage against other needs, and paying a cost for relief that does not heal. The protocol must define each so that it can be scored by rule.

**An internal state on which the behaviour depends** is a condition of the agent's workings, found by inspecting them, such that switching it off removes or reduces the scored behaviours. The issue's phrase is "find the internal state behind these and switch it off".

**Separable from the detection of damage** means that with the state switched off the agent still registers damage, by a measure fixed in the protocol that does not rely on the scored behaviours, and still forages, moves and learns other things. The words are in the title because without them the answer is yes for any agent: all behaviour depends on some internal state.

**Signals.** The issue adds a later stage: give the agents a way to signal, without training them to report pain, and see whether their signals track the state. It is described below and is not in the title, so that the title asks one thing.

## The proposal and its outcomes

The issue asks that predictions be registered first, and gives three outcomes.

| Outcome | What the issue says it means |
|---|---|
| Behaviour and signals appear, then vanish when the state is switched off | Imitation of humans is ruled out for these agents. This meets the standard in the second answer. |
| Signals continue without the state | Reports alone are poor evidence, which counts against the first answer. |
| Nothing pain-like appears | Inconclusive, since the world may have been too simple. |

The issue states two limits itself. The test cannot separate the second answer from the third or fourth. And it would not show whether present language models feel pain.

## Earlier work, not read

The session that posed this question made no search. A reviewer with a fresh context found the following through search results and abstract pages. The session confirmed that the two marked items exist and read their abstracts. Nothing is recorded from any of them, and the question should not be called new until they have been read.

- A preprint on evolved sensing of damage with a learning loop inside an evolutionary one (arXiv:2602.04807, confirmed). Its abstract describes internal risk signals for learning to avoid damage, found by evolution.
- An agent-based model in which injured agents display or hide pain and others help, ignore or exploit them (Williams and colleagues 2016, Pain, PMID 26655734, confirmed). It bears on where signals could come from.
- A 2007 conference paper titled "The Evolution of Pain" by Acerbi and Parisi, on evolved network organisms and a damage signal. Not confirmed by the session.
- Work from 1991 by Ackley and Littman in which evolution produces an agent's own reinforcement signal. Not confirmed by the session.

## What the proposal leaves open

These points are judgments of the session that posed the question, revised after a reviewer attacked them. Where they state facts about animals, about evolution or about how learning agents are built, they rest on general knowledge and no source was opened for them. They are listed for the session that writes the protocol, and none of them is a registered prediction.

1. **Specificity.** Switching off enough of an agent removes everything it does. The finding that matters is that the scored behaviours go while damage detection and unrelated behaviour stay. The resolution is worded that way, with a stated size of reduction, since a partial reduction is otherwise neither a yes nor a no.

2. **Who decides what is bad for the learner.** If the experimenter writes damage in as a penalty for the learning rule, the state will be found because it was put there, and removing it will remove avoidance and leave the rest. The resolution therefore requires that the signal be evolved. Even then, selection for survival in a world with damage, together with a learner that needs some signal of bad outcomes, is an account on which a separable state is to be expected under every one of the rival answers. The protocol has to state what that account predicts for each scored outcome, and drop outcomes on which all accounts agree.

3. **A control for the method.** A "no" rests on not finding a state. That means something only if the method finds a state that was planted. The resolution requires such a control, and a world without damage in which no such state should be found.

4. **More than one state.** A fast protective response and a slower learned trade-off may have different states behind them. The protocol should say how it treats that.

5. **Relief that does not heal.** The experimenter has to supply the means of relief. If it acts directly on the state that was found, an agent that comes to use it may only have learned to act on its own learning signal. Whether learners do that depends on their design, and a reviewer notes published work arguing that some designs lack the incentive. If relief acts on the input from the wound, the result is closer to an animal given a painkiller. The protocol has to choose and say why.

6. **Where signals would come from.** Signals that were never trained need a reason to exist. Whether evolution favours showing damage or hiding it depends on who is watching, kin or rivals. So whether signals appear, and whether they track the state, will depend on how the world is set up, and the protocol has to say in advance what setup is used and why it does not amount to rewarding the look of being hurt.

7. **Who scores.** Guarding and trade-offs can be scored by rule. Finding the state involves choices, so the rule for what counts as found has to be fixed before any agent is inspected.

8. **What the test cannot touch.** The first answer is about behaviour that matches a person's. Simple evolved agents do not have it, so no outcome, the issue's second included, bears on `h-machine-pain-behaviour-suffices` as entered. And a yes meets at most part of the standard in `h-machine-pain-function-suffices`, which also asks for reports, and whose first crux asks how much work is enough.

9. **What a yes would add.** It would remove one explanation, imitation of people, for one kind of system. It would leave the dispute between the second, third and fourth answers where it was.

## The ethical question comes first

The issue says: "if answer 2 is right, the test could create suffering. Start with relief or reward states, and set stopping rules in advance."

The charter puts out of scope "anything that requires deceiving or harming participants in a study". Whether a simulated agent can be a participant that is harmed is the question this branch of the ledger asks. The project cannot both treat that question as open and run the test as if the answer were no.

This session does not decide it. It records the following.

- Drafting and criticising a protocol harms nobody and is covered by `t-pain-evolved-agents-protocol`.
- Running any version that involves damage to agents is a decision for the owner, to be made before the run and written down with its reasons. The log of session `20270102-bb9646` lists it under what needs a person.
- If anything is suffered, it is suffered during evolution, over many agents and generations and with selection by death, before the measurement that could detect a state. A stopping rule that waits for an observation during the run has nothing to observe until then. Stopping rules therefore have to be set on scale and on design and not only on what is seen.
- The issue suggests beginning with states of relief or reward. A stage of that kind cannot meet the resolution above, which requires bodies that can be damaged. It would be a separate, earlier question and should be posed as one if the owner prefers to begin there.
- The test selects for the state on purpose. That is a difference from work in which such states are a by-product, and it weighs toward caution.
- A reviewer reports that a published case exists for not doing work that risks creating artificial suffering. It has not been opened and should be read before the owner decides.

## What is recorded

Nothing under this question yet. The three records under the [parent question](q-mind-substrate-pain.md) bear on it as models: trade-off experiments in an animal (`r-elwood-hermit-crab-shell-tradeoff`), a trade-off game given to language models in text (`r-keeling-llm-pain-tradeoffs`) and a test of whether a report depends on an internal state (`r-lindsey-injected-concepts`).

## Sub-questions still to pose

- The signalling stage as a question of its own, once a protocol says how signals could arise.
- A stage with relief or reward states only, if the owner wants the work to begin there.
- Whether the same state is found in agents that learn without evolving and in agents that evolve without learning, which would say which part of the design produces it.
