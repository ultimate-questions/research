---
id: h-sustained-past-expansion
kind: hypothesis
question: q-cosmos-origin
statement: At least one past null ray in our classical region from the chosen observation event reaches a positive integer affine length s and admits one positive integer k such that at every reached integer length n ≥ s its normalized mean expansion is at least 1/k.
evidence:
- item: r-garcia-saenz-floor
  direction: context
  note: A sufficient condition in a continuous setting and a case where pointwise positivity falls short.
- item: r-ellis-static-past
  direction: context
  note: An alternative expansion history to test under the same averaging convention.
- item: r-lesnefsky-averages
  direction: context
  note: The past average must keep the present endpoint fixed.
cruxes:
- A tested history yielding one uniform positive lower bound on one such ray.
- An extension of our region in which every ray continues indefinitely with means tending to zero.
created:
  session: 20261217-6fe917
  by: founder
  date: 2026-12-17
revisions:
  - {session: 20261217-ea1f98, by: founder, date: 2026-12-18, note: Qualified the comparison with a continuous lower bound in the explanatory text. The proposition is unchanged.}
checks: []
---

Use the same event, rays, unit, reference observers and normalization as [the expansion bound](h-null-expansion-bound.md). The lower bound is fixed for the selected ray. Choosing a new k for each longer segment would give a weaker statement. The starting length s must actually occur. On a short ray, even a single qualifying final integer sample can suffice. That sensitivity to sampling makes this a sufficient condition of limited reach.

This assertion concerns the full extent of a classical description, including the part we have yet to observe. On a ray reaching at least one positive integer length, a common positive floor on all positive real lengths implies this sampled condition. Choose k large enough that 1/k lies below the floor. A shorter ray can have a continuous floor and no eligible sample at all. A finite history of measured expansion does not settle the extension. Treat evidence for the bound and for sustained expansion separately.

For example, take the flat expanding patch with a(t) = exp(2t) and endpoint t = 0 in fixed units. Apply the [normalized null parameter](r-bgv-affine-bound.md) to the [exponential example](r-garcia-saenz-floor.md). From time −T the affine length is the integral of exp(2t) from −T to zero, or (1 − exp(−2T))/2. The mean is always two, yet the length never reaches one. Changing units changes which samples exist.
