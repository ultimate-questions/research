"""How sturdy are the smallest ten-image designs if a site ends with extra trials?"""

import json
from fractions import Fraction

# Design choices from c-target-design and c-target-joint-design. No observed data.
CHANCE = Fraction(1, 10)
EFFECT = Fraction(1, 5)  # h-hidden-target-rate
SIZE = Fraction(1, 20)  # One-sided, per site.
POWER = Fraction(9, 10)
SITES = 2
LAST = 700  # Scan limit. See c-target-stable-design for why this is far enough.


def weights(p):
    """Yield (n, integer weights of 0..n hits, common denominator) for n = 1, 2, ..."""
    a, b = p.numerator, p.denominator
    row, scale = [1], 1
    for n in range(1, LAST + 1):
        row = [(row[i] if i < n else 0) * (b - a) + (row[i - 1] if i else 0) * a
               for i in range(n + 1)]
        scale *= b
        yield n, row, scale


def scan():
    """Per sample size: lowest cutoff with chance tail within SIZE and its power."""
    table = {}
    for (n, null, d0), (_, alt, d1) in zip(weights(CHANCE), weights(EFFECT)):
        tail, k = 0, n + 1
        while k > 0 and Fraction(tail + null[k - 1], d0) <= SIZE:
            k -= 1
            tail += null[k]
        table[n] = (k, Fraction(tail, d0), Fraction(sum(alt[k:]), d1))
    return table


def summary(table, sites):
    """First sample meeting the power goal for all sites together and the later failures."""
    good = [n for n, (_, _, power) in table.items() if power**sites >= POWER]
    first = good[0]
    failing = [n for n in range(first, LAST + 1) if n not in good]
    return first, failing, failing[-1] + 1


def likelihood_ratio(n, k):
    """Probability of exactly k hits at EFFECT divided by the same at CHANCE."""
    return (EFFECT / CHANCE) ** k * ((1 - EFFECT) / (1 - CHANCE)) ** (n - k)


def results():
    table = scan()
    one_first, one_failing, one_stable = summary(table, 1)
    two_first, two_failing, two_stable = summary(table, SITES)
    out = {
        "single_first": one_first, "single_failing_after_first": one_failing,
        "single_stable": one_stable, "single_stable_cutoff": table[one_stable][0],
        "joint_first": two_first, "joint_failing_after_first": two_failing,
        "joint_stable": two_stable, "joint_stable_cutoff": table[two_stable][0],
        "joint_stable_size_per_site": float(table[two_stable][1]),
        "joint_stable_power": float(table[two_stable][2] ** SITES),
        "scan_limit": LAST,
        # Share of trials with a leaked target that yields EFFECT with no other effect.
        "leak_share_matching_effect": float((EFFECT - CHANCE) / (1 - CHANCE)),
    }
    for n in (one_first, two_first, two_stable):
        k = table[n][0]
        out[f"ratio_at_cutoff_{n}"] = float(likelihood_ratio(n, k))
        out[f"observed_rate_at_cutoff_{n}"] = k / n
    return out


if __name__ == "__main__":
    print(json.dumps(results()))
