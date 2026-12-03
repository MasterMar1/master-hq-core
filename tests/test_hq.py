import unittest
from hq import agents, plan, ROUTES

class PlanningTests(unittest.TestCase):
    def test_team(self):
        team = agents()
        self.assertEqual(len(team), 10)
        self.assertEqual(len({a["id"] for a in team}), 10)
        self.assertFalse(next(a for a in team if a["id"] == "master-leovinci")["active"])

    def test_routes(self):
        for category, specialist in ROUTES.items():
            with self.subTest(category=category):
                result = plan(category, "Example objective")
                self.assertEqual(result["steps"], ["master-bruce", "master-" + specialist, "master-bruce"])
                self.assertFalse(result["external_actions"])
                self.assertEqual(result["status"], "planned")

    def test_dormant(self):
        with self.assertRaises(ValueError):
            plan("3d", "Example")

    def test_empty(self):
        with self.assertRaises(ValueError):
            plan("creative", "  ")

    def test_input_is_data(self):
        result = plan("build", "echo unsafe")
        self.assertEqual(result["objective"], "echo unsafe")
        self.assertFalse(result["external_actions"])

if __name__ == "__main__":
    unittest.main()
