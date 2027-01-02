"""Ordinary bodies found indoors, by time since death and decay score.

Rows are taken from supplementary file 1 of Ceciliason and colleagues (2021),
as extracted by calc/extract/ceciliason_rows.py: every body dead 8 days or more.
"""

import json
import math

# r-ceciliason-indoor-scores-by-time: (days since death, days in the morgue,
# total body score on the paper's scale from 0 to 32, age) for the 53 bodies
# dead 8 days or more, out of 412.
BODIES = [
    (8, 3, 3, 77), (8, 3, 9, 73), (8, 4, 4.5, 21), (8, 5, 4.75, 63),
    (8, 5, 10.5, 60), (8, 6, 5, 74), (8, 6, 6.5, 57), (9, 2, 3.75, 30),
    (9, 2, 4.5, 71), (9, 5, 3.5, 41), (10, 2, 7, 60), (10, 3, 3.5, 62),
    (10, 4, 9.5, 30), (10, 5, 7.5, 65), (10, 8, 6, 63), (10, 8, 9, 55),
    (11, 2, 9, 63), (11, 3, 8.5, 61), (11, 4, 7.25, 79), (11, 4, 10, 68),
    (11, 5, 10, 68), (12, 2, 5.75, 64), (12, 2, 6, 73), (12, 5, 6.5, 69),
    (13, 2, 3, 56), (13, 2, 4.75, 67), (13, 4, 7.5, 74), (13, 5, 2.5, 71),
    (14, 2, 2.5, 51), (14, 3, 6, 60), (14, 3, 7, 75), (14, 3, 12, 69),
    (14, 6, 6.5, 76), (14, 7, 13, 31), (15, 4, 11.25, 75), (16, 4, 3, 78),
    (16, 4, 3, 94), (16, 5, 9.25, 76), (17, 2, 8, 60), (17, 4, 11, 85),
    (18, 4, 14.5, 46), (20, 4, 6.5, 74), (21, 2, 5.5, 88), (21, 5, 11.25, 52),
    (23, 3, 10.5, 88), (25, 3, 12.75, 65), (27, 5, 2.5, 56), (27, 5, 12.75, 73),
    (30, 3, 12, 72), (34, 4, 9.5, 62), (38, 3, 10.5, 78), (52, 4, 10.5, 71),
    (106, 4, 18, 64),
]

# r-ceciliason-indoor-412-cases: stage bands the paper gives for its scores, and the room temperature.
EARLY_MAX = 8.0        # early decay: scores of 1 to 8
BLOATING_MAX = 13.0    # bloating stage: about 10 to 13
ROOM_TEMP = 21.0
MORGUE_TEMP = 5.0

# r-smith-megyesi-corrected-model: log10(ADD) = A * score**2 + B, interval at plus or minus T * SIGMA.
A = 0.00155
B = 1.81
SIGMA = 0.201
T = 2.00
SCALE_OFFSET = 3.0  # the Swedish scale read as the model's scale lowered by three

THRESHOLDS = [8, 12, 14, 27, 30, 37]


def lowest_score_in_interval(add):
    x = (math.log10(add) - T * SIGMA - B) / A
    return max(3.0, math.sqrt(x)) if x > 0 else 3.0


def below_interval(body, offset):
    days, morgue, score, _ = body
    add = days * ROOM_TEMP + morgue * MORGUE_TEMP
    return score + offset < lowest_score_in_interval(add)


if __name__ == "__main__":
    out = {"bodies_dead_8_days_or_more": len(BODIES)}
    for t in THRESHOLDS:
        group = [b for b in BODIES if b[0] >= t]
        scores = sorted(b[2] for b in group)
        out["n_%dd" % t] = len(group)
        out["n_%dd_score_zero" % t] = sum(1 for s in scores if s == 0)
        out["n_%dd_early_or_less" % t] = sum(1 for s in scores if s <= EARLY_MAX)
        out["n_%dd_score_10_or_less" % t] = sum(1 for s in scores if s <= 10)
        out["n_%dd_at_or_before_bloating" % t] = sum(1 for s in scores if s <= BLOATING_MAX)
        out["n_%dd_below_model_interval" % t] = sum(1 for b in group if below_interval(b, SCALE_OFFSET))
        out["n_%dd_below_model_interval_no_shift" % t] = sum(1 for b in group if below_interval(b, 0.0))
    old = [b for b in BODIES if b[3] >= 75]
    out["n_8d_aged_75_or_more"] = len(old)
    out["n_14d_aged_75_or_more"] = sum(1 for b in old if b[0] >= 14)
    out["n_14d_aged_75_or_more_at_or_before_bloating"] = sum(1 for b in old if b[0] >= 14 and b[2] <= BLOATING_MAX)
    out["n_14d_aged_75_or_more_early_or_less"] = sum(1 for b in old if b[0] >= 14 and b[2] <= EARLY_MAX)
    out["scores_27d"] = sorted(b[2] for b in BODIES if b[0] >= 27)
    print(json.dumps(out, sort_keys=True))
