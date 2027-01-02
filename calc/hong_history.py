"""Fixed-Q history in Hong et al. (2012), arXiv:1110.3119v2."""
import json
from math import erf, erfc, exp, fsum, gamma, log, sqrt, tanh

# r-hong-history-law: times (Gyr), collapse threshold, growth and measure constants.
TI, TF, NOW = 4, 6, 14
DC, SCALE, RATE, CUTOFF = 1.68, 0.93, 1.29, 2.55
# r-hong-history-curves: log10(lambda/lambda0), heights above baseline in
# tenths of a PDF point. Fig 2 blue, Fig 5 red and blue (inequalities only).
NODES = [(0, 51.49, 60.70, 8.67), (0.5, 156.06, 178.79, 32.50),
         (1, 417.70, 431.80, 144.69), (1.5, 709.14, 474.57, 561.80),
         (2, 320.20, 49.34, 456.17)]


# r-hong-lambda-measures: Table 10 fixed-Q entries and printed decimals.
# Used only in the comparison added after the first run.
TABLE = {"pb": (0.045, 3), "sfc": (0.55, 2), "cp": (0.25, 2)}


def beta(a, b):
    return gamma(a) * gamma(b) / gamma(a+b)


def lower(z, a, b):
    """Unregularized incomplete beta via the binomial series, z <= 1/2."""
    term = 1.
    total = 1/a
    for k in range(1, 60):
        term *= z * (k-b) / k
        total += term / (a+k)
        if term < 1e-17:
            break
    return z**a * total


def parts(u, a, b):
    """Split the beta integral at tanh(u)^2 without losing its upper tail."""
    z = tanh(u)**2
    if z <= 0.5:
        left = lower(z, a, b)
        return left, beta(a, b)-left
    q = exp(-2*u)
    right = lower(4*q/(1+q)**2, b, a)
    return beta(a, b)-right, right


def delta(x, t):
    u = RATE * sqrt(x) * t / NOW
    growth = (5/6) * parts(u, 5/6, 2/3)[0] / tanh(u)
    return DC * x**(1/3) / (SCALE * growth)


def infer(first, second):
    """Cancel both arbitrary plot scales and the common final-mass factor."""
    def point(node):
        power, single, le, ge = node
        x = 10**power
        df = delta(x, TF)
        return df, delta(x, TI)-df, single/(x*df), le/ge

    f1, d1, y1, r1 = point(first)
    f2, d2, y2, r2 = point(second)
    variance = (f2**2-f1**2) / (2*log(y1/y2))

    def odds(z):
        return erf(z)/erfc(z)

    lo, hi = 0., 10.
    for _ in range(60):
        mid = (lo+hi)/2
        if odds(d1*mid)/odds(d2*mid) < r1/r2:
            lo = mid
        else:
            hi = mid
    return variance, 0.5/mid**2


def integrate(v, gap, low, high, steps):
    """Midpoints in log10 x. Include dx, sum the two tails separately."""
    def tail(start, end):
        rows = []
        for i in range(start*steps, end*steps):
            x = 10**((i+0.5)/steps)
            di, df = delta(x, TI), delta(x, TF)
            weights = (1., exp(-CUTOFF*sqrt(x)),
                       min(parts(RATE*sqrt(x), 1/6, 1/3))**3 / sqrt(x))
            common = (log(10)/steps * x * df * (di-df)
                      * exp(-df**2/(2*v)) / sqrt(v*gap))
            rows.append([common * exp(-(di-ref)**2/(2*gap)) * w
                         for ref in (delta(x, NOW), df) for w in weights])
        return list(map(fsum, zip(*rows)))

    result = {}
    for name, a, b in zip(('printed_pb', 'printed_sfc', 'printed_cp',
                           'final_pb', 'final_sfc', 'final_cp'),
                          tail(low, 0), tail(0, high)):
        result[name] = dict(left=a/(a+b), right=b/(a+b), score=2*min(a,b)/(a+b))
    return result


def main():
    v, gap = infer(NODES[2], NODES[4])
    output = dict(final_variance=v, initial_variance=v+gap, gap=gap)
    for key, grid in [('base', (-8, 3, 128)), ('fine', (-8, 3, 512)),
                      ('wide', (-14, 5, 1024))]:
        output[key] = integrate(v, gap, *grid)
    for i, j in [(1, 3), (0, 4), (1, 4), (2, 3)]:
        s, g = infer(NODES[i], NODES[j])
        output[f'pair_{i}_{j}'] = dict(final_variance=s, gap=g,
                                        tails=integrate(s, g, -10, 4, 256))
    # A score off by more than half the last decimal unit cannot round
    # to the published value. Compute this margin separately for every cell.
    units = {}
    for name, row in output["wide"].items():
        reported, places = TABLE[name.split("_")[1]]
        units[name] = abs(row["score"] - reported) * 10**places
    output["last_digit_errors"] = units
    output["closest_in_last_digits"] = min(units.values())
    print(json.dumps(output, sort_keys=True))


if __name__ == '__main__':
    main()
