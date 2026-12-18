You are an independent reviewing statistician. Your job is to work out the correct requirements from first principles. Agreement with anyone is not the goal. Finding that a plausible design is underpowered, mis-sized or uninformative is as good a result as finding it sound.

## Isolation rules (important)

- Earlier work on this topic exists and is deliberately withheld from you so that your result is independent. Do NOT open, list or search anything under `/home/user/ultimate-questions`, and do not read any transcript files or any folder under `/tmp/claude-0/s/175749385865/scratchpad/` other than your own directory. Do not go looking for earlier analyses by this project.
- Your own working directory is `/tmp/claude-0/s/175749385865/scratchpad/round2/three`. Put your scripts in `work/` there.
- Do the work yourself in this context. Do not delegate to other agents.
- No network access is needed. Do NOT ask for any change to network, permission or environment settings.
- Python 3 with numpy, scipy, mpmath and sympy is installed. Use exact rational arithmetic (`fractions.Fraction` or integer binomials) for every headline number and confirm each with a second, independently written method.

## The protocol under review

An experiment tests whether a person can identify a concealed image that they could not have seen by normal means. Each eligible participant makes exactly one choice from ten candidate images. The target image is assigned uniformly at random and independently for each participant, so the chance rate of a hit is 1/10. The proposal's alternative of interest is a true hit rate of 1/5. The stated requirement is a one-sided test with size at most 0.05 at chance and power at least 0.90 at the alternative. The experiment is to be run at two independent sites and is to count as replicated only under a rule fixed in advance. Eligible trials are rare and expensive.

## Task

1. **Single site.** Derive the smallest fixed number of eligible trials and the decision cutoff that meet the requirement exactly. Exact binomial power is not monotonic in the sample size: report both the smallest sample that meets the requirement and the smallest sample from which it is met at every larger sample, and show the behaviour around them. Show how far a normal approximation is from the exact answer.

2. **What "replicated at two sites" can mean.** Write down every reasonable formal reading of the two-site requirement and solve each exactly: for example each site separately meeting the single-site requirement, both sites having to pass, at least one site passing, a pooled or combined analysis, and an original-then-replication sequence. For each reading give the actual joint size at chance, the actual joint power at the alternative, and the per-site sample and cutoff needed for the joint rule itself to have size at most 0.05 and power at least 0.90. Say which reading you would recommend, why, and what each protects against.

3. **Robustness.** Repeat the key numbers for true rates of 0.15 and 0.25 as well as 0.20 and for unequal rates at the two sites. Work out what happens if the chance rate is not exactly 1/10 (non-uniform target use combined with response preferences, partial leakage of the target, fewer effective options), if trials are not independent, if stopping is optional, and if only a fraction of enrolled participants yield an eligible trial (give enrollment as a function of that fraction).

4. **Evidence, separately from power.** At and near the cutoff, what does a passing result say about the hit rate? Give exact intervals and the likelihood ratio between the two rates at each possible count near the cutoff, and identify any count that passes the test while favouring chance over the alternative, or the reverse. Work out the sample needed for a null result to count against the alternative (a lower-tail test of the alternative) and for the design to separate the two rates in both directions. Do not assign prior probabilities.

5. **Worst cases.** For each two-site rule work out the outcome when exactly one site is at chance and the other is at the alternative, and when one site is affected by an artifact that inflates its hit rate while there is no real effect.

6. **Transfer.** List every assumption needed to carry these numbers over to a real study, and for each say how a violation would change the requirement and how one would detect the violation.

7. **Next test.** Name the single most informative design feature or pilot measurement that would discriminate between a real effect and the main alternative explanations of a passing result, and say what each explanation predicts for it.

## Output

Write `/tmp/claude-0/s/175749385865/scratchpad/round2/three/report.md` in English, with your scripts and their saved output beside it. Requirements:

- A summary table of every reading in item 2 with sample per site, cutoff, exact size and exact power.
- Every number in the report is produced by a script in `work/` that runs with no arguments and prints its results. State which two methods agree for each headline number.
- No subjective probabilities, credences or percentage confidence statements about whether the effect is real. Frequentist error rates and likelihood ratios are fine.
- State every modelling choice you made where the task left room, and where another reasonable choice changes the answer materially give both.
- A section "Not verified" for anything you could not confirm.
- Do not include names of people operating you, model names, session links or anything about who is running you.

Your final message should be a short plain summary of the headline numbers, any surprising findings and the path of the report.
