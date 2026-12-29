# What counts as an opportunity?

[Overview](README.md) · [Draft request](request.md)

This is a proposed audit of existing reports and a checklist for reviewing the ledger's [two-site ten-image design](../../../claims/anomalies/h-hidden-target-rate.md). It cannot retroactively impose that protocol on a different experiment. Original outcomes stay under the scoring rules of the study that produced them.

## Start with the question

| Question | What a reviewer needs |
| --- | --- |
| Was a preplaced target identified at interview? | A specific arrest, a working concealed stimulus available during that event, an interview linked to it, and the response checked against that stimulus. Distinguish free reports, compelled guesses and recognition. |
| Does it meet the [posted forecast](../../../forecasts/fc-hidden-target-hit-2035.md)? | Apply its published criteria, including a prospective peer-reviewed report, a concealed visual target, staff masking and recording before unblinding. A fruit guess or a correct colour alone cannot establish identification of a hidden image. No forecast is resolved here. |
| Was there evidence of perception without ordinary sensory input? | The [question](../../../questions/q-anomalies-nde.md) calls for a prespecified excess over chance with exposure records, leakage controls and independent replication. A single correct answer can occur by guessing. |
| Can outcomes be compared to the specific two-site benchmark? | Verify the full ten-image protocol and both sites independently. Other choice sets, free descriptions and audible tests have different scoring models. |

## Review before opening the key

1. **Fix the unit.** Specify inclusion, the two sites and the index event for each person before viewing answers. Retain a flow count for repeated events, deaths, refusals, inability to respond and incomplete interviews. Selecting only people who report striking experiences changes the population.
2. **Prove delivery and timing.** Match the event interval to actual display output, including failures, device clock uncertainty and bed occupancy. Installation, device attendance and power-on are distinct from display output. With unsynchronised clocks and ambiguous overlap, mark timing unresolved. Score audio separately, using actual playback.
3. **Check concealment and selection.** Document the independent uniform draw, screen orientation, reflection checks, staff access controls, absence of hints or feedback and sham or inactive-display controls. Document how a leak could affect more than one event. Quarantine the entire affected comparison if those boundaries cannot be established.
4. **Lock the response.** Retain the administered question, options and order, interviewer and scorer masking, and the first completed independently shuffled ten-image choice recorded before the key was opened. Record any earlier spontaneous report separately. Map the displayed and chosen options to the same image IDs.
5. **Report both the yield and the conditional result.** Show, by site, the number screened, verified active, interviewed, eligible and scored. Publish the reasons for loss between steps. Among eligible responses count exact matches and non-matches. Do not produce a hit rate from an empty denominator. Report unresolved cases separately and test sensitivity to differential missingness before interpreting an observed rate.

A correct answer from a control with a blank screen is useful for detecting leakage or response bias. It is outside the active-display numerator. A wrong answer in the same control is outside the active-display denominator too. Apply both rules even when the result cuts against the preferred account.

## Check the classification

[Examples](examples.py) exercise the proposal on synthetic events. They take an adjudicated index flag and protocol checks as inputs. They cannot authenticate logs, choose index events, test masking, establish site independence or diagnose a site-wide leak. Preserve all failure reasons in an audit even though the examples return only the first applicable label.

| Invented situation | Label | Counts in the ten-image rate? |
| --- | --- | --- |
| First locked choice matches the target and all controls pass | Hit | Yes |
| Same conditions, different image | Miss | Yes |
| Active display, no completed choice | No response | No |
| Display switched on only after CPR, correct guess | No display | No |
| Device attached, timing uncertain | Unresolved | No |
| Staff could see the key or the choice followed feedback | Invalid | No. Audit the affected site and period. |
| Completed choice with a missing target key | Unscorable | No |
| Correct guess during a later induction after a missed index response | Repeat | No |
| Auditory task or an account outside an arrest | Outside protocol | No |

Run from the repository root with `python3 docs/replications/20261228-e41726/examples.py`. No patient data are used.
