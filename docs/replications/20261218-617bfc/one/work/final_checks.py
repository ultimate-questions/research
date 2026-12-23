#!/usr/bin/env python3
"""Final small checks used in report.md. Run: python3 -I final_checks.py <xml> <body_only.txt>
Pure standard library. Reads the downloaded XML and the text rendering only as data."""
import sys, re, hashlib
from math import comb

xml_path, body_path = sys.argv[1], sys.argv[2]

print("1. Checksums of the primary file")
b = open(xml_path, 'rb').read()
print("   whole OAI response: bytes", len(b), "sha256", hashlib.sha256(b).hexdigest())
i = b.find(b'<article '); j = b.rfind(b'</article>') + len(b'</article>')
art = b[i:j]
print("   <article> element only (excludes the OAI envelope, whose responseDate changes on every request): bytes",
      len(art), "sha256", hashlib.sha256(art).hexdigest())
print("   OAI responseDate:", re.findall(rb'<responseDate>([^<]*)</responseDate>', b))

print()
print("2. Term counts in the article body (Introduction to end of Discussion; case-insensitive substring counts)")
t = open(body_path, encoding='utf-8').read()
terms = ['died', 'death', 'dead', 'mortality', 'prognos', 'follow-up', 'followed up', 'outcome', 'sedat', 'anesth',
         'anaesth', 'aphasi', 'permutation', 'threshold', 'P value', 'P<', 'P=', 'confidence interval', 'brain death',
         'locked-in', 'withdrawal', 'surviv', 'recover', 'pain', 'suffer', 'false-positive', 'false-negative',
         'specific', 'sensitiv', 'healthy', 'aware', 'unconscious', 'conscious']
for w in terms:
    hits = [m.start() for m in re.finditer(re.escape(w), t, flags=re.I)]
    print(f"   {w!r:22} {len(hits)}")
for w in ['outcome', 'withdrawal', 'surviv', 'recover']:
    for m in re.finditer(re.escape(w), t, flags=re.I):
        s = t[max(0, m.start() - 70): m.end() + 70].replace('\n', ' ')
        print(f"      context[{w}]: ...{s}...")

def tail(n, p, k):
    return sum(comb(n, x) * p**x * (1 - p)**(n - x) for x in range(k, n + 1))

print()
print("3. Coma or vegetative state only (28 responders of 140): expected chance positives under a global null")
print("   The split of the 140 by technique received is not in the main text, so two bounds are given.")
for a in (0.05, 0.10, 0.15, 0.20):
    lo = 140 * a                      # everyone had one technique
    hi = 140 * (1 - (1 - a) ** 2)     # everyone had both techniques, either-positive rule
    # same allocation as the whole no-observable-response group (61/101/79 of 241)
    mid = 140 * ((162 / 241) * a + (79 / 241) * (1 - (1 - a) ** 2))
    print(f"   per-technique false-positive rate {a:.2f}: expected {lo:.1f} (all single) to {hi:.1f} (all both); "
          f"{mid:.1f} if allocated like the whole group; P(X>=28) at the upper bound = {tail(140, 1-(1-a)**2, 28):.3g}")

print()
print("4. Positives in excess of a nominal 5% per-technique null, no observable response (arithmetic under stated assumptions)")
exp = 162 * 0.05 + 79 * (1 - 0.95 ** 2)
print(f"   expected {exp:.1f}; observed 60; excess {60 - exp:.1f} = {(60 - exp) / 241 * 100:.1f}% of 241")
for a in (0.10, 0.15):
    e = 162 * a + 79 * (1 - (1 - a) ** 2)
    print(f"   at {a:.2f}: expected {e:.1f}; excess {60 - e:.1f} = {(60 - e) / 241 * 100:.1f}% of 241")

print()
print("5. 'Higher than previous estimates' arithmetic")
print("   Introduction: previous 10 to 20%  -> 25 - 20 = 5 and 25 - 10 = 15 percentage points")
print("   Discussion p2: '5 to 10 percentage points higher' -> implies previous 15 to 20%")
print("   exact: 24.9 - 20 = 4.9; 24.9 - 10 = 14.9; 24.9 - 15 = 9.9")

print()
print("6. Healthy participants: source gives 70 to 100% responding -> 0 to 30% not responding")
print("   observable-response participants: 69/112 = %.1f%% not responding" % (69 / 112 * 100))

print()
print("7. Interquartile range for time since injury, non-responders without observable response")
print("   Results text: 4.3 (0.1 to 14.4); Table 2: 4.3 (0.6-14.2); differences: lower 0.5 months, upper 0.2 months")
print("   Table 2 whole-group lower quartile is 0.6 (responders 3.7, non-responders 0.6): the table is internally plausible;")
print("   a non-responder lower quartile of 0.1 would also be arithmetically possible, so the raw data are needed to decide.")

print()
print("8. Share of all imaging responders by bedside category")
for name, k in (('coma or vegetative state', 28), ('MCS-minus', 32), ('MCS-plus', 26), ('emerged from MCS', 17)):
    print(f"   {name:26} {k}/103 = {k / 103 * 100:.1f}%")
print("   responders already classified as (minimally) conscious at the bedside: (32+26+17)/103 = %.1f%%" % (75 / 103 * 100))

print()
print("9. What the article's own two interpretive claims imply jointly (arithmetic; assumptions stated)")
print("   Claim A (Methods > Assessments p2): positives in the no-observable-response group are 'specific'.")
print("   Claim B (Discussion p3): the tasks are hard; only 38% of visible command-followers respond on imaging.")
print("   If sensitivity in covert command-followers equals the 43/112 seen in visible command-followers and")
print("   per-participant false-positive probability is fp, the implied share of the 241 who can follow commands is")
print("   pi = (60/241 - fp) / (43/112 - fp):")
p_obs, se = 60 / 241, 43 / 112
for label, fp in (("fp = 0 (perfect specificity)", 0.0),
                  ("fp = 0.066 (5% per technique, either-technique rule, observed allocation)", (162 * 0.05 + 79 * (1 - 0.95 ** 2)) / 241),
                  ("fp = 0.10", 0.10), ("fp = 0.15", 0.15), ("fp = 0.20", 0.20), ("fp = 0.249 (all positives false)", p_obs)):
    pi = (p_obs - fp) / (se - fp)
    print(f"     {label:75} pi = {pi:5.2f}  -> {pi * 241:5.0f} of 241; true positives among the 60: {pi * se * 241:4.0f}; false positives: {(1 - pi) * fp * 241:4.0f}")
print("   Same calculation within technique strata (so that technique allocation does not drive it), fp = 0:")
print(f"     single technique: (24/162)/(18/69) = {(24 / 162) / (18 / 69):.2f}")
s_or = 1 - (1 - 25 / 43) ** 0.5
s_nor = 1 - (1 - 36 / 79) ** 0.5
print(f"     both techniques, per-technique rates under independence: {s_nor:.3f}/{s_or:.3f} = {s_nor / s_or:.2f}")
print("   Coma or vegetative state alone, fp = 0: (28/140)/(43/112) = %.2f" % ((28 / 140) / se))
print("   Expected fMRI-vs-EEG kappa in the both-technique no-observable-response subgroup if fp = 0, the two techniques")
pi_b = s_nor / s_or
pm = pi_b * s_or
pboth = pi_b * s_or ** 2
kap = (pboth - pm * pm) / (pm * (1 - pm))
print(f"   are conditionally independent and each has the per-technique sensitivity seen in visible command-followers ({s_or:.3f}):")
print(f"     share able = {pi_b:.2f}; P(positive on a technique) = {pm:.3f}; P(both) = {pboth:.3f}; kappa = {kap:.2f}; expected double positives = {79 * pboth:.1f} of 79")

print()
print("10. How sharply can a kappa near 0.03 be told apart from other values with these sample sizes")
print("    Under independence the large-sample standard error of kappa for a 2x2 table is about 1/sqrt(n):")
for n, lab in ((79, 'no observable response, both techniques'), (43, 'observable response, both techniques'), (122, 'pooled')):
    se_k = 1 / n ** 0.5
    print(f"    n = {n:3d} ({lab}): standard error about {se_k:.3f}; 0.03 +/- 1.96 SE = {0.03 - 1.96 * se_k:.2f} to {0.03 + 1.96 * se_k:.2f}")
print("    So a kappa of 0.12 (specific tests, low sensitivity, about three quarters able) is not separable from 0.03 at n = 79,")
print("    while kappa of 0.29 or more (specific tests with 60% or fewer able) lies outside that range.")

print()
print("11. Simple multiplicity check on the 14 unadjusted comparisons in the report's comparison table")
ps = {'no observable vs observable': 0.009426, 'stratified by technique': 0.02202, 'coma/VS vs MCS-minus': 0.03849,
      'MCS-minus vs MCS-plus': 0.7689, 'MCS-plus vs emerged': 0.1354, 'trend over four categories': 0.0004857,
      'both vs one technique (no observable)': 2.184e-07, 'both vs one technique (observable)': 0.0006935,
      'fMRI only vs EEG only': 0.3702, '>=28 vs <28 days (no observable)': 0.0538, '>=28 vs <28 days (observable)': 0.1022,
      'trauma vs non-trauma': 0.0002854, 'cardiac arrest vs others': 0.005893, 'technique allocation by group': 0.2801}
cut = 0.05 / len(ps)
print(f"    {len(ps)} comparisons; equal-split threshold 0.05/{len(ps)} = {cut:.4f}")
for k, v in sorted(ps.items(), key=lambda kv: kv[1]):
    print(f"    {k:42} P = {v:.3g}  {'below' if v < cut else 'not below'} the split threshold")
