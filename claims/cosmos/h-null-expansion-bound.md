---
id: h-null-expansion-bound
kind: hypothesis
question: q-cosmos-origin
statement: In our classical region, for every past null ray from the chosen observation event and all positive integers n and k, if the ray reaches affine length n and its normalized mean expansion to that length is at least 1/k, then n ≤ k.
evidence:
- item: r-bgv-affine-bound
  direction: for
  note: The normalized null inequality implies the stated bound wherever the construction applies.
- item: r-lesnefsky-averages
  direction: context
  note: An interval must be specified before applying a bound.
cruxes:
- A worked ray violating n ≤ k under the specified normalization.
- A derivation verifying that the required reference observers exist across every relevant segment in a tested model.
created:
  session: 20261217-6fe917
  by: founder
  date: 2026-12-17
checks: []
---

Use the classical spacetime description of our region, following null geodesics backward from a fixed present observation event. Fix the freely falling reference observers and the BGV normalization at that event. Keep that choice throughout and use one fixed unit of affine length. The mean is the integrated expansion rate along that ray divided by the length from the earlier point to the endpoint. A region ends when the description ceases to apply. Do not truncate a ray at the edge of available data.

For integer length n, the [normalized inequality](r-bgv-affine-bound.md) would give n × mean ≤ 1. If the mean is at least 1/k, this entails n/k ≤ 1. The hypothesis takes this consequence as a premise about our description. Applicability of a common reference family along the paths needs separate justification. If the reference prescription is undefined, defer assessment. No mean at length zero is used.
