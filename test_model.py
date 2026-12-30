"""Fast regression checks; run with python -m unittest test_model."""
import json
from pathlib import Path
import unittest


def load_model():
    notebook = json.loads(Path(__file__).with_name("Math_IA_Final.ipynb").read_text(encoding="utf-8"))
    scope = {}
    for cell in notebook["cells"]:
        if cell["cell_type"] != "code":
            continue
        source = "".join(cell["source"])
        exec(compile(source, "Math_IA_Final.ipynb", "exec"), scope)
        if "resource_after_probabilities" in scope:
            return scope
    raise AssertionError("Probability definitions not found in notebook")


class ModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = load_model()

    def test_victory_point_thresholds(self):
        points = self.model["victory_points"]
        self.assertEqual(points(self.model["START_STATE"]), 2)
        self.assertEqual(points((2, 1, 4, 1, 2, 0, 0)), 5)
        self.assertEqual(points((2, 1, 5, 1, 3, 0, 0)), 9)

    def test_resource_distribution_is_normalized_and_capped(self):
        distribution = self.model["resource_after_probabilities"]
        cap = self.model["MAX_RESOURCES"]
        for settlements, cities in [(2, 0), (1, 2), (5, 4)]:
            for held in range(cap + 1):
                with self.subTest(settlements=settlements, cities=cities, held=held):
                    probabilities = distribution(settlements, cities, held)
                    self.assertAlmostEqual(sum(probabilities.values()), 1.0, places=12)
                    self.assertTrue(all(held <= state <= cap for state in probabilities))
                    self.assertTrue(all(0 <= p <= 1 for p in probabilities.values()))
        self.assertEqual(distribution(2, 0, cap), {cap: 1.0})

    def test_cap_collects_poisson_tail(self):
        rate = self.model["RESOURCE_RATE"] * 2
        cap = self.model["MAX_RESOURCES"]
        p = self.model["resource_after_probabilities"](2, 0, cap - 1)
        zero_gain = self.model["poisson_pmf"](rate, 0)
        self.assertAlmostEqual(p[cap - 1], zero_gain)
        self.assertAlmostEqual(p[cap], 1 - zero_gain)


if __name__ == "__main__":
    unittest.main()
