#!/usr/bin/env python3
"""Validate curated Tucker Power research CSVs and emit reproducible summaries."""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "research"
HYDRO_FILE = DATA / "indiana-hydro-potential-2024.csv"
BILLS_FILE = DATA / "indiana-residential-bill-survey-2026.csv"
RELIABILITY_FILE = DATA / "centerpoint-reliability-2025.csv"


def read_csv(path: Path, required: set[str]) -> list[dict[str, str]]:
    if not path.is_file():
        raise ValueError(f"Required dataset does not exist: {path}")
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{path.name} is missing columns: {', '.join(sorted(missing))}")
        rows = list(reader)
    if not rows:
        raise ValueError(f"{path.name} contains no data rows")
    return rows


def finite_number(row: dict[str, str], key: str, file_name: str) -> float:
    try:
        value = float(row[key])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError(f"{file_name}: invalid numeric value for {key}: {row.get(key)!r}") from exc
    if not math.isfinite(value):
        raise ValueError(f"{file_name}: non-finite numeric value for {key}")
    return value


def validate_hydro() -> dict[str, Any]:
    required = {"facility", "estimated_capacity_mw", "estimated_annual_generation_mwh", "average_head_ft", "average_flow_cfs", "source_url", "verification_status"}
    rows = read_csv(HYDRO_FILE, required)
    names = [row["facility"].strip() for row in rows]
    if len(names) != len(set(names)):
        raise ValueError("Hydro dataset contains duplicate facility names")
    capacity = sum(finite_number(row, "estimated_capacity_mw", HYDRO_FILE.name) for row in rows)
    energy = sum(finite_number(row, "estimated_annual_generation_mwh", HYDRO_FILE.name) for row in rows)
    if any(not row["source_url"].startswith("https://") for row in rows):
        raise ValueError("Hydro dataset contains a non-HTTPS source URL")
    if any(not row["verification_status"].strip() for row in rows):
        raise ValueError("Hydro dataset contains an empty verification status")
    capacity_factor = energy / (capacity * 8760.0)
    if capacity <= 0 or energy <= 0 or not 0 < capacity_factor <= 1:
        raise ValueError("Hydro aggregate values or derived capacity factor are outside physical bounds")
    return {"facilities": len(rows), "capacity_mw": round(capacity, 3), "annual_generation_mwh": round(energy, 3), "derived_capacity_factor": round(capacity_factor, 6)}


def validate_bills() -> dict[str, Any]:
    required = {"utility", "bill_1000kwh_usd", "july_1_2026", "source_url"}
    rows = read_csv(BILLS_FILE, required)
    names = [row["utility"].strip() for row in rows]
    if len(names) != len(set(names)):
        raise ValueError("Residential bill dataset contains duplicate utility names")
    bills = [(row["utility"], finite_number(row, "bill_1000kwh_usd", BILLS_FILE.name)) for row in rows]
    if any(value <= 0 for _, value in bills):
        raise ValueError("Residential bill values must be positive")
    if any(not row["source_url"].startswith("https://") for row in rows):
        raise ValueError("Residential bill dataset contains a non-HTTPS source URL")
    ranked = sorted(bills, key=lambda item: item[1], reverse=True)
    centerpoint_rank = next((index for index, (name, _) in enumerate(ranked, start=1) if name == "CenterPoint Energy Indiana South"), None)
    if centerpoint_rank is None:
        raise ValueError("CenterPoint Energy Indiana South is missing from bill dataset")
    return {"utilities": len(rows), "centerpoint_bill_usd": dict(bills)["CenterPoint Energy Indiana South"], "centerpoint_rank_highest_bill": centerpoint_rank, "highest_bill_utility": ranked[0][0]}


def validate_reliability() -> dict[str, Any]:
    required = {"utility", "year", "major_event_days_included", "saifi_including", "saidi_minutes_including", "caidi_minutes_including", "saifi_excluding", "saidi_minutes_excluding", "caidi_minutes_excluding", "source_url"}
    rows = read_csv(RELIABILITY_FILE, required)
    if len(rows) != 1 or rows[0]["utility"] != "CenterPoint Energy Indiana South" or rows[0]["year"] != "2025":
        raise ValueError("Reliability dataset must contain the single expected 2025 CenterPoint row")
    row = rows[0]
    metrics = {key: finite_number(row, key, RELIABILITY_FILE.name) for key in ("saifi_including", "saidi_minutes_including", "caidi_minutes_including", "saifi_excluding", "saidi_minutes_excluding", "caidi_minutes_excluding")}
    if any(value < 0 for value in metrics.values()):
        raise ValueError("Reliability metrics must not be negative")
    if not row["source_url"].startswith("https://"):
        raise ValueError("Reliability dataset contains a non-HTTPS source URL")
    return {"utility": row["utility"], "year": int(row["year"]), "major_event_days_included": int(row["major_event_days_included"]), **metrics}


def validate_all() -> dict[str, Any]:
    return {"status": "valid", "hydro": validate_hydro(), "residential_bills": validate_bills(), "reliability": validate_reliability()}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON output")
    args = parser.parse_args()
    try:
        result = validate_all()
    except (OSError, ValueError) as exc:
        print(json.dumps({"status": "invalid", "error": str(exc)}, indent=2 if args.pretty else None))
        return 1
    print(json.dumps(result, indent=2 if args.pretty else None, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
