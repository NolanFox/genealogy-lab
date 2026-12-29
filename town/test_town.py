"""Run with python3 -B -m unittest -v test_town from this directory."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import town

HERE = Path(__file__).resolve().parent
PAIR = ("Roll:1:4", "Guests:2:7")
HEADER = "book page row column field reader literal english\n"


def output(path, pair=None, seed=1):
    stream = StringIO()
    with redirect_stdout(stream):
        town.compare(path, pair, seed)
    return stream.getvalue()


class TownTest(unittest.TestCase):
    def fixture(self, lines, titles=None):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        data = Path(temp.name)
        text = HEADER + "\n".join(lines)
        (data / "readings.tsv").write_text(text.replace(" ", "\t"), encoding="utf-8-sig")
        if titles is not None:
            (data / "titles.tsv").write_text("item\ttitle\n" + titles, encoding="utf-8")
        return data

    def test_reordered_and_missing_readings(self):
        report = output(HERE)
        self.assertIn("2 rows, 14 cells, 12 agreements, 2 to review", report)
        self.assertIn("Review Roll:1:4:6 trade  A: Ткачиха / Weaver  B: Прачка / Laundress", report)
        self.assertIn("Review Roll:1:4:7 note  A: [?] / [?]  B: missing", report)
        self.assertEqual(report.count("Spot-check"), 1)
        self.assertEqual(report, output(HERE))

    def test_variant_search_counts_each_item_once(self):
        report = output(HERE)
        self.assertIn("Нивво (Guests:2:7:1 A, Guests:2:7:1 B) -> F17, F34", report)
        self.assertIn("Нивву (Roll:1:4:1 A, Roll:1:4:1 B) -> F34", report)
        self.assertIn("2 distinct leads in 3 local titles", report)
        self.assertNotIn("F56", report)

    def test_candidate_is_reversible(self):
        before = {p: p.read_bytes() for p in HERE.glob("*.tsv")}
        original = output(HERE)
        report = output(HERE, PAIR)
        self.assertIn("age: 60 | 62", report)
        self.assertIn("birth_district: Amber | Amber", report)
        self.assertIn("birth_town: — | Copper Gate", report)
        self.assertIn("Only Guests:2:7 gives birth_town = Copper Gate", report)
        self.assertNotIn("gives trade", report)
        self.assertNotIn("Candidate", original)
        self.assertEqual(original, output(HERE))
        self.assertEqual(before, {p: p.read_bytes() for p in HERE.glob("*.tsv")})

    def test_two_matching_guesses_and_different_translations_stay_open(self):
        data = self.fixture(["R 1 1 1 name A [Ни] Ni", "R 1 1 1 name B [Ни] Ni",
                             "R 1 2 1 home A Сад Orchard", "R 1 2 1 home B Сад Garden"])
        report = output(data, ("R:1:1", "R:1:2"))
        self.assertIn("0 agreements, 2 to review", report)
        self.assertNotIn("Spot-check", report)
        self.assertNotIn("[Ни] (", report)
        self.assertNotIn(" gives ", report)

    def test_disputed_spellings_keep_their_reader(self):
        data = self.fixture(["R 1 1 1 surname A Нивво Nivvo", "R 1 1 1 surname B Нивву Nivvu"],
                            "1\tНИВВО\n1\tНИВВО\n")
        report = output(data)
        self.assertIn("Нивво (R:1:1:1 A) -> 1", report)
        self.assertIn("Нивву (R:1:1:1 B) -> no local hit", report)
        self.assertIn("0 agreements, 1 to review", report)

    def test_no_catalogue(self):
        report = output(self.fixture(["R 1 1 1 surname B Нивво Nivvo"]))
        self.assertIn("Нивво (R:1:1:1 B)", report)
        self.assertIn("No titles supplied", report)

    def test_ambiguous_inputs_are_rejected(self):
        first = "R 1 1 1 age A 7 7"
        for line in (first, "R 1 1 1 year B 7 7", "R 1 1 2 age B 7 7",
                     "R 1 1 1 age C 7 7", "R 1 1 1 age B 7", "R:1 1 1 1 age B 7 7"):
            with self.subTest(line=line), self.assertRaises(ValueError):
                output(self.fixture([first, line]))
        with self.assertRaises(ValueError):
            output(self.fixture([first], "1\tX\n1\tY\n"))

    def test_unknown_or_repeated_rows(self):
        for other in (PAIR[0], "Absent:1:1"):
            with self.subTest(other=other), self.assertRaises(ValueError):
                output(HERE, (PAIR[0], other))


if __name__ == "__main__":
    unittest.main()
