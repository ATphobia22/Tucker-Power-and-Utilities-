"""Tests for deterministic John T. Myers low-head screening arithmetic."""
import json
import unittest
from pathlib import Path

from scripts.john_t_myers_turbine_screening import (
    CFS_TO_M3S,
    FT_TO_M,
    capacity_factor,
    hydraulic_power_mw,
    screen,
)

INPUT = Path(__file__).parents[1] / "data" / "hydro" / "john-t-myers-screening-inputs.json"


class JohnTMyersScreeningTests(unittest.TestCase):
    def test_unit_conversions_and_site_power(self):
        source = json.loads(INPUT.read_text(encoding="utf-8"))
        result = screen(source)
        site = result["site_conversions"]
        self.assertAlmostEqual(site["average_head_m"], 16 * FT_TO_M, places=9)
        self.assertAlmostEqual(site["average_flow_m3_s"], 158807 * CFS_TO_M3S, places=6)
        self.assertAlmostEqual(site["average_head_theoretical_power_mw_at_assumed_efficiency"], 182.8054, places=3)

    def test_historical_design_capacity_factors(self):
        source = json.loads(INPUT.read_text(encoding="utf-8"))
        result = screen(source)
        designs = {item["id"]: item for item in result["historical_designs"]}
        self.assertAlmostEqual(designs["ferc-2016-licensed-design"]["implied_capacity_factor"], 224000 / (66.6 * 8760), places=9)
        self.assertAlmostEqual(designs["usace-2013-resource-assessment"]["implied_capacity_factor"], 731882 / (115 * 8760), places=9)

    def test_turbine_scale_counts_are_screening_only(self):
        source = json.loads(INPUT.read_text(encoding="utf-8"))
        result = screen(source)
        checks = result["technology_scale_checks"]
        self.assertEqual(checks["vlht_units_to_process_all_reported_average_flow_at_published_maximum_flow"], 150)
        designs = {item["id"]: item for item in result["historical_designs"]}
        self.assertEqual(designs["ferc-2016-licensed-design"]["unit_count"], 3)
        self.assertEqual(designs["ferc-2016-licensed-design"]["turbine_type"], "Kaplan")
        self.assertEqual(checks["archimedes_screw_units_at_355_kw_each_for_66_6_mw"], 188)

    def test_invalid_efficiency_rejected(self):
        source = json.loads(INPUT.read_text(encoding="utf-8"))
        source["screening_efficiency_assumption"] = 1.2
        with self.assertRaises(ValueError):
            screen(source)

    def test_invalid_capacity_factor_rejected(self):
        with self.assertRaises(ValueError):
            capacity_factor(9000, 1)

    def test_zero_head_produces_zero_power(self):
        self.assertEqual(hydraulic_power_mw(100.0, 0.0, 0.9), 0.0)


if __name__ == "__main__":
    unittest.main()
