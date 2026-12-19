"""Do fMRI and EEG flag the same people in Bodien et al., and what does the pooled rate mix?"""

import json
from math import comb

# r-bodien-paired-techniques, Table S11: participants tested with both techniques, as
# (neither positive, EEG only positive, fMRI only positive, both positive).
PAIRED = {"no_response": (43, 10, 21, 5), "response": (18, 9, 10, 6)}
# r-bodien-paired-techniques, Table S10: (positive, tested) for each technique.
PER_TECHNIQUE = {
    "no_response": {"fmri": (37, 140), "eeg": (28, 180)},
    "response": {"fmri": (26, 75), "eeg": (23, 80)},
}
# r-bodien-single-technique-counts, main Tables 2 and 3: (positive, tested) for
# participants given one technique only.
SINGLE = {
    "no_response": {"fmri": (11, 61), "eeg": (13, 101)},
    "response": {"fmri": (10, 32), "eeg": (8, 37)},
}
# r-bodien-command-following: (positive on either technique, group size).
ANY = {"no_response": (60, 241), "response": (43, 112)}
# r-bodien-site-rates, Table S7: (positive, participants without a bedside response)
# and Figure S1: full sample. Order: Weill Cornell, Columbia, Massachusetts General,
# Cambridge, Liege, Paris.
SITES = [(10, 22, 49), (6, 39, 39), (5, 15, 27), (26, 70, 100), (12, 52, 84), (1, 43, 54)]
ONE_EEG_TASK = (1, 5)  # Columbia and Paris: one EEG paradigm, no fMRI entry in Table S3.


def kappa(nn, np_, pn, pp):
    """Cohen's kappa for a two-by-two table."""
    n = nn + np_ + pn + pp
    row, col = pn + pp, np_ + pp
    chance = (row * col + (n - row) * (n - col)) / n**2
    return ((nn + pp) / n - chance) / (1 - chance)


def fisher_two_sided(nn, np_, pn, pp):
    """Exact two-sided p: total probability of tables no more likely than the observed one."""
    n = nn + np_ + pn + pp
    row, col = pn + pp, np_ + pp

    def prob(k):
        return comb(row, k) * comb(n - row, col - k) / comb(n, col)

    observed = prob(pp)
    lo, hi = max(0, row + col - n), min(row, col)
    return sum(prob(k) for k in range(lo, hi + 1) if prob(k) <= observed * (1 + 1e-9))


def group(name):
    nn, np_, pn, pp = PAIRED[name]
    n = nn + np_ + pn + pp
    fmri_pos, eeg_pos = pn + pp, np_ + pp
    single = SINGLE[name]
    single_pos = single["fmri"][0] + single["eeg"][0]
    single_n = single["fmri"][1] + single["eeg"][1]
    # The three tables must describe the same people.
    consistent = (
        single["fmri"][0] + fmri_pos == PER_TECHNIQUE[name]["fmri"][0]
        and single["fmri"][1] + n == PER_TECHNIQUE[name]["fmri"][1]
        and single["eeg"][0] + eeg_pos == PER_TECHNIQUE[name]["eeg"][0]
        and single["eeg"][1] + n == PER_TECHNIQUE[name]["eeg"][1]
        and single_pos + np_ + pn + pp == ANY[name][0]
        and single_n + n == ANY[name][1]
    )
    return {
        f"tables_consistent_{name}": int(consistent),
        f"both_tested_{name}": n,
        f"both_positive_{name}": pp,
        f"expected_both_positive_{name}": fmri_pos * eeg_pos / n,
        f"one_positive_one_negative_{name}": np_ + pn,
        f"one_technique_only_positive_{name}": single_pos,
        f"odds_ratio_{name}": pp * nn / (np_ * pn),
        f"kappa_{name}": kappa(nn, np_, pn, pp),
        f"paired_fisher_p_{name}": fisher_two_sided(nn, np_, pn, pp),
        f"eeg_positive_all_{name}": single["eeg"][0] + eeg_pos,
        f"rate_one_technique_{name}": single_pos / single_n,
        f"rate_two_techniques_{name}": (np_ + pn + pp) / n,
        f"rate_two_if_unrelated_{name}": 1 - (1 - fmri_pos / n) * (1 - eeg_pos / n),
        f"fmri_rate_alone_{name}": single["fmri"][0] / single["fmri"][1],
        f"fmri_rate_with_eeg_{name}": fmri_pos / n,
        f"eeg_rate_alone_{name}": single["eeg"][0] / single["eeg"][1],
        f"eeg_rate_with_fmri_{name}": eeg_pos / n,
    }


if __name__ == "__main__":
    out = {}
    for name in PAIRED:
        out.update(group(name))
    out["kappa_pooled"] = kappa(*(a + b for a, b in zip(*PAIRED.values())))

    # Each technique: people without a bedside response against people with one.
    for tech in ("fmri", "eeg"):
        no_pos, no_n = PER_TECHNIQUE["no_response"][tech]
        yes_pos, yes_n = PER_TECHNIQUE["response"][tech]
        out[f"{tech}_rate_no_response"] = no_pos / no_n
        out[f"{tech}_rate_response"] = yes_pos / yes_n
        out[f"{tech}_groups_fisher_p"] = fisher_two_sided(no_n - no_pos, yes_n - yes_pos, no_pos, yes_pos)

    # Sites.
    out["site_positive_sum"] = sum(s[0] for s in SITES)
    out["site_no_response_sum"] = sum(s[1] for s in SITES)
    out["site_full_sample_sum"] = sum(s[2] for s in SITES)
    eeg_sites = [SITES[i] for i in ONE_EEG_TASK]
    other = [s for i, s in enumerate(SITES) if i not in ONE_EEG_TASK]
    out["rate_sites_one_eeg_task"] = sum(s[0] for s in eeg_sites) / sum(s[1] for s in eeg_sites)
    out["rate_sites_other"] = sum(s[0] for s in other) / sum(s[1] for s in other)
    # People with a bedside response at each kind of site. Their positives by site are
    # not published, so the four-site rate is bounded by giving the two EEG sites
    # all or none of their possible positives.
    resp_eeg_sites = sum(s[2] - s[1] for s in eeg_sites)
    resp_other = sum(s[2] - s[1] for s in other)
    resp_pos = ANY["response"][0]
    low = (resp_pos - min(resp_pos, resp_eeg_sites)) / resp_other
    high = min(resp_pos, resp_other) / resp_other
    pooled = ANY["response"][0] / ANY["response"][1] - ANY["no_response"][0] / ANY["no_response"][1]
    out["response_group_at_one_eeg_task_sites"] = resp_eeg_sites
    out["share_no_response_at_one_eeg_task_sites"] = sum(s[1] for s in eeg_sites) / ANY["no_response"][1]
    out["share_response_at_one_eeg_task_sites"] = resp_eeg_sites / ANY["response"][1]
    out["group_difference_pooled"] = pooled
    out["group_difference_other_sites_low"] = low - out["rate_sites_other"]
    out["group_difference_other_sites_high"] = high - out["rate_sites_other"]
    print(json.dumps({key: round(value, 6) for key, value in out.items()}))
