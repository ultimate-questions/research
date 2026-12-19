#!/usr/bin/env python3
"""Count occurrences of terms in the extracted text of the Supplementary Appendix and of both main-text versions.
Usage: python3 -I supp_term_counts.py <supp text> <v1 text> <v2 text>"""
import sys, re
names = ['supplement v1 (21 pages)', 'main text v1', 'main text v2']
texts = []
for p in sys.argv[1:4]:
    t = open(p, encoding='utf-8').read()
    if 'REF R1:' in t:
        body = [l for l in t.split('\n') if l.startswith('[') or l.startswith('  ROW') or l.startswith('  FOOT') or l.startswith('## FIG')]
        t = '\n'.join(body)
    texts.append(t.lower())
terms = ['healthy', 'control', 'threshold', 'cutoff', 'cut-point', 'p value', 'p <', 'p<', 'alpha', 'permutation', 'false', 'specific', 'sensitiv',
         'bonferroni', 'false discovery', 'corrected', 'correction', 'session', 'first assessment', 'best performance', 'best response', 'highest level',
         'sedat', 'aphasi', 'hearing', 'screening log', 'prospective', 'consecutive', 'convenience', 'unable to determine', 'blind', 'masked', 'unaware', 'figure 2', 'figure s6', 'figures s4, s5, and s6',
         'death', ' died', 'mortality', 'withdrawal of life', 'life-sustaining', 'brain death', 'follow-up', 'surviv']
print('%-28s %s' % ('term', ' | '.join('%-24s' % n for n in names)))
for term in terms:
    print('%-28s %s' % (term, ' | '.join('%-24d' % t.count(term) for t in texts)))
