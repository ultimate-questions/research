#!/usr/bin/env python3
"""
Illustration from first principles (NOT a measurement of any published method):
what happens to the false-positive rate of a trial-counting binomial test when
trials inside a block share a common offset (drifting artefact or arousal) and
there is NO difference between the two instructed conditions.

Design copied in outline from the description of the Cruse 2011 task in
Goldfine 2013 (PMC3641526) and Peterson 2015 (PMC4375779): blocks of 15 trials,
two conditions in alternating blocks, classifier tested on one held-out pair of
neighbouring blocks at a time, accuracy tested against Binomial(n_trials, 0.5).

Assumed, not taken from any source: Gaussian features, 20 features, a
nearest-class-mean linear classifier, and the sizes of the block offset.
block_sd = 0 is the case where the binomial assumption holds.

Run:  python3 -I block_dependence_sim.py > block_dependence_sim_output.txt
"""
import itertools
import numpy as np
from scipy.stats import binom

rng = np.random.default_rng(20261219)
N_FEAT, TRIALS = 20, 15


def accuracy(X, labels):
    """X: blocks x trials x features; labels: +1/-1 per block; pairs are (0,1),(2,3),...
    Leave-one-pair-out nearest-class-mean classification; returns number of correct test trials."""
    nb = X.shape[0]
    bm = X.mean(axis=1)                      # block means
    correct = 0
    for j in range(0, nb, 2):
        train = [b for b in range(nb) if b not in (j, j + 1)]
        lab = labels[train]
        mu_p = bm[train][lab > 0].mean(axis=0)
        mu_n = bm[train][lab < 0].mean(axis=0)
        w = mu_p - mu_n
        c = (mu_p + mu_n) / 2 @ w
        for b in (j, j + 1):
            score = X[b] @ w - c
            correct += int(np.sum(np.sign(score) == labels[b]))
    return correct


def one_dataset(n_pairs, block_sd):
    nb = 2 * n_pairs
    offsets = rng.normal(0, block_sd, size=(nb, 1, N_FEAT)) if block_sd > 0 else 0.0
    X = rng.normal(0, 1, size=(nb, TRIALS, N_FEAT)) + offsets
    # within each pair the order of the two conditions is random, as in a pseudo-randomised block design
    labels = np.concatenate([rng.permutation([1, -1]) for _ in range(n_pairs)])
    return X, labels


def run(n_pairs, block_sd, n_sim, do_perm):
    n_trials = 2 * n_pairs * TRIALS
    crit = int(binom.isf(0.05, n_trials, 0.5)) + 1          # smallest count with one-sided p <= 0.05
    assert binom.sf(crit - 1, n_trials, 0.5) <= 0.05
    fp_binom = fp_perm = 0
    accs = []
    flips = list(itertools.product([1, -1], repeat=n_pairs))
    for _ in range(n_sim):
        X, labels = one_dataset(n_pairs, block_sd)
        k = accuracy(X, labels)
        accs.append(k / n_trials)
        fp_binom += (k >= crit)
        if do_perm:
            # exact block-level permutation: swap the two condition labels inside each pair
            null = []
            for f in flips:
                lab = labels * np.repeat(f, 2)
                null.append(accuracy(X, lab))
            p = np.mean(np.array(null) >= k)
            fp_perm += (p <= 0.05)
    accs = np.array(accs)
    return fp_binom / n_sim, (fp_perm / n_sim if do_perm else float('nan')), accs.std(), np.sqrt(0.25 / n_trials), crit / n_trials


print("No true difference between conditions in any run below.")
print("block_sd = SD of the offset shared by all trials of a block, in units of the trial-level SD.")
print("'binomial FPR' = share of null datasets called positive by the one-sided binomial test at 0.05.")
print("'block-perm FPR' = same for an exact permutation test that swaps labels of whole blocks.")
print()
print(f"{'pairs':>5} {'trials':>6} {'block_sd':>8} | {'binomial FPR':>12} {'block-perm FPR':>14} | {'SD of accuracy':>14} {'binomial SD':>11} {'threshold':>9}")
for n_pairs in (4, 6):
    for block_sd in (0.0, 0.1, 0.2, 0.3, 0.5, 1.0):
        n_sim = 2000
        b, p, sd, sd0, thr = run(n_pairs, block_sd, n_sim, do_perm=True)
        print(f"{n_pairs:5d} {2 * n_pairs * TRIALS:6d} {block_sd:8.1f} | {b:12.3f} {p:14.3f} | {sd:14.3f} {sd0:11.3f} {thr:9.3f}")
    print()
print("Smallest attainable p-value of the block-swap permutation test: 1/2^pairs =",
      {n: 1 / 2 ** n for n in (4, 6)})
