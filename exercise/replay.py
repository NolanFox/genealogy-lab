"""Run python3 replay.py for the example or python3 -m unittest -v replay for tests.

All records are invented. In year 731 of the Orru calendar, household QZ of
the Cloud Orchard lists head Vezzu and a child aged 12, named Nivvu or Nivvo.
An index copies the household roll. A separate school tally reports age 12.
A wider view changes the reading in the relationship column to ward.
The example tests how a change propagates. Parentage and handwriting accuracy remain open.
"""

import unittest
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Record:
    text: str
    depends: tuple = ()
    status: str = "RECORDED"


# A transcription and its index have the same origin, even if their text differs.
ORIGIN = {"roll": "roll", "index": "roll", "school": "school"}


def corroborated(sources):
    """Count origins of already matched, agreeing observations in this fixture."""
    return len({ORIGIN[s] for s in sources}) >= 2


def initial():
    return {
        "role": Record("daughter"),
        "name": Record("Nivvu or Nivvo", status="HOLD"),
        "age": Record("12", status="SUPPORTED" if corroborated(["roll", "school"]) else "HOLD"),
        "relationship": Record("Vezzu is listed as a parent", ("role",), "PROVISIONAL"),
        "claim": Record("A parent and child lived together", ("relationship",), "PROVISIONAL"),
        "story": Record("Vezzu lived here with a twelve-year-old daughter.", ("claim", "age"), "DRAFT"),
        "age_note": Record("The child was twelve.", ("age",), "DRAFT"),
    }


def correct(before, field, reading):
    """Create a new snapshot. Keep the previous snapshot and all dependent text."""
    old = before[field]
    reading = reading.strip()
    if old.depends or old.status != "RECORDED" or not reading or reading == old.text:
        raise ValueError("Expected a changed, resolved source reading")
    after = dict(before)
    after[field] = replace(old, text=reading)
    changed = {field}
    while True:
        affected = {key for key, row in before.items()
                    if key not in changed and changed.intersection(row.depends)}
        if not affected:
            return after
        for key in affected:
            after[key] = replace(before[key], status="REVIEW")
        changed.update(affected)


class ReplayTests(unittest.TestCase):
    def test_reopen_exactly_the_dependent_branch(self):
        before = initial()
        after = correct(dict(reversed(list(before.items()))), "role", "ward")
        self.assertEqual({k for k, row in after.items() if row.status == "REVIEW"},
                         {"relationship", "claim", "story"})
        self.assertEqual(after["role"].text, "ward")
        for key in ("age", "age_note", "name"):
            self.assertEqual(after[key], before[key])
        self.assertEqual(after["name"].status, "HOLD")
        self.assertEqual(after["age"].status, "SUPPORTED")

    def test_keep_history_and_do_not_rewrite_the_story(self):
        before = initial()
        after = correct(before, "role", "ward")
        self.assertEqual(before, initial())
        for key in ("relationship", "claim", "story"):
            self.assertEqual(after[key].text, before[key].text)
            self.assertNotEqual(after[key].status, before[key].status)

    def test_copies_are_not_independent(self):
        self.assertFalse(corroborated(["roll", "index", "index"]))
        self.assertTrue(corroborated(["roll", "school"]))
        with self.assertRaises(KeyError):
            corroborated(["roll", "unknown"])

    def test_changed_registration_reading_keeps_the_separate_residence_claim(self):
        before = {
            "birth_note": Record("The child was born in Reed Market.", ("birth_claim",), "DRAFT"),
            "route_note": Record("Reed Market is a lead for the register.", ("registration",), "DRAFT"),
            "birth_claim": Record("Reed Market was the birthplace", ("registration",), "PROVISIONAL"),
            "registration": Record("born in Reed Market"),
            "residence_note": Record("The household lived at Seven Steps.", ("rent_roll",), "DRAFT"),
            "rent_roll": Record("Seven Steps", status="SUPPORTED"),
        }
        after = correct(before, "registration", "registered in Reed Market")
        self.assertEqual({key for key, row in after.items() if row.status == "REVIEW"},
                         {"birth_claim", "birth_note", "route_note"})
        self.assertEqual(after["registration"].text, "registered in Reed Market")
        self.assertEqual(before["registration"].text, "born in Reed Market")
        self.assertEqual(after["birth_note"].text, before["birth_note"].text)
        for key in ("rent_roll", "residence_note"):
            self.assertEqual(after[key], before[key])
        with self.assertRaises(ValueError):
            correct(before, "registration", " ")

    def test_successive_corrections_keep_both_branches_open(self):
        before = {
            "story": Record("The head lived there with a niece.", ("kinship", "residence"), "DRAFT"),
            "kinship": Record("The child was listed as a niece.", ("role",), "PROVISIONAL"),
            "residence": Record("The head lived at Lantern Crossing.", ("address",), "PROVISIONAL"),
            "role": Record("niece"),
            "address": Record("Lantern Crossing"),
            "date": Record("731-04", status="SUPPORTED"),
            "date_note": Record("The record dates to the fourth month.", ("date",), "DRAFT"),
        }
        first = correct(before, "role", "boarder")
        second = correct(first, "address", "Lantern Crossing annex")

        self.assertEqual({key for key, row in first.items() if row.status == "REVIEW"},
                         {"kinship", "story"})
        self.assertEqual({key for key, row in second.items() if row.status == "REVIEW"},
                         {"kinship", "residence", "story"})
        self.assertEqual(second["story"].text, before["story"].text)
        self.assertEqual(first["address"], before["address"])
        self.assertEqual(before["role"].text, "niece")
        for key in ("date", "date_note"):
            self.assertEqual(second[key], before[key])
        with self.assertRaises(ValueError):
            correct(first, "role", " boarder ")

    def test_no_guess_or_silent_rewrite(self):
        for field, reading in [("name", "Nivvo"), ("role", " "), ("role", " daughter "),
                               ("claim", "The family was unrelated")]:
            with self.subTest(field=field, reading=reading), self.assertRaises(ValueError):
                correct(initial(), field, reading)


if __name__ == "__main__":
    print("Fictional household QZ in year 731. The index copied the roll.")
    print("Roll and index independently confirm the relationship?", corroborated(["roll", "index"]))
    original = initial()
    revised = correct(original, "role", "ward")
    print("Wider view changed the recorded role from daughter to ward.")
    for key, row in revised.items():
        print(f"{key:14} {original[key].status:12} -> {row.status}")
    print("The old claims remain available for review. Parentage is unresolved.", flush=True)
    unittest.main(verbosity=2)
