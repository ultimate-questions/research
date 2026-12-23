"""What can marginals alone identify in the elective arrest study?"""

import json

# r-dhca-interviews, Results. Correct guessers are a subset of interviewees.
PATIENTS = 36
TABLETS = 29
INTERVIEWS = 35
CORRECT = 3


def feasible_counts():
    """Assign tablet successes to three disjoint groups with known sizes."""
    for correct in range(CORRECT + 1):
        for other in range(INTERVIEWS - CORRECT + 1):
            outside = TABLETS - correct - other
            if 0 <= outside <= PATIENTS - INTERVIEWS:
                yield correct + other, correct


if __name__ == "__main__":
    interviewed, guessed = zip(*feasible_counts())
    print(json.dumps({
        "min_interviewed_with_tablet": min(interviewed),
        "max_interviewed_with_tablet": max(interviewed),
        "min_correct_with_tablet": min(guessed),
        "max_correct_with_tablet": max(guessed),
    }))
