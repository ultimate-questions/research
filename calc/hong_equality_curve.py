"""Check Figure 5 shape without using its green curve in the calibration."""
import json
from math import cosh, erf, erfc, exp, fsum, log, sinh, sqrt, tanh

# r-hong-history-law, Gyr and dimensionless constants.
EARLY, FINAL, PRESENT = 4, 6, 14
RATE, SCALE, COLLAPSE, CUTOFF = 1.29, 0.93, 1.68, 2.55
# r-hong-history-curves, x=10 and 100, Figure 2 and Figure 5 inequalities.
SINGLE = (417.70, 320.20)
RED = (431.80, 49.34)
BLUE = (144.69, 456.17)
# r-hong-equality-curve, Figure 5, x=1, 10, 100. Comparison only.
GREEN = (35.24, 377.07, 73.17)

# Eight-point Gauss-Legendre rule, positive half by symmetry.
RULE = ((0.1834346424956498, 0.3626837833783620),
        (0.5255324099163290, 0.3137066458778873),
        (0.7966664774136267, 0.2223810344533745),
        (0.9602898564975363, 0.1012285362903763))


def nodes(left, right, pieces):
    half = (right - left) / (2 * pieces)
    for i in range(pieces):
        mid = left + (2*i + 1)*half
        for pos, weight in RULE:
            yield mid - pos*half, weight*half
            yield mid + pos*half, weight*half


def integral(func, stop, pieces):
    return fsum(w * func(x) for x, w in nodes(0, stop, pieces))


def root(func, lo, hi):
    negative = func(lo) < 0
    assert negative != (func(hi) < 0)
    for _ in range(55):
        mid = (lo + hi) / 2
        if (func(mid) < 0) == negative:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def threshold(r, time, n):
    # r = sqrt(x). Substitute w = sinh(v^3)^2 in Eq. (25).
    u = RATE * r * time / PRESENT

    def kernel(v):
        return v*v * sinh(v**3)**(2/3) / cosh(v**3)**2

    growth = 5 * integral(kernel, u**(1/3), n) / tanh(u)
    return COLLAPSE * r**(2/3) / (SCALE * growth)


def elapsed(u, n):
    # Eq. (20), time variable v^3, suppress the common x^(-1/6).
    return integral(lambda v: 3*v*v / sinh(v**3)**(2/3), u**(1/3), n)


def remaining(u, n):
    # Same integral to infinity, time variable -3 log(v)/2.
    return 1.5 * 2**(2/3) * integral(lambda v: (1-v**3)**(-2/3), exp(-2*u/3), n)


def calibrate(n):
    a, b = [threshold(r, FINAL, n) for r in (sqrt(10), 10)]
    variance = (b*b-a*a) / (2*log(10*SINGLE[0]*b/(SINGLE[1]*a)))
    d = threshold(sqrt(10), EARLY, n) - a
    e = threshold(10, EARLY, n) - b

    def ratio(curve):
        return (curve[1]/curve[0]) / (SINGLE[1]/SINGLE[0])

    def red(k):
        return erf(k*e)/erf(k*d) / ratio(RED)

    def blue(k):
        return erfc(k*e)/erfc(k*d) / ratio(BLUE)

    fits = {'odds': lambda k: red(k)/blue(k), 'red': red, 'blue': blue}
    return variance, {key: 0.5/root(lambda k: fn(k)-1, 1e-6, 5)**2
                      for key, fn in fits.items()}


def likelihoods(r, n, variance, gaps):
    i, f, now = [threshold(r, t, n) for t in (EARLY, FINAL, PRESENT)]
    common = f*(i-f)*exp(-f*f/(2*variance))
    return {(fit, rule): common * exp(-(i-ref)**2/(2*gap))
            for fit, gap in gaps.items()
            for rule, ref in [('final', f), ('printed', now)]}


def run(n, limit):
    variance, gaps = calibrate(n)
    switch = root(lambda u: elapsed(u, n) - remaining(u, n), .01, 2) / RATE
    shape = [likelihoods(r, n, variance, gaps) for r in (1, sqrt(10), 10)]
    tails = {}
    # Split at the patch switch, observed x, and successive scales.
    edges = [0, switch, 1, 2, 4, 8, 16, limit]
    for a, b in zip(edges, edges[1:]):
        for r, w in nodes(a, b, n):
            span = elapsed(RATE*r, n) if r < switch else remaining(RATE*r, n)
            weights = (1, exp(-CUTOFF*r), span**3/r)
            for key, density in likelihoods(r, n, variance, gaps).items():
                for measure, weight in zip(('PB', 'SFC', 'CP'), weights):
                    pair = tails.setdefault((*key, measure), [[], []])
                    pair[int(r > 1)].append(2*r*w*weight*density)

    result = dict(variance=variance, gaps=gaps, switch_x=switch**2)
    for fit, rule in shape[0]:
        rec = result.setdefault(fit, {})[rule] = {}
        # The figure plots x times the density.
        rec['shape'] = [x * shape[j][fit, rule] / (10*shape[1][fit, rule])
                        for j, x in ((0, 1), (2, 100))]
        for measure in ('PB', 'SFC', 'CP'):
            lft, rgt = map(fsum, tails[fit, rule, measure])
            rec[measure] = dict(left=lft/(lft+rgt), right=rgt/(lft+rgt),
                                score=2*min(lft, rgt)/(lft+rgt))
    return result


if __name__ == '__main__':
    base = run(6, sqrt(1000))
    wide = run(12, 80)
    observed = [GREEN[j]/GREEN[1] for j in (0, 2)]
    margins = [abs(wide[fit]['printed']['shape'][j]-height)
               - abs(wide[fit]['final']['shape'][j]-height)
               for fit in wide['gaps'] for j, height in enumerate(observed)]
    print(json.dumps(dict(observed=observed, min_margin=min(margins),
                          base=base, wide=wide), sort_keys=True))
