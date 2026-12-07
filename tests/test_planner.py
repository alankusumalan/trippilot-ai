
import unittest

from planner import build_prompt, rupiah, validate_trip


TRIP = {
    "destination": "Yogyakarta",
    "start_date": "2027-01-10",
    "days": 3,
    "people": 2,
    "budget": 3_000_000,
    "style": "Hemat",
    "transport": "Transportasi umum",
    "interests": ["Alam", "Kuliner"],
    "notes": "Hindari malam",
}


class PlannerTests(unittest.TestCase):

    def test_rupiah_format(self):
        self.assertEqual(
            rupiah(1_500_000),
            "Rp1.500.000"
        )

    def test_valid_trip(self):
        self.assertEqual(
            validate_trip(TRIP),
            []
        )

    def test_blank_destination(self):
        invalid = {
            **TRIP,
            "destination": "  "
        }
        self.assertIn(
            "Destinasi tidak boleh kosong.",
            validate_trip(invalid)
        )

    def test_low_budget(self):
        invalid = {
            **TRIP,
            "budget": 50_000
        }
        self.assertTrue(validate_trip(invalid))

    def test_prompt_contains_budget_and_dates(self):
        prompt = build_prompt(TRIP)
        self.assertIn("Rp3.000.000", prompt)
        self.assertIn("2027-01-10", prompt)
        self.assertIn("Transportasi umum", prompt)


if __name__ == "__main__":
    unittest.main()
