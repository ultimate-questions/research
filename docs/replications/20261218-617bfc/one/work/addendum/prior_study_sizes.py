#!/usr/bin/env python3
"""Compare the numbers of participants that Figure S1 (supplement, version 1, page 3) attributes to earlier publications
with the patient sample sizes that those publications report in text I could open.
Usage: python3 -I prior_study_sizes.py <validation_abstracts.txt> <PMC9476646.txt> <supp page 3 text>
Each sample size is accepted only if the quoted string is found in the opened file (the line number is printed)."""
import sys, re
abst, lancetneurol, supp3 = sys.argv[1:4]
def find(path, needle):
    for i, line in enumerate(open(path, encoding='utf-8'), 1):
        if needle in line:
            return i
    return None
# (label, supplementary reference number, Figure S1 components, file, quoted string, sample size of patients)
rows = [
 ('N Engl J Med 2010 (fMRI)', 8, {'Cambridge': 29, 'Liege acute': 4, 'Liege chronic': 14}, abst, 'a study involving 54 patients with disorders of consciousness', 54),
 ('Lancet 2011 (EEG)', 11, {'Cambridge': 9, 'Liege acute': 2, 'Liege chronic': 24}, abst, 'We assessed 16 patients diagnosed in the vegetative state, and 12 healthy controls', 16),
 ('Brain 2017 (fMRI and EEG, acute)', 1, {'Massachusetts General': 15}, abst, 'We prospectively enrolled 16 patients admitted to the intensive care unit', 16),
 ('Brain 2018 (EEG)', 6, {'Weill Cornell': 19}, abst, '21 of 28 patients with severe brain injury', 28),
 ('Brain 2011 (fMRI)', 4, {'Weill Cornell': 1}, abst, 'We studied seven severely brain-injured patients', 7),
 ('Clin Neurophysiol 2011 (EEG)', 3, {'Weill Cornell': 2}, abst, 'healthy controls and three patients with severe brain injury', 3),
 ('Lancet Neurol 2022 (EEG, acute)', 2, {'Columbia': 27}, lancetneurol, '193 of 598 patients with acute brain injury that were screened met criteria', 193),
]
# confirm the Figure S1 components appear on the page text (digits only; names are not printed here)
page = open(supp3, encoding='utf-8').read()
flat = re.sub(r'\s+', ' ', page)
print('Figure S1 components attributed to earlier publications against the size of those publications')
print('%-34s %-8s %-46s %-6s %-8s %s' % ('earlier publication', 'supp ref', 'Figure S1 components', 'sum', 'size', 'result'))
bad = 0
for label, ref, comp, path, needle, size in rows:
    ln = find(path, needle)
    tot = sum(comp.values())
    ok = (ln is not None) and tot <= size
    if not ok: bad += 1
    print('%-34s %-8d %-46s %-6d %-8s %s   [quoted string found at line %s of %s]' % (
        label, ref, '; '.join('%s %d' % kv for kv in comp.items()), tot, size,
        'within the sample' if ok else 'EXCEEDS the sample', ln, path.split('/')[-1]))
print('rows that do not reconcile: %d' % bad)
for n in ('N=9', 'N=2 in', 'N=24 in', 'N=29', 'N=27', 'N=15', 'N=19'):
    print('  component string %-8s on supplement page 3: %s' % (n, 'found' if n in flat else 'NOT FOUND'))
ln = find(lancetneurol, 'CMD was seen in 27 (14%) patients')
print('Lancet Neurol 2022, "CMD was seen in 27 (14%%) patients": line %s. Figure S1 attributes 27 Columbia participants to that study;' % ln)
print('  Table S7 gives 6 positives among all 39 Columbia participants, so at most 6 of those 27 participants are classified positive in the pooled analysis.')
print('  Whether the two sets of 27 overlap is not reported.')
print('  27 of 193 = %.1f%% of that cohort is in the pooled sample.' % (100 * 27 / 193))
ln = find(abst, 'had brain activation detected by EEG')
print('N Engl J Med 2019 (method reference for Columbia and Paris EEG): rate line %s of %s' % (ln, abst.split('/')[-1]))
