#!/usr/bin/env python3
"""Reproducible, non-operational turbine screening for John T. Myers Locks and Dam.

This model performs dimensional conversions and first-pass hydraulic arithmetic.
It does not predict dispatch, permitability, ecological effects, civil feasibility,
or commercially deliverable energy. Inputs retain explicit evidence classes.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

FT_TO_M = 0.3048
CFS_TO_M3S = 0.028316846592
RHO_WATER_KG_M3 = 1000.0
GRAVITY_M_S2 = 9.80665


def finite_positive(value: Any, name: str, *, allow_zero: bool = False) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must be numeric") from exc
    if not math.isfinite(number) or (number < 0 if allow_zero else number <= 0):
        comparator = "non-negative" if allow_zero else "positive"
        raise ValueError(f"{name} must be finite and {comparator}")
    return number


def hydraulic_power_mw(flow_m3_s: float, net_head_m: float, efficiency: float) -> float:
    """Idealized water-to-wire power, capped by neither plant rating nor flow allocation."""
    q = finite_positive(flow_m3_s, "flow_m3_s", allow_zero=True)
    h = finite_positive(net_head_m, "net_head_m", allow_zero=True)
    eta = finite_positive(efficiency, "efficiency", allow_zero=True)
    if eta > 1.0:
        raise ValueError("efficiency must be in [0, 1]")
    return RHO_WATER_KG_M3 * GRAVITY_M_S2 * q * h * eta / 1_000_000.0


def capacity_factor(annual_mwh: float, nameplate_mw: float) -> float:
    energy = finite_positive(annual_mwh, "annual_mwh", allow_zero=True)
    capacity = finite_positive(nameplate_mw, "nameplate_mw")
    result = energy / (capacity * 8760.0)
    if result > 1.0 + 1e-9:
        raise ValueError("annual_mwh implies capacity factor above 1.0")
    return result


def screen(document: dict[str, Any]) -> dict[str, Any]:
    if document.get("schema_version") != "1.0":
        raise ValueError("schema_version must be '1.0'")
    site = document.get("site")
    if not isinstance(site, dict):
        raise ValueError("site object is required")
    head_ft = finite_positive(site.get("average_head_ft"), "site.average_head_ft")
    nominal_head_ft = finite_positive(site.get("nominal_pool_difference_ft"), "site.nominal_pool_difference_ft")
    flow_cfs = finite_positive(site.get("average_flow_cfs"), "site.average_flow_cfs")
    efficiency = finite_positive(document.get("screening_efficiency_assumption"), "screening_efficiency_assumption")
    if efficiency > 1.0:
        raise ValueError("screening_efficiency_assumption must be in [0, 1]")

    flow_m3_s = flow_cfs * CFS_TO_M3S
    average_head_m = head_ft * FT_TO_M
    nominal_head_m = nominal_head_ft * FT_TO_M
    average_head_power = hydraulic_power_mw(flow_m3_s, average_head_m, efficiency)
    nominal_head_power = hydraulic_power_mw(flow_m3_s, nominal_head_m, efficiency)

    designs = []
    for item in document.get("historical_designs", []):
        capacity = finite_positive(item.get("nameplate_mw"), f"{item.get('id')}.nameplate_mw")
        annual = finite_positive(item.get("annual_generation_mwh"), f"{item.get('id')}.annual_generation_mwh", allow_zero=True)
        designs.append({
            "id": item["id"],
            "nameplate_mw": capacity,
            "annual_generation_mwh": annual,
            "implied_capacity_factor": capacity_factor(annual, capacity),
            "evidence_class": item["evidence_class"],
            "interpretation": item["interpretation"],
        })

    limits = document["technology_reference_limits"]
    vlht_flow = finite_positive(limits["vlht_max_flow_m3_s"], "vlht_max_flow_m3_s")
    bulb_low = finite_positive(limits["modular_bulb_flow_low_cfs"], "modular_bulb_flow_low_cfs")
    bulb_high = finite_positive(limits["modular_bulb_flow_high_cfs"], "modular_bulb_flow_high_cfs")
    screw_kw = finite_positive(limits["archimedes_screw_max_unit_kw"], "archimedes_screw_max_unit_kw")
    vlht_units = math.ceil(flow_m3_s / vlht_flow)
    bulb_units_min = math.ceil(flow_cfs / bulb_high)
    bulb_units_max = math.ceil(flow_cfs / bulb_low)

    return {
        "model": "john_t_myers_turbine_screening",
        "model_version": "1.0.0",
        "model_status": "preliminary_screening_only_not_a_feasibility_study",
        "input_evidence_class": "mixed_source_facts_and_explicit_assumptions",
        "site_conversions": {
            "average_head_m": average_head_m,
            "nominal_pool_difference_m": nominal_head_m,
            "average_flow_m3_s": flow_m3_s,
            "average_head_theoretical_power_mw_at_assumed_efficiency": average_head_power,
            "nominal_pool_difference_theoretical_power_mw_at_assumed_efficiency": nominal_head_power,
            "screening_efficiency_assumption": efficiency,
            "critical_limitation": "These theoretical values apply the reported average flow to the entire reported head. They are not plant ratings or feasible generation; usable turbine flow, bypasses, navigation, head losses, flood operations, environmental flows, outages, and hydraulic losses are not modeled."
        },
        "historical_designs": designs,
        "technology_scale_checks": {
            "vlht_units_to_process_all_reported_average_flow_at_published_maximum_flow": vlht_units,
            "modular_bulb_units_to_process_all_reported_average_flow_at_published_prototype_flow_range": {
                "at_1200_cfs_per_unit": bulb_units_min,
                "at_1100_cfs_per_unit": bulb_units_max
            },
            "archimedes_screw_units_at_355_kw_each_for_66_6_mw": math.ceil(66600.0 / screw_kw),
            "archimedes_screw_units_at_355_kw_each_for_115_mw": math.ceil(115000.0 / screw_kw),
            "scale_check_limitation": "Unit counts are arithmetic comparisons against published technology reference limits, not a proposed plant layout, procurement specification, or proof that the units can operate together at this site."
        },
        "source_ids": document.get("source_ids", [])
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("data/hydro/john-t-myers-screening-inputs.json"))
    parser.add_argument("--output", type=Path, help="Optional JSON output path; stdout if omitted")
    args = parser.parse_args()
    try:
        document = json.loads(args.input.read_text(encoding="utf-8"))
        result = screen(document)
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        parser.error(str(exc))
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    else:
        sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
