#!/usr/bin/env python3
"""Cell-by-cell checks of the Supplementary Appendix (PMC7617195.1, EMS197475-supplement-supplement.pdf)
against itself and against the main text. Standard library only.
Usage: python3 -I supp_checks.py <supp_tables.json>
Every check prints PASS or FAIL with a locator. FAIL lines are collected at the end."""
import sys, json, math, re
from decimal import Decimal, ROUND_HALF_UP
D = json.load(open(sys.argv[1], encoding='utf-8'))
FAILS = []; NPASS = 0
SUPP = 'supp v1'
def chk(ok, loc, msg):
    global NPASS
    if ok:
        NPASS += 1; print('  PASS  %s: %s' % (loc, msg))
    else:
        FAILS.append('%s: %s' % (loc, msg)); print('  FAIL  %s: %s' % (loc, msg))
def rhu(x, nd=0):
    q = Decimal(1).scaleb(-nd)
    return float(Decimal(repr(x)).quantize(q, rounding=ROUND_HALF_UP))
def pct_ok(k, n, printed):
    v = 100.0 * k / n
    return printed in (rhu(v), math.floor(v + 0.5), round(v))
Z = 1.959963984540054
def wald(k, n):
    p = k / n; h = Z * math.sqrt(p * (1 - p) / n); return p - h, p + h
def wilson(k, n):
    p = k / n; d = 1 + Z * Z / n; c = (p + Z * Z / (2 * n)) / d
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d; return c - h, c + h
def wilson_cc(k, n):
    p = k / n; q = 1 - p
    lo = (2 * n * p + Z * Z - 1 - Z * math.sqrt(Z * Z - 2 - 1 / n + 4 * p * (n * q + 1))) / (2 * (n + Z * Z))
    hi = (2 * n * p + Z * Z + 1 + Z * math.sqrt(Z * Z + 2 - 1 / n + 4 * p * (n * q - 1))) / (2 * (n + Z * Z))
    return (0.0 if k == 0 else max(0.0, lo)), (1.0 if k == n else min(1.0, hi))
def binom_cdf(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(0, k + 1))
def clopper(k, n, a=0.05):
    def solve(f, lo, hi):
        for _ in range(200):
            mid = (lo + hi) / 2
            if f(mid) > 0: lo = mid
            else: hi = mid
        return (lo + hi) / 2
    lo = 0.0 if k == 0 else solve(lambda p: a / 2 - (1 - binom_cdf(k - 1, n, p)), 0, 1)
    hi = 1.0 if k == n else solve(lambda p: binom_cdf(k, n, p) - a / 2, 0, 1)
    return lo, hi
def agresti(k, n):
    nt = n + Z * Z; pt = (k + Z * Z / 2) / nt; h = Z * math.sqrt(pt * (1 - pt) / nt); return pt - h, pt + h
METHODS = [('Wald', wald), ('score (Wilson)', wilson), ('score with continuity correction', wilson_cc),
           ('exact (Clopper-Pearson)', clopper), ('Agresti-Coull', agresti)]
def ndec(s):
    s = s.strip(); return len(s.split('.')[1]) if '.' in s else 0
def sig3(x):
    if x == 0: return 0.0
    e = math.floor(math.log10(abs(x))); return rhu(x, 2 - e) if 2 - e >= 0 else float(round(x, 2 - e))
def one_ok(comp, printed_s):
    """a printed bound counts as reproduced if it equals the computed bound rounded to the printed number of
    decimals, or lies within 0.011 of it when two or more decimals are printed (0.055 when one decimal is printed), or equals the computed bound
    rounded to three significant figures (the supplement often prints such a value with a trailing zero)"""
    pv = float(printed_s); nd = ndec(printed_s)
    if abs(rhu(comp, nd) - pv) < 1e-9: return 'printed precision'
    if nd >= 2 and abs(comp - pv) <= 0.011: return 'within 0.01'
    if nd == 1 and abs(comp - pv) <= 0.055: return 'within 0.05, one decimal printed'
    if abs(sig3(comp) - pv) < 1e-9: return 'three significant figures'
    return None
LEVELS = {}
def match_methods(k, n, lo_s, hi_s):
    """which interval methods reproduce the printed bounds (in percent)"""
    out = []
    for name, f in METHODS:
        lo, hi = f(k, n); lo *= 100; hi *= 100
        a = one_ok(lo, lo_s); b = one_ok(hi, hi_s)
        if a and b:
            out.append(name)
            if name == 'score with continuity correction':
                for lv in (a, b): LEVELS[lv] = LEVELS.get(lv, 0) + 1
    return out
def kappa(a, b, c, d):
    """2x2 table [[a,b],[c,d]] rows = rater 1 (no, yes), cols = rater 2 (no, yes).
    Returns kappa, simple SE, large-sample SE (Fleiss, Cohen and Everitt 1969)."""
    n = a + b + c + d; po = (a + d) / n
    r0 = (a + b) / n; r1 = (c + d) / n; c0 = (a + c) / n; c1 = (b + d) / n
    pe = r0 * c0 + r1 * c1; k = (po - pe) / (1 - pe)
    se_simple = math.sqrt(po * (1 - po) / (n * (1 - pe) ** 2))
    p = [[a / n, b / n], [c / n, d / n]]; r = [r0, r1]; cc = [c0, c1]
    t1 = sum(p[i][i] * (1 - (r[i] + cc[i]) * (1 - k)) ** 2 for i in range(2))
    t2 = (1 - k) ** 2 * sum(p[i][j] * (cc[i] + r[j]) ** 2 for i in range(2) for j in range(2) if i != j)
    t3 = (k - pe * (1 - k)) ** 2
    se_full = math.sqrt(max(0.0, t1 + t2 - t3) / n) / (1 - pe)
    return k, se_simple, se_full, po, pe

print('=' * 100); print('A. Figure 1 image (EMS197475-f001.jpg, version 1): printed percentages against counts')
F = D['main']['figure1_image']; fl = D['main']['flow']
chk(sum(fl['excluded']) == 125 and fl['database'] - 125 == fl['included'], 'Figure 1 image, exclusion box', '61+43+16+5 = %d; 478-125 = %d' % (sum(fl['excluded']), fl['database'] - sum(fl['excluded'])))
v = 100 * fl['included'] / fl['database']
chk(pct_ok(fl['included'], fl['database'], F['included_pct_printed']), 'Figure 1 image, box "353 (75%) with CRS-R and at least 1 interpretable fMRI or EEG"', '353/478 = %.2f%%; printed %d%%' % (v, F['included_pct_printed']))
for key, den, name in [('nor', 353, '241 (68%) no observable'), ('or', 353, '112 (32%) observable'), ('cmd', 241, '60 (25%)'), ('nor_neg', 241, '181 (75%)'), ('or_pos', 112, '43 (38%)'), ('or_neg', 112, '69 (62%)')]:
    k, p = F[key]
    chk(pct_ok(k, den, p), 'Figure 1 image, box %s' % name, '%d/%d = %.2f%%; printed %d%%' % (k, den, 100 * k / den, p))

print('=' * 100); print('B. Table S7 (page 15): cognitive motor dissociation by site')
S7 = D['tableS7']['rows']
chk(sum(r[1] for r in S7) == 241, SUPP + ' p15 Table S7, column "All participants without observable command-following"', 'site Ns sum to %d; header N=241' % sum(r[1] for r in S7))
chk(sum(r[2] for r in S7) == 60, SUPP + ' p15 Table S7, column "+fMRI or +EEG"', 'site counts sum to %d; Table 2 gives 60' % sum(r[2] for r in S7))
for site, n, k, p, lo, hi in S7:
    chk(pct_ok(k, n, p), SUPP + ' p15 Table S7, row %s, N (%%)' % site, '%d/%d = %.2f%%; printed %d%%' % (k, n, 100 * k / n, p))
    lo_s = ('%.3f' % lo) if site == 'Paris' else ('%.2f' % lo); hi_s = '%.2f' % hi
    mm = match_methods(k, n, lo_s, hi_s)
    allm = '; '.join('%s %.2f-%.2f' % (nm, 100 * f(k, n)[0], 100 * f(k, n)[1]) for nm, f in METHODS)
    chk(bool(mm), SUPP + ' p15 Table S7, row %s, [95%% CI]' % site, 'printed [%s - %s]; reproduced by: %s. All methods: %s' % (lo_s, hi_s, ', '.join(mm) or 'NONE', allm))
ps = [rhu(100 * r[2] / r[1]) for r in S7]
chk(min(ps) == D['main']['site_range_text'][0] and max(ps) == D['main']['site_range_text'][1], 'main text Discussion p4 (v2 L390) vs Table S7', 'site range %d%% to %d%%; text says 2 to 45%%' % (min(ps), max(ps)))

print('=' * 100); print('C. Tables S8 (page 16) and S9 (page 17) against themselves and against main Tables 2 and 3')
def check_strat(tab, name, page, main, mapping):
    for col, N, pos, ppos, neg, pneg in tab['columns']:
        loc = '%s p%d %s, column "%s" (N=%d)' % (SUPP, page, name, col, N)
        chk(pos + neg == N, loc, 'positive %d + negative %d = %d; column heading N=%d' % (pos, neg, pos + neg, N))
        chk(pct_ok(pos, N, ppos), loc + ', top row %', '%d/%d = %.1f%%; printed %d%%' % (pos, N, 100 * pos / N, ppos))
        chk(pct_ok(neg, N, pneg), loc + ', bottom row %', '%d/%d = %.1f%%; printed %d%%' % (neg, N, 100 * neg / N, pneg))
        chk(ppos + pneg in (99, 100, 101), loc + ', percentages', 'printed %d%% + %d%% = %d%%' % (ppos, pneg, ppos + pneg))
        if col in mapping:
            m = main[mapping[col]] if mapping[col] != 'ALL' else [main['N'], main['pos'], main['neg']]
            chk([N, pos, neg] == m, loc + ' vs main-text table', 'supplement %s; main text %s' % ([N, pos, neg], m))
map8 = {'All': 'ALL', 'Coma, vegetative state': 'coma_vs', 'Minimally conscious state minus': 'mcs_minus', 'Assessed with fMRI and EEG': 'both', '<28 days post injury': 'lt28', '>=28 days post injury': 'ge28', 'TBI': 'tbi', 'Cardiac arrest/anoxia': 'cardiac', 'Vascular stroke/SAH': 'vascular', 'Other': 'other'}
map9 = dict(map8); del map9['Coma, vegetative state']; del map9['Minimally conscious state minus']; map9['Minimally conscious state plus'] = 'mcs_plus'; map9['Emerged from minimally conscious state'] = 'emcs'
check_strat(D['tableS8'], 'Table S8', 16, D['main']['table2_nor'], map8)
check_strat(D['tableS9'], 'Table S9', 17, D['main']['table3_or'], map9)
fa = D['tableS9']['footnote_a_example']
chk(fa[0] == D['main']['table3_or']['pos'], SUPP + ' p17 Table S9, footnote a ("44 (38%) demonstrated covert command-following")', 'footnote count %d; table cell and main Table 3 give %d' % (fa[0], D['main']['table3_or']['pos']))
def col(tab, name):
    for c in tab['columns']:
        if c[0] == name: return c
for tab, name, page, main in [(D['tableS8'], 'Table S8', 16, D['main']['table2_nor']), (D['tableS9'], 'Table S9', 17, D['main']['table3_or'])]:
    f = col(tab, 'Assessed with fMRI'); e = col(tab, 'Assessed with EEG'); b = col(tab, 'Assessed with fMRI and EEG')
    chk(f[1] == main['fmri_only'][0] + main['both'][0], '%s p%d %s, "Assessed with fMRI" N' % (SUPP, page, name), 'N=%d; fMRI only %d + both %d = %d' % (f[1], main['fmri_only'][0], main['both'][0], main['fmri_only'][0] + main['both'][0]))
    chk(e[1] == main['eeg_only'][0] + main['both'][0], '%s p%d %s, "Assessed with EEG" N' % (SUPP, page, name), 'N=%d; EEG only %d + both %d = %d' % (e[1], main['eeg_only'][0], main['both'][0], main['eeg_only'][0] + main['both'][0]))

print('=' * 100); print('D. Table S10 (page 18): CRS-R by imaging result; sums, agreement with S8/S9, kappa')
T10 = D['tableS10']
for key in 'abc':
    t = T10[key]; a, b = t['crs_no']; c, d = t['crs_yes']
    loc = '%s p18 Table S10%s (%s)' % (SUPP, key, t['label'])
    chk(a + b + c + d == t['N'], loc, 'cells sum to %d; heading N=%d' % (a + b + c + d, t['N']))
    k, se1, se2, po, pe = kappa(a, b, c, d)
    chk(abs(rhu(k, 2) - t['kappa']) < 1e-9, loc + ', kappa', 'recomputed %.4f (observed agreement %.3f, chance agreement %.3f); printed %.2f' % (k, po, pe, t['kappa']))
    lo, hi = k - Z * se2, k + Z * se2
    chk(abs(rhu(lo, 2) - t['ci'][0]) <= 0.0101 and abs(rhu(hi, 2) - t['ci'][1]) <= 0.0101, loc + ', 95% CI of kappa', 'recomputed (large-sample SE %.4f) %.3f to %.3f; simple-SE version %.3f to %.3f; printed %.2f to %.2f' % (se2, lo, hi, k - Z * se1, k + Z * se1, t['ci'][0], t['ci'][1]))
m2 = D['main']['table2_nor']; m3 = D['main']['table3_or']
chk(T10['a']['crs_no'] == [m2['neg'], m2['pos']] and T10['a']['crs_yes'] == [m3['neg'], m3['pos']], SUPP + ' p18 Table S10a vs main Tables 2 and 3', 'S10a rows %s, %s; main text [181, 60], [69, 43]' % (T10['a']['crs_no'], T10['a']['crs_yes']))
chk(T10['b']['N'] == D['main']['technique_totals']['fmri'], SUPP + ' p18 Table S10b N vs main text', 'N=%d; main text 215 with fMRI' % T10['b']['N'])
chk(T10['c']['N'] == D['main']['technique_totals']['eeg'], SUPP + ' p18 Table S10c N vs main text', 'N=%d; main text 260 with EEG' % T10['c']['N'])
f8 = col(D['tableS8'], 'Assessed with fMRI'); e8 = col(D['tableS8'], 'Assessed with EEG')
f9 = col(D['tableS9'], 'Assessed with fMRI'); e9 = col(D['tableS9'], 'Assessed with EEG')
chk(T10['b']['crs_no'] == [f8[4], f8[2]], SUPP + ' p18 Table S10b row "CRS-R NO" vs p16 Table S8 "Assessed with fMRI"', 'S10b (-,+) = %s; S8 (-,+) = %s' % (T10['b']['crs_no'], [f8[4], f8[2]]))
chk(T10['b']['crs_yes'] == [f9[4], f9[2]], SUPP + ' p18 Table S10b row "CRS-R YES" vs p17 Table S9 "Assessed with fMRI"', 'S10b (-,+) = %s; S9 (-,+) = %s' % (T10['b']['crs_yes'], [f9[4], f9[2]]))
chk(T10['c']['crs_no'] == [e8[4], e8[2]], SUPP + ' p18 Table S10c row "CRS-R NO" vs p16 Table S8 "Assessed with EEG"', 'S10c (-,+) = %s; S8 (-,+) = %s' % (T10['c']['crs_no'], [e8[4], e8[2]]))
chk(T10['c']['crs_yes'] == [e9[4], e9[2]], SUPP + ' p18 Table S10c row "CRS-R YES" vs p17 Table S9 "Assessed with EEG" (top row "33 (41%)", bottom row "57 (71%)")', 'S10c (-,+) = %s; S9 (-,+) = %s; S9 column sums to %d against N=80' % (T10['c']['crs_yes'], [e9[4], e9[2]], e9[2] + e9[4]))

print('=' * 100); print('E. Table S11 (page 19): fMRI by EEG in participants with both; sums, agreement with S8/S9/S10 and main text, kappa')
T11 = D['tableS11']
for key in 'abc':
    t = T11[key]; a, b = t['fmri_no']; c, d = t['fmri_yes']
    loc = '%s p19 Table S11%s (%s)' % (SUPP, key, t['label'])
    chk(a + b + c + d == t['N'], loc, 'cells sum to %d; heading N=%d' % (a + b + c + d, t['N']))
    k, se1, se2, po, pe = kappa(a, b, c, d)
    chk(abs(rhu(k, 2) - t['kappa']) < 1e-9, loc + ', kappa', 'recomputed %.4f (observed agreement %.3f, chance agreement %.3f); printed %.2f' % (k, po, pe, t['kappa']))
    lo, hi = k - Z * se2, k + Z * se2
    chk(abs(rhu(lo, 2) - t['ci'][0]) <= 0.0101 and abs(rhu(hi, 2) - t['ci'][1]) <= 0.0101, loc + ', 95% CI of kappa', 'recomputed (large-sample SE %.4f) %.3f to %.3f; simple-SE version %.3f to %.3f; printed %.2f to %.2f; midpoint of printed interval %.3f' % (se2, lo, hi, k - Z * se1, k + Z * se1, t['ci'][0], t['ci'][1], sum(t['ci']) / 2))
for i, nm in enumerate(['fMRI- row', 'fMRI+ row']):
    key = 'fmri_no' if i == 0 else 'fmri_yes'
    s = [T11['b'][key][j] + T11['c'][key][j] for j in range(2)]
    chk(s == T11['a'][key], SUPP + ' p19 Table S11a vs S11b + S11c, ' + nm, 'b + c = %s; a = %s' % (s, T11['a'][key]))
chk(T11['a']['N'] == D['main']['technique_totals']['both'], SUPP + ' p19 Table S11a N vs main text', 'N=%d; main text 122 with both' % T11['a']['N'])
for key, main, tab, nm, page in [('b', m2, D['tableS8'], 'S8', 16), ('c', m3, D['tableS9'], 'S9', 17)]:
    t = T11[key]; a, b = t['fmri_no']; c, d = t['fmri_yes']
    chk(a == main['both'][2] and b + c + d == main['both'][1], '%s p19 Table S11%s vs main Table (%s both-technique row)' % (SUPP, key, 'Table 2' if key == 'b' else 'Table 3'), 'double negative %d (main %d); any positive %d (main %d)' % (a, main['both'][2], b + c + d, main['both'][1]))
    f = col(tab, 'Assessed with fMRI'); e = col(tab, 'Assessed with EEG')
    chk(f[2] == main['fmri_only'][1] + c + d, '%s p%d Table %s "Assessed with fMRI" positives vs main fMRI-only positives + Table S11%s fMRI+ row' % (SUPP, page, nm, key), '%s gives %d; %d + %d = %d' % (nm, f[2], main['fmri_only'][1], c + d, main['fmri_only'][1] + c + d))
    chk(e[2] == main['eeg_only'][1] + b + d, '%s p%d Table %s "Assessed with EEG" positives vs main EEG-only positives + Table S11%s EEG+ column' % (SUPP, page, nm, key), '%s gives %d; %d + %d = %d' % (nm, e[2], main['eeg_only'][1], b + d, main['eeg_only'][1] + b + d))
    chk(f[4] == main['fmri_only'][2] + a + b, '%s p%d Table %s "Assessed with fMRI" negatives vs main fMRI-only negatives + Table S11%s fMRI- row' % (SUPP, page, nm, key), '%s gives %d; %d + %d = %d' % (nm, f[4], main['fmri_only'][2], a + b, main['fmri_only'][2] + a + b))
    chk(e[4] == main['eeg_only'][2] + a + c, '%s p%d Table %s "Assessed with EEG" negatives vs main EEG-only negatives + Table S11%s EEG- column' % (SUPP, page, nm, key), '%s gives %d; %d + %d = %d' % (nm, e[4], main['eeg_only'][2], a + c, main['eeg_only'][2] + a + c))
ks10 = [kappa(*(T10[k]['crs_no'] + T10[k]['crs_yes']))[0] for k in 'abc']
ks11 = [kappa(*(T11[k]['fmri_no'] + T11[k]['fmri_yes']))[0] for k in 'abc']
kt = D['main']['kappa_text']
chk(rhu(min(ks10[1:]), 2) == kt['crs_vs_imaging'][0] and rhu(max(ks10[1:]), 2) == kt['crs_vs_imaging'][1], 'main text kappa range for CRS-R vs fMRI or EEG ("0.09 to 0.15")', 'recomputed S10b %.3f, S10c %.3f (S10a, the pooled table, %.3f)' % (ks10[1], ks10[2], ks10[0]))
chk(rhu(min(ks11), 2) == kt['fmri_vs_eeg'][0] and rhu(max(ks11), 2) == kt['fmri_vs_eeg'][1], 'main text kappa range for fMRI vs EEG ("0.02 to 0.04")', 'recomputed S11a %.3f, S11b %.3f, S11c %.3f; recomputed range %.2f to %.2f' % (ks11[0], ks11[1], ks11[2], rhu(min(ks11), 2), rhu(max(ks11), 2)))

print('=' * 100); print('F. Table S6 (page 14): percentages by CRS-R total score; back-calculated counts, sums and intervals')
S6 = D['tableS6']; den = S6['denominators']; cols = 'ABCD'
counts = {c: {} for c in cols}
pat = re.compile(r'^\s*([\d.]+)\s*(?:\[\s*([\d.]+)\s*,\s*([\d.]+)\s*\])?\s*$')
ci_method_tally = {}
for row in S6['rows']:
    score = row[0]
    for ci, c in enumerate(cols):
        cell = row[1 + ci]
        if cell is None: continue
        m = pat.match(cell); p = float(m.group(1)); n = den[c]
        cands = [k for k in range(0, n + 1) if abs(rhu(100 * k / n, 1) - p) < 1e-9]
        loc = '%s p14 Table S6, row CRS-R total %d, column %s (out of %d)' % (SUPP, score, c, n)
        if len(cands) != 1:
            chk(False, loc, 'printed %s%% does not identify one count (candidates %s)' % (m.group(1), cands)); continue
        k = cands[0]; counts[c][score] = k
        if m.group(2) is None:
            chk(k == 0, loc, 'printed "%s" with no interval; count %d' % (cell, k)); continue
        mm = match_methods(k, n, m.group(2), m.group(3))
        for x in mm: ci_method_tally[x] = ci_method_tally.get(x, 0) + 1
        lo, hi = wilson_cc(k, n)
        chk(bool(mm), loc + ', [95% CI]', 'printed %s (count %d); reproduced by: %s; score with continuity correction gives %.2f-%.2f' % (cell, k, ', '.join(mm) or 'NONE', 100 * lo, 100 * hi))
print('  interval methods that reproduce Table S6 cells (number of cells):', ci_method_tally)
print('  how the bounds match the score interval with continuity correction, all tables so far (number of bounds):', LEVELS)
exp = {'A': 60, 'B': 43, 'C': 181, 'D': 69}
for c in cols:
    s = sum(counts[c].values())
    chk(s == exp[c], '%s p14 Table S6, column %s, sum of back-calculated counts' % (SUPP, c), 'sum %d; expected %d (Tables 2 and 3)' % (s, exp[c]))
chk(den['A'] == 60 + 43 and den['C'] == 181 + 69, SUPP + ' p14 Table S6, column headings "out of 103" and "out of 250"', '60+43 = 103; 181+69 = 250')
for c, k, p, lo, hi in S6['footnote_full_sample']:
    loc = '%s p14 Table S6, footnote, group %s' % (SUPP, c)
    chk(abs(rhu(100 * k / 353, 1) - p) < 1e-9, loc + ', percentage of 353', '%d/353 = %.2f%%; printed %.1f' % (k, 100 * k / 353, p))
    mm = match_methods(k, 353, '%.1f' % lo, '%.1f' % hi)
    chk(bool(mm), loc + ', interval', 'printed %.1f - %.1f; reproduced by: %s' % (lo, hi, ', '.join(mm) or 'NONE'))
bars = S6['figS4_bar_totals_read_from_image']
tot = [sum(counts[c].get(s, 0) for c in cols) for s in range(24)]
chk(tot == bars, SUPP + ' p6 Figure S4 (bar heights read from the image by eye) vs p14 Table S6 back-calculated totals per score', 'Table S6 totals %s; figure %s' % (tot, bars))
chk(sum(tot) == 353, SUPP + ' p14 Table S6, grand total', 'sum over all cells %d' % sum(tot))
print('  back-calculated counts by CRS-R total score (blank = not printed in the source):')
print('   score   A:NOR+   B:OR+   C:NOR-   D:OR-   total   NOR rate (A/(A+C))')
for s in range(24):
    g = lambda c: ('%4d' % counts[c][s]) if s in counts[c] else '   .'
    a = counts['A'].get(s); cc = counts['C'].get(s)
    rate = ('%5.1f%% (%d/%d)' % (100 * a / (a + cc), a, a + cc)) if (a is not None and cc is not None) else ''
    print('   %5d   %s     %s    %s     %s    %4d    %s' % (s, g('A'), g('B'), g('C'), g('D'), tot[s], rate))
lowA = sum(counts['A'][s] for s in range(0, 7)); lowN = lowA + sum(counts['C'][s] for s in range(0, 7))
hiA = sum(counts['A'][s] for s in range(7, 14)); hiN = hiA + sum(counts['C'][s] for s in range(7, 14))
print('  NOR group, CRS-R total 0-6: %d/%d = %.1f%%; total 7-13: %d/%d = %.1f%%' % (lowA, lowN, 100 * lowA / lowN, hiA, hiN, 100 * hiA / hiN))
print('  Figure S4 legend says CMD "most common ... in the 7-10 range": counts at 7-10 = %d of 60; highest per-score rates are at scores with rate >= 35%%: %s' % (sum(counts['A'][s] for s in range(7, 11)), [s for s in range(14) if counts['A'][s] / (counts['A'][s] + counts['C'][s]) >= 0.35]))

print('=' * 100); print('G. Figure S1 (page 3): site blocks, prior publication')
S1 = D['figS1']; unpub = 0; pub = 0
for s in S1['sites']:
    bs = sum(b['N'] for b in s['blocks'])
    chk(bs == s['N'], SUPP + ' p3 Figure S1, site %s, blocks vs site N' % s['site'], 'blocks sum to %d; site box N=%d' % (bs, s['N']))
    for b in s['blocks']:
        comp = b['unpublished'] + sum(b['published'])
        chk(comp == b['N'], SUPP + ' p3 Figure S1, site %s, block "%s" (N=%d)' % (s['site'], b['label'], b['N']), 'unpublished %d + published %s = %d' % (b['unpublished'], b['published'], comp))
        unpub += b['unpublished']; pub += sum(b['published'])
tot = sum(s['N'] for s in S1['sites'])
chk(tot == S1['total_box'], SUPP + ' p3 Figure S1, bottom box', 'site Ns sum to %d; box says N=353' % tot)
print('  unpublished components sum to %d; published components sum to %d; total of components %d' % (unpub, pub, unpub + pub))
print('  353 - unpublished = %d (%.1f%%); published components / 353 = %.1f%%' % (353 - unpub, 100 * (353 - unpub) / 353, 100 * pub / 353))
vp = D['main']['v1_text_prior_publication']
chk(vp['n'] in (pub, 353 - unpub), 'v1 main text Results p1 ("the 232 (66%) participants who were included in prior studies") vs Figure S1', 'text %d (%d%%); Figure S1 gives %d by subtraction and %d by adding the published components; 232/353 = %.1f%%' % (vp['n'], vp['pct'], 353 - unpub, pub, 100 * 232 / 353))
acute = sum(b['N'] for st in S1['sites'] for b in st['blocks'] if 'acute' in b['label'])
chk(acute == 90, SUPP + ' p3 Figure S1, blocks labelled acute vs main Table 1 row "<28 days" (90) and Tables 2 + 3 (72 + 18)', 'acute blocks sum to %d' % acute)
print('  enrolment labels in Figure S1: consecutive = Columbia 39, Massachusetts General 15, Paris 54 -> %d; convenience = %d' % (39 + 15 + 54, 353 - 108))

print('=' * 100); print('H. Table S3 (page 11) against Figure S1 (page 3) and Table S7 (page 15)')
for s3, s1, s7 in zip(D['tableS3']['sites'], S1['sites'], S7):
    chk(s3['N'] == s1['N'], SUPP + ' p11 Table S3 "Patients (N)" vs p3 Figure S1, site %s' % s3['site'], 'Table S3 %d; Figure S1 %d' % (s3['N'], s1['N']))
    chk(s7[1] <= s3['N'], SUPP + ' p15 Table S7 vs p11 Table S3, site %s' % s3['site'], 'no observable command-following %d of site total %d; observable (by subtraction) %d' % (s7[1], s3['N'], s3['N'] - s7[1]))
chk(sum(s['N'] for s in D['tableS3']['sites']) == 353, SUPP + ' p11 Table S3, sum of "Patients (N)"', 'sum %d' % sum(s['N'] for s in D['tableS3']['sites']))
chk(sum(s['N'] - r[1] for s, r in zip(D['tableS3']['sites'], S7)) == 112, 'derived observable-command-following counts by site', 'sum %d; main text 112' % sum(s['N'] - r[1] for s, r in zip(D['tableS3']['sites'], S7)))

print('=' * 100); print('I. Main text, version 1 against version 2 and against the counts')
for tab, var, colname, med, width, lo, hi in D['main']['iqr_v1_widths_vs_v2_ranges']:
    chk(abs((hi - lo) - width) < 0.051, 'v1 %s, row "%s", column "%s" (median [IQR] printed as %.1f [%.1f]) vs v2 %s (%.1f-%.1f)' % (tab, var, colname, med, width, tab, lo, hi), 'v2 range width %.1f; v1 single IQR value %.1f' % (hi - lo, width))
t = D['main']['v2_text_iqr_nonresponders_months']
print('  v2 text gives 0.1 to 14.4 (width %.1f); v2 Table 2 gives 0.6-14.2 (width 13.6); v1 gives a single value 13.8; 14.4 - 0.6 = %.1f' % (t[1] - t[0], 14.4 - 0.6))
tt = D['main']['technique_totals']
chk(pct_ok(tt['only_one'], 353, D['main']['v1_abstract_only_one_pct']), 'v1 Abstract > Methods ("Sixty-six percent of participants had only fMRI or EEG")', '231/353 = %.1f%%; v1 prints 66%%; v2 prints 65%%' % (100 * 231 / 353))
chk(pct_ok(tt['both'], 353, D['main']['v1_abstract_both_pct']), 'v1 Abstract > Methods ("and 34% had both")', '122/353 = %.1f%%; v1 prints 34%%; v1 Results p1 prints 34.6%%; v2 prints 35%%' % (100 * 122 / 353))
chk(pct_ok(tt['both'], 353, D['main']['v1_text_both_pct_discussion']), 'v1 Discussion p2 ("in the 30% who had both assessments")', '122/353 = %.1f%%; v1 prints 30%%; the phrase is absent from v2' % (100 * 122 / 353))
chk(pct_ok(90, 353, 26), 'v1 Abstract > Results ("26% within 28 days of injury")', '90/353 = %.2f%%; v1 abstract 26%%; v1 Table 1 25.5%%; v2 Table 1 25' % (100 * 90 / 353))

print('=' * 100)
print('Interval bounds matched to the score interval with continuity correction, whole run (number of bounds by kind of match):', LEVELS)
print('SUMMARY: %d checks passed, %d failed' % (NPASS, len(FAILS)))
for i, f in enumerate(FAILS, 1): print('  FAIL %2d  %s' % (i, f))
