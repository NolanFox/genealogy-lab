"""Mutation checks and a counterexample for the Buki subtotals."""
import unittest
from check import HERE, RELIEF, ladyzhinka, read, recount, one_row_options, total, pair


class AuditTest(unittest.TestCase):
    def setUp(self):
        self.rows = read(HERE / "counts.tsv")
        self.controls = read(HERE / "subtotals.tsv")
        self.buki = read(RELIEF / "buki.tsv")

    def run_audit(self):
        return recount(self.rows, self.controls, self.buki)

    def test_order_does_not_identify_a_person(self):
        snapshot = self.run_audit()
        self.rows.reverse()
        self.assertEqual(self.run_audit(), snapshot)

    def test_copying_a_row_over_another(self):
        self.rows[9] = self.rows[8]
        with self.assertRaisesRegex(ValueError, "exactly once"):
            self.run_audit()

    def test_switching_columns_leaves_totals_unchanged(self):
        self.rows[200].update(review_m="2", review_f="6")
        with self.assertRaisesRegex(ValueError, "12L"):
            self.run_audit()

    def test_invented_subtotal(self):
        clipped = next(r for r in self.controls if r["status"] == "clipped")
        clipped.update(status="legible", clerk_m="65", clerk_f="78")
        with self.assertRaises(ValueError):
            self.run_audit()

    def test_collapsing_ladyzhinka_sides(self):
        rows = read(RELIEF / "ladyzhinka.tsv")
        next(r for r in rows if r["id"] == "656-149")["side"] = "L"
        with self.assertRaises(ValueError):
            ladyzhinka(rows)

    def test_a_balanced_page_does_not_locate_the_error(self):
        rows = {int(r["row"]): pair(r, "first") for r in self.rows
                if r["pdf"] == "12" and r["side"] == "L"}
        self.assertEqual(total(rows), (71, 87))
        options = one_row_options(rows, (76, 82))
        self.assertEqual(len(options), 6)
        self.assertEqual({n: p for n, p in options.items() if min(p) > 0},
                         {196: (7, 1), 201: (6, 2)})
        for n, replacement in options.items():
            self.assertEqual(sum(rows[n]), sum(replacement))
            self.assertEqual(total({**rows, n: replacement}), (76, 82))


if __name__ == "__main__":
    unittest.main()
