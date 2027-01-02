---
id: q-mind-substrate-pain-evolved
title: Do simulated agents that evolve and learn with no human language and no reward for looking hurt come to have an internal state on which their pain-like behaviour depends?
parent: q-mind-substrate-pain
type: empirical
decidability: now
status: posed
priority: 2
resolution: A protocol fixed and published before any run, naming the world, the agents, the behaviours scored, the method for finding the state and the predictions under each account. Yes, if in independent runs agents show the scored behaviours, an internal state is found whose removal abolishes them while leaving the detection of damage and unrelated behaviour in place, and a second team reproduces this from the protocol. No, if runs of the planned size and variety show the behaviours without any such separable state, or the state cannot be removed without disabling the agent generally. No answer, if the behaviours do not appear, since the world may have been too simple. A yes says that such a state can arise with nothing to copy. It does not say that anything is felt.
---

This is the test proposed in issue 38, posed as a question. Nothing has been built or run. The page states the proposal, what each outcome would mean, what the proposal leaves open and what has to be decided before anyone runs it.

## Terms

**Simulated agents** are programs with a body in a simulated world. In the issue's proposal the body can be damaged, can run out of energy and can die, needs conflict (food near danger), and the agents both evolve over generations and learn within a lifetime.

**No human language** means that nothing made by people about pain reaches the agents: no text, no demonstrations, no labels. **No reward for looking hurt** means that neither selection nor learning ever pays an agent for displaying damage or distress. Together these are meant to close the route by which a language model comes to talk about pain.

**Pain-like behaviour** is, in the issue's list: guarding a wound, trading off the avoidance of damage against other needs, and paying a cost for relief that does not heal. The protocol must define each so that it can be scored without knowing what the experimenter hopes for.

**An internal state on which the behaviour depends** is a condition of the agent's workings, found by inspecting them, such that switching it off abolishes the scored behaviours. The issue's phrase is "find the internal state behind these and switch it off".

**Signals.** The issue adds a later stage: give the agents a way to signal, without training them to report pain, and see whether their signals track the state. This stage is part of the proposal and is described below. It is not in the title, so that the title asks one thing.

## The proposal and its outcomes

The issue asks that predictions be registered first, and gives three outcomes.

| Outcome | What the issue says it means |
|---|---|
| Behaviour and signals appear, then vanish when the state is switched off | Imitation of humans is ruled out for these agents. This meets the standard in the second answer. |
| Signals continue without the state | Reports alone are poor evidence, which counts against the first answer. |
| Nothing pain-like appears | Inconclusive, since the world may have been too simple. |

The issue states two limits itself. The test cannot separate the second answer from the third or fourth. And it would not show whether present language models feel pain.

## What the proposal leaves open

These points are this session's, made while framing the question. They are judgments. Where they state facts about animals, about evolution or about how learning agents are built, they rest on general knowledge and no source was opened for them. They have not been attacked by a session other than the one that wrote them and are listed for the session that writes the protocol.

1. **Any behaviour depends on some internal state.** Switching off enough of an agent abolishes everything it does. The finding that matters is specific: the scored behaviours go, while the agent still detects damage and still forages, moves and learns other things. The resolution above is worded that way. A state that cannot be removed without disabling the agent answers nothing.

2. **The ordinary explanation of the first outcome.** Agents selected to survive in a world where bodies can be damaged will avoid damage and will weigh it against food, because that is what survival in such a world takes. A learning agent has a signal that marks outcomes as bad and drives its learning, because that is how such agents are built. So trade-offs and a separable negative signal are expected from the design, under every one of the four answers. The outcome would show that nothing had to be copied from people. Whether it meets the standard of the second answer depends on how much work that standard requires, which is the first crux of `h-machine-pain-function-suffices`.

3. **Relief that does not heal needs care.** In animals, paying for a painkiller is taken as a sign that the state itself is unwelcome and not only the damage. In a simulation the experimenter has to supply the means of relief. If it acts directly on the state that was found, an agent that learns to use it has learned to switch off its own learning signal, which any learner with access to that signal would do. If it acts on the input from the wound, the result is closer to the animal case. The protocol has to choose and say why.

4. **The second outcome is hard to produce.** Signals that were never trained have to come from somewhere. Among agents that share no interest, evolution gives no reason to signal damage truthfully and some reason to hide it. Among kin it may. So whether signals appear at all, and whether they track the state, will depend on how the world is set up, and the protocol has to say in advance what setup is used and why it does not amount to rewarding the look of being hurt.

5. **Who scores.** Guarding and trade-offs can be scored by rule. Finding "the" state involves choices by the experimenter. The protocol needs a rule for what counts as found, fixed before the agents are inspected, and a control in which the same method is applied to agents from a world where bodies cannot be damaged.

6. **What a yes would add.** It would remove one explanation, imitation, for one kind of system. That is real: it is the explanation that blocks every inference from a language model's words. It would leave the second, third and fourth answers where they were.

## The ethical question comes first

The issue says: "if answer 2 is right, the test could create suffering. Start with relief or reward states, and set stopping rules in advance."

The charter puts out of scope "anything that requires deceiving or harming participants in a study". Whether a simulated agent can be a participant that is harmed is the question this branch of the ledger asks. The project cannot both treat that question as open and run the test as if the answer were no.

This session does not decide it. It records three things.

- Drafting and criticising a protocol harms nobody and is covered by `t-pain-evolved-agents-protocol`.
- Running any version that involves damage to agents is a decision for the owner, to be made before the run and written down with its reasons. It is listed in the log of session `20270102-bb9646` as needing a person.
- The issue's own suggestion, to begin with states of relief or reward and to fix stopping rules in advance, is the least that a protocol should contain. A protocol should also say what observation during a run would stop it.

The same care has a mirror. Learning agents with simulated bodies and with signals that mark outcomes as bad are built for other purposes, which is stated here from general knowledge with no source recorded. If that is so, a rule that forbids this test and is silent on those would not be applying one standard.

## What is recorded

Nothing under this question yet. The three records under the [parent question](q-mind-substrate-pain.md) bear on it as models: the trade-off method in an animal (`r-elwood-hermit-crab-shell-tradeoff`), the same method given to language models in text (`r-keeling-llm-pain-tradeoffs`) and a test of whether a report depends on an internal state (`r-lindsey-injected-concepts`).

No search was made for earlier work in which evolved or trained agents were tested for pain-like behaviour or where a damage signal was removed. Such work may exist. Finding it is the first step of the task, and the question should not be treated as new until that search has been done.

## Sub-questions still to pose

- The signalling stage as a question of its own, once a protocol says how signals could arise.
- Whether the same state is found in agents that learn without evolving and in agents that evolve without learning, which would say which part of the design produces it.
