"""Exercise the proposed ten-image eligibility screen on invented cases only.

Run with Python 3.12. No files, network or patient data. The result is a
classification of individual opportunities, never a site-wide verdict.
"""
from dataclasses import dataclass, replace
from itertools import product
import unittest


@dataclass(frozen=True)
class Example:
    """One event. None means that the corresponding fact is unknown."""
    in_scope: bool | None = True        # preselected adult in-hospital survivor
    index_event: bool | None = True     # selected without knowing outcome
    display_during_cpr: bool | None = True
    concealment_intact: bool | None = True
    completed: bool | None = True
    protocol_met: bool | None = True    # consent, draw, shuffle, masking, lock
    target: int | None = 7              # option ID, not screen position
    first_choice: int | None = 7


def classify(x):
    """Establish eligibility before looking up the correctness of a choice."""
    if x.in_scope is False:
        return "outside protocol"
    if x.index_event is False:
        return "repeat"
    if x.display_during_cpr is False:
        return "no display"
    if x.concealment_intact is False or x.protocol_met is False:
        return "invalid"
    if x.completed is False:
        return "no response"
    if None in (x.in_scope, x.index_event, x.display_during_cpr,
                x.concealment_intact, x.protocol_met, x.completed):
        return "unresolved"
    if any(type(v) is not int or not 1 <= v <= 10
           for v in (x.target, x.first_choice)):
        return "unscorable"
    return "hit" if x.target == x.first_choice else "miss"


class Examples(unittest.TestCase):
    def test_completed_choices(self):
        for key, answer in product(range(1, 11), repeat=2):
            expected = "hit" if key == answer else "miss"
            self.assertEqual(classify(Example(target=key, first_choice=answer)), expected)

    def test_failed_and_missing_conditions_are_symmetric(self):
        reasons = dict(in_scope="outside protocol", index_event="repeat",
                       display_during_cpr="no display", concealment_intact="invalid",
                       completed="no response", protocol_met="invalid")
        for answer in (7, 2):
            for field, reason in reasons.items():
                x = Example(first_choice=answer)
                with self.subTest(field=field, answer=answer):
                    self.assertEqual(classify(replace(x, **{field: False})), reason)
                    self.assertEqual(classify(replace(x, **{field: None})), "unresolved")

    def test_bad_keys_and_answers_cannot_turn_into_misses(self):
        for v in (None, 0, 11, True, "7"):
            self.assertEqual(classify(Example(target=v)), "unscorable")
            self.assertEqual(classify(Example(first_choice=v)), "unscorable")

    def test_a_repeat_cannot_replace_a_missing_index_response(self):
        events = [Example(completed=False, first_choice=None), Example(index_event=False)]
        self.assertEqual(list(map(classify, events)), ["no response", "repeat"])


if __name__ == "__main__":
    unittest.main()
