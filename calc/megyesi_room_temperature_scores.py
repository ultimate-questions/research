"""What two published models give for a body kept indoors at room temperature.

Summed temperature is days times the mean room temperature in degrees Celsius,
counted from death, with nothing subtracted.
"""

import json
import math

# r-smith-megyesi-corrected-model: log10(ADD) = A * score**2 + B, residual
# standard deviation SIGMA, 95% prediction interval at plus or minus T * SIGMA.
A = 0.00155
B = 1.81
SIGMA = 0.201
T = 2.00
SCORE_MIN = 3.0  # lowest value of the Total Body Score
# Same record, Table 1 of the source: upper end of the printed 95% interval, which
# includes the uncertainty of the fitted line, for scores of 19 and 20.
TABLE_UPPER_19 = 594.0
TABLE_UPPER_20 = 683.0

# r-gelderman-dutch-decay-series, indoor formulas on a scale from 3 to 18:
# days = 10 ** (G_PMI_A + G_PMI_B * score), ADD = 10 ** (G_ADD_A + G_ADD_B * score).
G_PMI_A, G_PMI_B = -1.18, 0.22
G_ADD_A, G_ADD_B = -0.05, 0.23

# r-ceciliason-indoor-412-cases: room temperature given as about 21 to 22 degrees,
# five bodies dead 30 days or more, highest score 18 on a scale that starts at 0.
SWEDEN_TEMP = 21.0
SWEDEN_DAYS = 30
SWEDEN_MAX_SCORE_FROM_ZERO = 18.0
SWEDEN_SECOND_SCORE_FROM_ZERO = 14.5
SWEDEN_TOP_BODY_DAYS = 106  # the body with the highest score, named in the paper's Discussion
SCALE_OFFSET = 3.0  # the scale from 0 to 32 read as the scale from 3 to 35 lowered by three

# r-tidwell-forensic-report-conditions and r-tidwell-forensic-report-timelines:
# mean indoor temperature and the days named in the report.
CASES = {
    "case1": (21.0, [12, 20, 37, 38]),
    "case2": (22.3, [8, 27]),
}


def central_score(add):
    """Score whose point estimate equals this summed temperature."""
    x = (math.log10(add) - B) / A
    return math.sqrt(x) if x > 0 else SCORE_MIN


def lowest_score_in_interval(add):
    """Lowest score whose 95% prediction interval still reaches this sum."""
    x = (math.log10(add) - T * SIGMA - B) / A
    return max(SCORE_MIN, math.sqrt(x)) if x > 0 else SCORE_MIN


def dutch_score_from_days(days):
    return (math.log10(days) - G_PMI_A) / G_PMI_B


def dutch_score_from_add(add):
    return (math.log10(add) - G_ADD_A) / G_ADD_B


if __name__ == "__main__":
    out = {}
    month_add = SWEDEN_DAYS * SWEDEN_TEMP
    out["add_30d_21c"] = round(month_add, 1)
    out["central_score_30d_21c"] = round(central_score(month_add), 2)
    out["lower_score_30d_21c"] = round(lowest_score_in_interval(month_add), 2)
    out["lower_score_30d_21c_on_scale_from_zero"] = round(lowest_score_in_interval(month_add) - SCALE_OFFSET, 2)
    out["sweden_max_score_on_scale_from_three"] = SWEDEN_MAX_SCORE_FROM_ZERO + SCALE_OFFSET
    out["interval_factor"] = round(10 ** (T * SIGMA), 2)
    # the same crossing read from the source's printed table, by interpolation on the log of the upper end
    frac = (math.log10(month_add) - math.log10(TABLE_UPPER_19)) / (math.log10(TABLE_UPPER_20) - math.log10(TABLE_UPPER_19))
    out["lower_score_30d_21c_by_table"] = round(19 + frac, 2)
    # summed temperature below which the second-highest Swedish body would be inside the interval
    second = SWEDEN_SECOND_SCORE_FROM_ZERO + SCALE_OFFSET
    out["add_where_second_highest_enters_interval"] = round(10 ** (A * second ** 2 + B + T * SIGMA), 0)
    # the highest-scoring Swedish body: its own summed temperature and the lowest score in the interval there
    top_add = SWEDEN_TOP_BODY_DAYS * SWEDEN_TEMP
    out["top_body_add"] = round(top_add, 1)
    out["top_body_lowest_score_in_interval_on_scale_from_zero"] = round(lowest_score_in_interval(top_add) - SCALE_OFFSET, 2)
    # summed temperature above which the highest Swedish body is below the interval
    top = SWEDEN_MAX_SCORE_FROM_ZERO + SCALE_OFFSET
    out["add_where_highest_leaves_interval"] = round(10 ** (A * top ** 2 + B + T * SIGMA), 0)
    out["lower_score_30d_18c"] = round(lowest_score_in_interval(SWEDEN_DAYS * 18.0), 2)  # lower end of the typical range
    for name, (temp, days_list) in CASES.items():
        for days in days_list:
            add = days * temp
            key = "%s_day%d" % (name, days)
            out[key + "_add"] = round(add, 1)
            out[key + "_megyesi_central"] = round(central_score(add), 2)
            out[key + "_megyesi_lowest_in_interval"] = round(lowest_score_in_interval(add), 2)
            out[key + "_dutch_score_from_days"] = round(dutch_score_from_days(days), 2)
            out[key + "_dutch_score_from_add"] = round(dutch_score_from_add(add), 2)
    print(json.dumps(out, sort_keys=True))
