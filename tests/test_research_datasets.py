from __future__ import annotations

import unittest

from scripts.validate_research_datasets import validate_all


class ResearchDatasetValidationTests(unittest.TestCase):
    def test_all_curated_datasets_validate(self) -> None:
        self.assertEqual(validate_all()["status"], "valid")

    def test_hydro_screening_aggregates(self) -> None:
        hydro = validate_all()["hydro"]
        self.assertEqual(hydro["facilities"], 2)
        self.assertEqual(hydro["capacity_mw"], 212.0)
        self.assertEqual(hydro["annual_generation_mwh"], 1103467.0)
        self.assertAlmostEqual(hydro["derived_capacity_factor"], 0.594, places=3)

    def test_centerpoint_bill_is_second_highest_in_survey(self) -> None:
        bills = validate_all()["residential_bills"]
        self.assertEqual(bills["centerpoint_bill_usd"], 224.9)
        self.assertEqual(bills["centerpoint_rank_highest_bill"], 2)

    def test_reliability_keeps_major_event_treatment_separate(self) -> None:
        reliability = validate_all()["reliability"]
        self.assertEqual(reliability["major_event_days_included"], 7)
        self.assertEqual(reliability["saidi_minutes_including"], 949.0)
        self.assertEqual(reliability["saidi_minutes_excluding"], 83.0)


if __name__ == "__main__":
    unittest.main()
