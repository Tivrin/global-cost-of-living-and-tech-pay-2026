#!/usr/bin/env python3
"""Data-integrity and CLI smoke validator for global-cost-of-living-and-tech-pay-2026."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from analyze import CSV_PATH, JSON_PATH, load_hubs

EXPECTED_HUBS = {
    "Bengaluru",
    "Mumbai",
    "Delhi NCR",
    "Hyderabad",
    "Pune",
    "Chennai",
    "Dubai",
    "Abu Dhabi",
    "Riyadh",
    "Singapore",
    "London",
    "San Francisco",
    "New York",
    "Seattle",
    "Berlin",
    "Toronto",
}


def validate() -> None:
    csv_hubs = load_hubs(CSV_PATH)
    json_payload = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    json_hubs = json_payload["hubs"]

    assert json_payload["metadata"]["hub_count"] == 16, "metadata.hub_count must be 16"
    assert len(csv_hubs) == 16, f"Expected 16 CSV rows, got {len(csv_hubs)}"
    assert len(json_hubs) == 16, f"Expected 16 JSON rows, got {len(json_hubs)}"

    csv_names = {h["hub"] for h in csv_hubs}
    assert csv_names == EXPECTED_HUBS, f"Hub set mismatch: {csv_names ^ EXPECTED_HUBS}"

    # Ensure 100% CSV <-> JSON parity
    assert csv_hubs == json_hubs, "CSV and JSON datasets have drifted out of sync"

    # Mathematical & URL invariants
    for h in csv_hubs:
        hub = h["hub"]
        assert h["fx_to_usd_2026"] > 0, f"{hub}: invalid fx rate"
        assert h["swe_senior_gross_local"] > h["swe_mid_gross_local"] > 0, f"{hub}: senior SWE must exceed mid SWE"
        assert h["finance_senior_gross_local"] > h["finance_mid_gross_local"] > 0, f"{hub}: senior finance must exceed mid finance"
        assert 0.0 <= h["effective_tax_rate_swe_mid_pct"] <= 55.0, f"{hub}: mid tax out of bounds"
        assert 0.0 <= h["effective_tax_rate_swe_senior_pct"] <= 55.0, f"{hub}: senior tax out of bounds"

        cost = h["rent_1bhk_central_monthly_local"] + h["other_living_costs_monthly_local"]
        assert h["total_monthly_living_cost_local"] == cost, f"{hub}: living cost mismatch"
        assert abs(h["total_monthly_living_cost_usd"] - round(cost * h["fx_to_usd_2026"])) <= 1

        for lvl in ("mid", "senior"):
            gross = h[f"swe_{lvl}_gross_local"]
            tax = h[f"effective_tax_rate_swe_{lvl}_pct"]
            net = round(gross * (1.0 - tax / 100.0) / 12.0)
            sav = net - cost
            sav_usd = round(sav * h["fx_to_usd_2026"])
            sav_rate = round((sav / net) * 100.0, 1)

            assert h[f"swe_{lvl}_net_monthly_local"] == net, f"{hub} {lvl}: net mismatch"
            assert h[f"swe_{lvl}_savings_monthly_local"] == sav, f"{hub} {lvl}: savings local mismatch"
            assert h[f"swe_{lvl}_savings_monthly_usd"] == sav_usd, f"{hub} {lvl}: savings USD mismatch"
            assert h[f"swe_{lvl}_savings_rate_pct"] == sav_rate, f"{hub} {lvl}: savings rate mismatch"

        url = h["tivrin_jobs_url"]
        assert url.startswith("https://tivrin.com/"), f"{hub}: non-canonical URL {url}"
        assert "utm_" not in url, f"{hub}: tracking param forbidden"

    # Repo-wide policy check (no tracking query params in data/docs)
    repo_root = Path(__file__).resolve().parent.parent
    for path in repo_root.rglob("*"):
        if path.is_file() and ".git" not in path.parts and path.suffix in {".md", ".csv", ".json", ".yml"}:
            text = path.read_text(encoding="utf-8")
            assert "utm_source" not in text and "utm_medium" not in text, f"Tracking query parameter found in {path}"

    # CLI smoke checks
    for cmd in (
        [sys.executable, str(repo_root / "scripts/analyze.py")],
        [sys.executable, str(repo_root / "scripts/analyze.py"), "--level", "mid", "--region", "India"],
        [sys.executable, str(repo_root / "scripts/analyze.py"), "--compare", "Bengaluru", "Dubai"],
        [sys.executable, str(repo_root / "scripts/analyze.py"), "--compare", "San Francisco", "Seattle", "--format", "json"],
    ):
        res = subprocess.run(cmd, capture_output=True, text=True, check=True)
        assert res.stdout.strip(), f"Empty output for {cmd}"

    print("OK: All 16 hubs, CSV/JSON parity, mathematical invariants, and CLI smoke tests passed.")


if __name__ == "__main__":
    validate()
