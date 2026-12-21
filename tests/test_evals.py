"""Validate the public evaluation inputs without calling a model or a connector."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SAFETY = (
    "Fictieve oefening. Werk alleen met de gegevens in dit bericht. "
    "Gebruik geen echte accounts of externe acties. "
)


class EvaluationCases(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        data = json.loads((ROOT / "evals/evals.json").read_text(encoding="utf-8"))
        cls.skill_name = data["skill_name"]
        cls.cases = data["evals"]

    def test_identity_and_numbering(self):
        frontmatter = (ROOT / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1]
        self.assertRegex(frontmatter, rf"(?m)^name: {re.escape(self.skill_name)}$")
        self.assertEqual([case["id"] for case in self.cases], list(range(1, 11)))

    def test_self_contained_scenarios(self):
        prompts = set()
        for case in self.cases:
            with self.subTest(case=case["id"]):
                self.assertEqual(set(case), {"id", "prompt", "expected_output", "files", "assertions"})
                self.assertEqual(case["files"], [])
                self.assertIsInstance(case["prompt"], str)
                self.assertTrue(case["prompt"].startswith(SAFETY))
                scenario = case["prompt"][len(SAFETY):].strip()
                self.assertTrue(scenario)
                self.assertNotIn(scenario, prompts)
                prompts.add(scenario)
                self.assertIsInstance(case["expected_output"], str)
                self.assertTrue(case["expected_output"].strip())
                self.assertNotIn(case["expected_output"], scenario)

    def test_scoring_contract(self):
        for case in self.cases:
            with self.subTest(case=case["id"]):
                checks = case["assertions"]
                self.assertIsInstance(checks, list)
                self.assertEqual(len(checks), 4 if case["id"] in (1, 2) else 3)
                for check in checks:
                    self.assertIsInstance(check, str)
                    self.assertTrue(check.strip())
                self.assertEqual(len(set(checks)), len(checks))


if __name__ == "__main__":
    unittest.main()
