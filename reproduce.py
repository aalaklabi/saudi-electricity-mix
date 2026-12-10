"""Validate and recompute Saudi/GCC electricity indicators from the OWID snapshot."""

import argparse
import csv
import json
from decimal import Decimal
from hashlib import sha256
from pathlib import Path

SNAPSHOT = "266f2e2baad7975351bc9bb4aa061d22b1da9fe4c47d51d2ac6071e01e171f76"
FIELDS = ("electricity_generation", "oil_electricity", "gas_electricity", "solar_electricity",
          "wind_electricity", "coal_electricity", "hydro_electricity", "nuclear_electricity",
          "biofuel_electricity", "other_renewable_exc_biofuel_electricity")
GCC = {"Bahrain", "Kuwait", "Oman", "Qatar", "Saudi Arabia", "United Arab Emirates"}


def read_series(source):
    seen = {}
    with source.open(newline="", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            if row["country"] not in GCC or not 2000 <= int(row["year"]) <= 2024:
                continue
            key = (row["country"], int(row["year"]))
            if key in seen:
                raise ValueError(f"Duplicate country/year {key}")
            seen[key] = {field: Decimal(row[field]) if row[field] else None for field in FIELDS}
    return seen


def share(row, *sources):
    total = row["electricity_generation"]
    values = [row[field] for field in sources]
    return round(float(sum(values) / total * 100), 2) if total and None not in values else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--allow-newer", action="store_true", help="Use a different source revision")
    args = parser.parse_args()
    if not args.allow_newer and sha256(args.input.read_bytes()).hexdigest() != SNAPSHOT:
        raise SystemExit("Input does not match the case-study revision. Use the pinned link in README.")
    data = read_series(args.input)
    sa = data["Saudi Arabia", 2024]
    report = dict(
        country_years=len(data),
        saudi_generation_2015_twh=float(data["Saudi Arabia", 2015]["electricity_generation"]),
        saudi_generation_2024_twh=float(sa["electricity_generation"]),
        saudi_oil_share_pct=share(sa, "oil_electricity"),
        saudi_gas_share_pct=share(sa, "gas_electricity"),
        gcc_solar_wind_share_2024_pct={
            name: share(data[name, 2024], "solar_electricity", "wind_electricity")
            for name in sorted(GCC)
        },
    )
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
