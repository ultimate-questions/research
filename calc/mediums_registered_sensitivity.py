"""How surprising is 34 of 64 if the true identification rate were 0.65?

Inputs are counts printed in the records. In the clustered case every
reading about one deceased person succeeds or fails together. It illustrates
one split into groups and is not a bound.
"""
import json
from math import comb

HITS, READINGS = 34, 64      # r-tressoldi-registered-report
EARLIER_RATE = 0.65          # r-tressoldi-100-readings
REPEATED, PERSONS = 50, 11   # readings that concern only 11 deceased persons


def pmf(n, p):
    return [comb(n, k) * p**k * (1 - p)**(n - k) for k in range(n + 1)]


def clustered(sizes, p):
    dist = [1.0]
    for s in sizes:
        new = [0.0] * (len(dist) + s)
        for k, q in enumerate(dist):
            new[k] += q * (1 - p)
            new[k + s] += q * p
        dist = new
    return dist


# The sizes of the 11 groups are not reported. Take them as equal as possible
# and let each of the remaining 14 readings concern a different person.
base, extra = divmod(REPEATED, PERSONS)
sizes = [base + 1] * extra + [base] * (PERSONS - extra) + [1] * (READINGS - REPEATED)
assert sum(sizes) == READINGS

print(json.dumps({
    "p_at_most_34_independent": sum(pmf(READINGS, EARLIER_RATE)[:HITS + 1]),
    "p_at_most_34_clustered": sum(clustered(sizes, EARLIER_RATE)[:HITS + 1]),
    "p_at_least_34_chance": sum(pmf(READINGS, 0.5)[HITS:]),
}, sort_keys=True))
