# Research datasets

All numeric datasets are curated from cited public sources and carry source URLs in each row.

| File | Contents | Key interpretation |
|---|---|---|
| [indiana-hydro-potential-2024.csv](indiana-hydro-potential-2024.csv) | Myers and Newburgh NPD screening estimates | Potential only; not licensed or buildable capacity. |
| [indiana-residential-bill-survey-2026.csv](indiana-residential-bill-survey-2026.csv) | IURC July 1, 2026 residential bills at 1,000 kWh | Excludes taxes and uses IURC survey snapshot. |
| [centerpoint-reliability-2025.csv](centerpoint-reliability-2025.csv) | CenterPoint 2025 SAIFI/SAIDI/CAIDI | Preserves with/without major-event treatment separately. |

Validate all three files from the repository root:

```bash
python scripts/validate_research_datasets.py --pretty
PYTHONPATH=. python -m unittest discover -s tests -v
```

The validation script checks schema, numeric ranges, duplicate entities, source URL format, aggregate hydro values, CenterPoint bill rank, and reliability event treatment. It does not validate the truth or completeness of the underlying source publications.
