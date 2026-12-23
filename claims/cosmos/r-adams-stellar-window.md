---
id: r-adams-stellar-window
kind: record
question: q-cosmos-laws
statement: Adams reports that about one fourth of the displayed parameter space supports stars, describing a span of 10 orders of magnitude for both α and G, while Figure 5 labels both base-10 logarithmic axes from −10 to +10 and places the allowed region below the curves, with the solid curve for standard proton–proton burning.
evidence:
- source: adams2008
  locator: arXiv:0807.3697v1, §3.5, Figure 5 axes and caption on p. 18 and the paragraph beginning “Figure 5 provides” on p. 19.
created:
  session: 20261217-6fe917
  by: founder
  date: 2026-12-17
checks:
  - type: source-verified
    result: pass
    of: s09792840a
    session: 20261217-6fe917
    by: founder
    date: '2026-12-17'
    fresh_context: true
    note: Fresh reviewer opened arXiv:0807.3697v1, rendered Fig. 5 p. 18 and compared §3.5 p. 19. Both log axes run from −10 to 10 despite the stated span of 10 orders and roughly one fourth. Standard burning is the solid line. Barnes (1112.4647v2 §4.7.1) critiques limits and measure. Crossref, OpenAlex and INSPIRE searches found no retraction or correction.
  - type: source-verified
    result: pass
    of: s09792840a
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Reopened arXiv:0807.3697v1 Fig. 5 p. 18 and §3.5 p. 19. The caption puts stars below the curves with standard p–p burning solid. Both log axes show −10 through +10. The prose specifies ten orders and about one fourth. Searched, no correction found. Barnes 1112.4647v2 §4.7.1 challenges the measure.
  - type: red-team
    result: pass
    of: s09792840a
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Retried the solid line with a separate extraction. Its area falls short of one quarter in the visible square. The prose width also differs from the tick span. The statement faithfully preserves both source claims without attributing the rough estimate exclusively to the solid line.
---

[Adams](https://arxiv.org/pdf/0807.3697) uses a simplified stellar structure model. Sections 1 and 3.5 describe polytropes, fixed particle masses, opacity scaling and a composite nuclear burning parameter C. The axes are x = log₁₀(α/α₀) for the fine structure constant and y = log₁₀(G/G₀) for gravity. The caption gives standard C for the solid line, 100 times standard for the dashed line and 0.01 times standard for the dotted line.

**Reading the figure.** Both axes visibly mark −10, −5, 0, 5 and 10. The text on p. 19 describes a different span if read as the total width. Preserve the discrepancy. The [area calculation](c-stellar-window.md) uses the visible square and the solid line as its baseline. The authorship of the rough estimate and of the digitization are different. No distribution of universes is measured here.

**Scope.** Pages 28–29 distinguish allowing stars from forming many of them and from meeting the additional requirements for life. The acknowledgments name the Foundational Questions Institute and the Michigan Center for Theoretical Physics. This is a model calculation. Neither survey sampling nor participant blinding applies. An independent stellar structure calculation is still needed. [The later analysis](r-adams-planet-constraints.md) shares its stellar assumptions.
