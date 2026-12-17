---
id: c-life-carbon-fraction
kind: computed
question: q-cosmos-life
statement: The carbon in all life on Earth is about 4 parts in 10^39 of the ordinary matter in the observable universe.
calc:
  script: calc/cosmic_fractions.py
  key: life_carbon_fraction
  value: 3.7e-39
  rel_tol: 0.05
depends_on:
- r-planck-baryon-density
- r-biomass-carbon
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
checks: []
---

Counts carbon mass, not wet biomass and only life on Earth because it is the only life known. The radius of the observable universe, 46.5 billion light years, is an input taken from the standard cosmological model.
