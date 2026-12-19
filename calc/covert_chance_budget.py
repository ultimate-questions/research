"""Chance positives in the pooled covert command-following study.

How many participants without observable command-following would be called
positive by chance alone, as a function of the false-positive rate of one test,
the number of tests a person received and the number of repeated assessments a
best-of rule can choose from. Standard library only. No arguments.

Model: every test is independent and has the same false-positive rate, and a
participant counts as positive when at least one test is positive. Tests on one
person are unlikely to be independent. Positive dependence lowers every chance
count below, so the figures are the upper end for a given rate.
"""
import json

# r-bodien-site-rates (appendix Table S7): participants without observable
# command-following and the number called positive, by site.
# r-bodien-site-paradigms (appendix Table S3): fMRI and EEG paradigms listed per site.
#        site             n   positive  fMRI  EEG
SITES = [
    ("weill_cornell",     22, 10,       4,    2),
    ("columbia",          39,  6,       0,    1),
    ("mass_general",      15,  5,       1,    1),
    ("cambridge",         70, 26,       3,    2),
    ("liege",             52, 12,       2,    4),
    ("paris",             43,  1,       0,    1),
]
MULTI = [s for s in SITES if s[3] + s[4] > 1]   # the four sites with several paradigms

RATES = (0.01, 0.05, 0.08)   # illustrative false-positive rates of one test
ATTEMPTS = (1, 2, 3)         # assessments per paradigm that a best-of rule chooses from


def every_paradigm(site):
    """Each participant received every paradigm listed for the site."""
    return site[3] + site[4]


def one_test(site):
    """Each participant received a single test. The lowest possible exposure."""
    return 1


def expected(sites, rate, attempts, tests):
    return sum(s[1] * (1.0 - (1.0 - rate) ** (tests(s) * attempts)) for s in sites)


def break_even(sites, attempts, tests):
    """Rate of one test at which chance alone gives the observed number of positives."""
    target = sum(s[2] for s in sites)
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if expected(sites, mid, attempts, tests) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


out = {
    "observed_multi": sum(s[2] for s in MULTI),
    "participants_multi": sum(s[1] for s in MULTI),
    "observed_all": sum(s[2] for s in SITES),
    "participants_all": sum(s[1] for s in SITES),
}
for rate in RATES:
    tag = "%02d" % round(rate * 100)
    for k in ATTEMPTS:
        out["chance_multi_every_rate%s_attempts%d" % (tag, k)] = round(expected(MULTI, rate, k, every_paradigm), 4)
        out["chance_multi_one_rate%s_attempts%d" % (tag, k)] = round(expected(MULTI, rate, k, one_test), 4)
    out["chance_all_every_rate%s_attempts1" % tag] = round(expected(SITES, rate, 1, every_paradigm), 4)
    for s in SITES:
        out["chance_%s_every_rate%s_attempts1" % (s[0], tag)] = round(expected([s], rate, 1, every_paradigm), 4)
for k in ATTEMPTS:
    out["break_even_multi_every_attempts%d" % k] = round(break_even(MULTI, k, every_paradigm), 6)
    out["break_even_multi_one_attempts%d" % k] = round(break_even(MULTI, k, one_test), 6)

print(json.dumps(out, sort_keys=True))
