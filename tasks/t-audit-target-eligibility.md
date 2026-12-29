---
id: t-audit-target-eligibility
title: Test whether missing records can bias the two-site hidden-image result
type: red-team
targets: [q-anomalies-nde, h-hidden-target-rate]
skill: red-team
status: open
priority: 2
created: {session: 20261228-e41726, by: sina, date: 2026-12-28}
---

The [comparison of published reports](../docs/replications/20261228-e41726/README.md) found missing links between delivery and response. The prospective [two-site proposal](../claims/anomalies/h-hidden-target-rate.md) requires documented exposure and a locked choice. Does selecting the trials with complete documentation preserve a valid comparison? This task concerns the proposed protocol. The historical extraction belongs to t-compare-target-studies.

## Definition of done

- Start a separate session. Fix the assumptions and a rule for quarantining sites, devices or periods before constructing examples. Use only simulated events.
- Try to produce an apparent excess under ordinary guessing or hide an actual excess. Examine target-dependent display failures combined with response preferences, loss of answer records, repeat arrests and a breach shared by several events. State which attacks violate explicit assumptions and what a reviewer could detect before seeing the answers.
- Use the [counting rules](../docs/replications/20261228-e41726/rules.md) and [examples](../docs/replications/20261228-e41726/examples.py) as starting points. Compare a complete control set with the same set after losses. Report screened, excluded, unresolved and scored counts separately at each site. Test whether inactive displays could reveal the problem.
- Stop when each mechanism has a reproducible example or an explicit assumption that rules it out. Give one audit or reporting change for each remaining ambiguity. Follow the red-team procedure for any formal check of the hypothesis. A documentation gap alone does not establish a clinical result.
