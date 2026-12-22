"""The fine-tuning argument as an explicit Bayes model over the four answers to q-cosmos-laws.

Evidence E: the constants permit life. Four answers: multiverse with selection (M),
design (D), necessity (N) and brute fact (B). The model needs four priors and four
likelihoods P(E | answer). Nothing here is anyone's estimate. The priors are set equal
as a convention and the likelihoods run over a labelled grid, so every output is
conditional: given these inputs, the posterior is this. To use assessed values, replace
PRIORS and the grids and record the change as a revision of the computed claims.

Standard library only. No arguments, files, clock or randomness. Prints one JSON object.
"""
import json
from math import log, log10

ANSWERS = ("multiverse", "design", "necessity", "brute")

# Convention, not a credence: equal weight on the four answers (h-laws-*).
PRIORS = {"multiverse": 0.25, "design": 0.25, "necessity": 0.25, "brute": 0.25}

# f = P(E | brute fact) (h-permit-given-brute): the share of the range of constants that
# permits life under whatever measure "no explanation" is taken to carry. Barnes writes it
# as window over range (r-barnes-tuned-likelihood). Three values are the ledger's own
# areas for one stellar window traced from r-adams-stellar-window: c-stellar-inner-window,
# c-stellar-window and c-stellar-linear-window. The other two are fill-ins, not measurements.
F_GRID = (("log axes, inner range", 0.382265),
          ("log axes, full range", 0.195917),
          ("fill-in", 1.0e-3),
          ("linear axes, full range", 2.37806e-14),
          ("fill-in", 1.0e-60))
LEDGER_F = (0.382265, 0.195917, 2.37806e-14)

# d = P(E | design) (h-permit-given-design). 0.5 is the value r-landsman-design-bound
# reports Swinburne as sometimes using. "same as brute" is the reading on which nothing
# is known about what a designer would choose.
D_GRID = (("certain", 1.0), ("even", 0.5), ("one aim in a hundred", 0.01), ("same as brute", None))

# m = P(E | multiverse with selection) (h-permit-given-multiverse). "some universe" is the
# limit of many regions, where observers are certain to exist somewhere and to see
# permitting constants (r-barnes-multiverse-likelihood). "this universe" is the reading on
# which other regions do not raise the chance for ours (r-landsman-this-universe).
M_GRID = (("some universe", 1.0), ("this universe", None))

# q = P(E | necessity) (h-permit-given-necessity). "fixed to permit" takes the deeper theory
# to fix the observed, permitting values. "open" is the reading on which it is as open
# what a parameter-free theory fixes as it is under brute fact (r-barnes-tuned-likelihood).
Q_GRID = (("fixed to permit", 1.0), ("open", None))


def posterior(priors, likes):
    """Bayes' theorem over a partition. Returns the posteriors and P(E)."""
    joint = {a: priors[a] * likes[a] for a in ANSWERS}
    total = sum(joint.values())
    return {a: joint[a] / total for a in ANSWERS}, total


def cell(f, d, m, q):
    likes = {"multiverse": f if m is None else m, "design": f if d is None else d,
             "necessity": f if q is None else q, "brute": f}
    post, p_e = posterior(PRIORS, likes)
    return likes, post, p_e


def prior_needed(likes, who):
    """Prior on `who` at which its posterior is one half when the other three share the rest equally."""
    rest = sum(likes[a] for a in ANSWERS if a != who)
    return rest / (3.0 * likes[who] + rest)


def regions_for_half(f):
    """Independent regions needed before at least one permits life with probability one half."""
    return log(2.0) / -log(1.0 - f) if f > 1e-12 else log(2.0) / f


rows, counts = [], {"cells": 0, "design_above_half": 0, "multiverse_above_half": 0,
                    "necessity_above_half": 0, "brute_above_half": 0, "none_above_half": 0,
                    "brute_gains": 0, "posterior_equals_prior": 0}
design_max_some = 0.0
min_life_over_design_prior = None
for f_name, f in F_GRID:
    for d_name, d in D_GRID:
        for m_name, m in M_GRID:
            for q_name, q in Q_GRID:
                likes, post, p_e = cell(f, d, m, q)
                counts["cells"] += 1
                above = [a for a in ANSWERS if post[a] > 0.5 + 1e-12]
                if above:
                    counts[above[0] + "_above_half"] += 1
                else:
                    counts["none_above_half"] += 1
                if post["brute"] > PRIORS["brute"] + 1e-12:
                    counts["brute_gains"] += 1
                if all(abs(post[a] - PRIORS[a]) < 1e-12 for a in ANSWERS):
                    counts["posterior_equals_prior"] += 1
                if m == 1.0:
                    design_max_some = max(design_max_some, post["design"])
                if likes["design"] >= 0.5:
                    ratio = p_e / PRIORS["design"]
                    if min_life_over_design_prior is None or ratio < min_life_over_design_prior:
                        min_life_over_design_prior = ratio
                rows.append({"f": f, "f_label": f_name, "d": d_name, "m": m_name, "q": q_name,
                             "posterior": {a: round(post[a], 6) for a in ANSWERS},
                             "prior_needed_design": round(prior_needed(likes, "design"), 6),
                             "prior_needed_multiverse": round(prior_needed(likes, "multiverse"), 6)})


def design_at(f, d=1.0, m=1.0, q=None):
    return cell(f, d, m, q)[1]["design"]


f_small, f_large, f_lin = 1.0e-60, 0.382265, 2.37806e-14
out = {
    "cells": counts["cells"],
    "cells_design_above_half": counts["design_above_half"],
    "cells_multiverse_above_half": counts["multiverse_above_half"],
    "cells_necessity_above_half": counts["necessity_above_half"],
    "cells_brute_above_half": counts["brute_above_half"],
    "cells_none_above_half": counts["none_above_half"],
    "cells_brute_gains": counts["brute_gains"],
    "cells_posterior_equals_prior": counts["posterior_equals_prior"],
    # how far design's posterior moves when one input changes and the rest stay at
    # d certain, m some universe, q open
    "design_swing_size_of_window": round(design_at(f_small) - design_at(f_large), 6),
    "design_swing_window_below_one_in_thousand": round(design_at(f_small) - design_at(1.0e-3), 6),
    "design_swing_multiverse_reading": round(design_at(f_lin, m=None) - design_at(f_lin), 6),
    "design_swing_necessity_reading": round(design_at(f_lin) - design_at(f_lin, q=1.0), 6),
    "design_swing_designer_aim": round(design_at(f_lin) - design_at(f_lin, d=0.01), 6),
    "design_max_with_some_universe": round(design_max_some, 6),
    "multiverse_max_with_design_certain": round(max(
        cell(f, 1.0, m, q)[1]["multiverse"] for _, f in F_GRID for _, m in M_GRID for _, q in Q_GRID), 6),
    # Bayes factor of design at d = 1 against brute fact, for the one stellar window
    "bayes_factor_design_brute_min": round(1.0 / max(LEDGER_F), 4),
    "bayes_factor_design_brute_max": float("%.5g" % (1.0 / min(LEDGER_F))),
    "bayes_factor_span_orders": round(log10(max(LEDGER_F) / min(LEDGER_F)), 4),
    # r-landsman-design-bound: with d at least one half, P(E) is at least half the prior of design
    "min_life_prior_over_design_prior": round(min_life_over_design_prior, 6),
    "regions_for_half": {name + " " + ("%.6g" % f): float("%.4g" % regions_for_half(f)) for name, f in F_GRID},
    "rows": rows,
}
print(json.dumps(out, sort_keys=True))
