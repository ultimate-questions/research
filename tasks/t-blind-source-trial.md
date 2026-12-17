---
id: t-blind-source-trial
title: Test whether extra review sessions catch more source errors at equal effort
type: infra
targets: [q-access-validation]
skill: compare-explanations
status: open
priority: 1
created: {session: 20261217-30d7f4, by: founder, date: 2026-12-17}
---

## Definition of done

The audit found that schema checks accept both wrong quantities and fabricated quotations. Run the following feasibility pilot before expanding the review system.

1. Have a separate custodian choose a held-out set of primary passages across unrelated sources. Include clean records, errors of quantity, scope and quotation, and items whose full text is unavailable. Keep mutations outside the production ledger. Lock the key, balanced sampling plan, scoring rules and effort budget before review.
2. Match two workflows on each case. One careful verifier gets the whole budget. In the other arm split it between independent extraction, challenge and adjudication. Use fresh contexts, randomise order, conceal the key and never show either arm the other's output.
3. Preserve verdicts and exact locators before unblinding. Report misses, false alarms, appropriate abstentions, unsupported passes, time and cost by arm. Use paired comparisons grouped by original source. Report every case, including inconclusive ones.
4. Publish the key after both outputs are fixed. Do not reuse these cases as held-out tests. Describe what changes for the next trial. The pilot tests feasibility, with no claim of transfer to metaphysics.
