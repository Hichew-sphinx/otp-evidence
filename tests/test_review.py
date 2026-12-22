"""Regression and counterfactual tests on the annotated casebook."""
import unittest
from review import ROOT, classify, read_csv, example


class Review(unittest.TestCase):
    def setUp(self):
        self.rows = read_csv(ROOT / "data/observations.csv")

    def grades(self, *drop):
        rows = [r for r in self.rows if r["id"] not in drop]
        return {p: g for p, g, _ in classify(rows)}

    def test_expected_matrix(self):
        expected = read_csv(ROOT / "data/expected.csv")
        self.assertEqual(self.grades(), {r["pattern"]: r["grade"] for r in expected})

    def test_order_independent(self):
        self.assertEqual(classify(self.rows), classify(self.rows[::-1]))

    def test_missing_start(self):
        result = self.grades("R05")
        self.assertEqual((result["P1"], result["P3"]), ("C", "C"))

    def test_receiver_without_message(self):
        self.assertEqual(self.grades("R10")["P5"], "C")

    def test_split_context(self):
        # A synthetic reassignment models two disjoint excerpts.
        self.rows[9]["source"] = "N01"
        self.assertEqual(self.grades()["P5"], "C")

    def test_token_alone(self):
        self.assertEqual(self.grades("R12")["P6"], "C")

    def test_hash_read_is_only_a_candidate(self):
        self.assertEqual(self.grades("R19")["P12"], "C")

    def test_definition_is_insufficient(self):
        self.assertEqual(self.grades("R03")["P2"], "D")

    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError):
            classify(self.rows + self.rows[:1])

    def test_invalid_context(self):
        self.rows[0]["context"] = "typo"
        with self.assertRaises(ValueError):
            classify(self.rows)

    def test_missing_pattern(self):
        with self.assertRaises(ValueError):
            self.grades("R14")

    def test_public_vector(self):
        size, value = example()
        self.assertEqual(size, 32)
        self.assertEqual(len(value), 44)
        self.assertEqual(value, "ungWv48Bz+pBQUDeXa4iI7ADYaOWF3qctBD/YfIAFa0=")


if __name__ == "__main__":
    unittest.main()
