#!/usr/bin/env python3
"""Compare 2026 tech & finance compensation, taxes, 1BHK rent, and savings across 16 global hubs.

Works out-of-the-box with Python 3.9+ stdlib (zero external dependencies) and optionally
returns a Pandas DataFrame when imported with Pandas installed.

Examples:
    python3 scripts/analyze.py
    python3 scripts/analyze.py --level mid
    python3 scripts/analyze.py --region India
    python3 scripts/analyze.py --compare Bengaluru Dubai
    python3 scripts/analyze.py --compare "San Francisco" Seattle --level senior
    python3 scripts/analyze.py --format json
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
CSV_PATH = DATA_DIR / "hubs-2026.csv"
JSON_PATH = DATA_DIR / "hubs-2026.json"

NUMERIC_INT_COLS = {
    "swe_mid_gross_local",
    "swe_senior_gross_local",
    "finance_mid_gross_local",
    "finance_senior_gross_local",
    "rent_1bhk_central_monthly_local",
    "other_living_costs_monthly_local",
    "total_monthly_living_cost_local",
    "total_monthly_living_cost_usd",
    "swe_mid_net_monthly_local",
    "swe_mid_savings_monthly_local",
    "swe_mid_savings_monthly_usd",
    "swe_senior_net_monthly_local",
    "swe_senior_savings_monthly_local",
    "swe_senior_savings_monthly_usd",
}

NUMERIC_FLOAT_COLS = {
    "fx_to_usd_2026",
    "effective_tax_rate_swe_mid_pct",
    "effective_tax_rate_swe_senior_pct",
    "ppp_index_vs_sf_100",
    "swe_mid_savings_rate_pct",
    "swe_senior_savings_rate_pct",
}


def load_hubs(csv_path: Path = CSV_PATH) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        for raw in csv.DictReader(fh):
            item: dict[str, Any] = {}
            for k, v in raw.items():
                if k in NUMERIC_INT_COLS:
                    item[k] = int(v)
                elif k in NUMERIC_FLOAT_COLS:
                    item[k] = float(v)
                else:
                    item[k] = v
            rows.append(item)
    return rows


def to_dataframe(csv_path: Path = CSV_PATH):
    """Load the dataset into a pandas.DataFrame if pandas is installed."""
    import pandas as pd  # type: ignore

    return pd.read_csv(csv_path)


def find_hub(hubs: list[dict[str, Any]], query: str) -> dict[str, Any]:
    q = query.strip().lower()
    for h in hubs:
        if h["hub"].lower() == q:
            return h
    matches = [h for h in hubs if q in h["hub"].lower()]
    if len(matches) == 1:
        return matches[0]
    names = ", ".join(h["hub"] for h in hubs)
    raise SystemExit(f"Hub '{query}' not found. Available hubs: {names}")


def format_ranking(hubs: list[dict[str, Any]], level: str, fmt: str) -> str:
    sav_usd_key = f"swe_{level}_savings_monthly_usd"
    sav_rate_key = f"swe_{level}_savings_rate_pct"
    gross_key = f"swe_{level}_gross_local"
    tax_key = f"effective_tax_rate_swe_{level}_pct"

    ranked = sorted(hubs, key=lambda h: h[sav_usd_key], reverse=True)

    if fmt == "json":
        return json.dumps(
            {
                "level": level,
                "count": len(ranked),
                "ranked_by": sav_usd_key,
                "hubs": ranked,
            },
            indent=2,
        )

    lines = [
        f"| Rank | Hub | Region | Gross SWE ({level.title()}) | Tax % | 1BHK + Living / mo | Monthly Savings (USD) | Savings Rate | PPP (SF=100) |",
        "|---:|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for idx, h in enumerate(ranked, 1):
        cur = h["currency"]
        lines.append(
            f"| {idx} | {h['hub']} | {h['region']} | {cur} {h[gross_key]:,} | {h[tax_key]:.1f}% | "
            f"{cur} {h['total_monthly_living_cost_local']:,} (${h['total_monthly_living_cost_usd']:,}) | "
            f"${h[sav_usd_key]:,} | {h[sav_rate_key]:.1f}% | {h['ppp_index_vs_sf_100']:.1f} |"
        )
    return "\n".join(lines)


def format_comparison(a: dict[str, Any], b: dict[str, Any], level: str, fmt: str) -> str:
    gross_key = f"swe_{level}_gross_local"
    tax_key = f"effective_tax_rate_swe_{level}_pct"
    net_key = f"swe_{level}_net_monthly_local"
    sav_local_key = f"swe_{level}_savings_monthly_local"
    sav_usd_key = f"swe_{level}_savings_monthly_usd"
    sav_rate_key = f"swe_{level}_savings_rate_pct"

    delta_mo_usd = b[sav_usd_key] - a[sav_usd_key]
    delta_yr_usd = delta_mo_usd * 12

    # Equivalent gross salary in hub B to match hub A's monthly USD savings
    target_sav_b_local = a[sav_usd_key] / b["fx_to_usd_2026"]
    required_net_b_mo = target_sav_b_local + b["total_monthly_living_cost_local"]
    eq_gross_b_local = round(required_net_b_mo * 12.0 / (1.0 - b[tax_key] / 100.0))

    summary = {
        "level": level,
        "origin": a["hub"],
        "destination": b["hub"],
        "monthly_savings_delta_usd": delta_mo_usd,
        "annual_savings_delta_usd": delta_yr_usd,
        "equivalent_gross_in_destination_to_match_origin_usd_savings": {
            "currency": b["currency"],
            "amount": eq_gross_b_local,
        },
        "origin_metrics": a,
        "destination_metrics": b,
    }
    if fmt == "json":
        return json.dumps(summary, indent=2)

    sign = "+" if delta_mo_usd >= 0 else ""
    lines = [
        f"## {a['hub']} -> {b['hub']} ({level.title()} SWE Relocation Comparison — 2026)",
        "",
        f"| Metric | {a['hub']} ({a['currency']}) | {b['hub']} ({b['currency']}) |",
        "|---|---:|---:|",
        f"| Annual Gross (SWE {level.title()}) | {a['currency']} {a[gross_key]:,} | {b['currency']} {b[gross_key]:,} |",
        f"| Effective Tax Rate | {a[tax_key]:.1f}% | {b[tax_key]:.1f}% |",
        f"| Monthly Net Take-Home | {a['currency']} {a[net_key]:,} | {b['currency']} {b[net_key]:,} |",
        f"| 1BHK Central Rent / mo | {a['currency']} {a['rent_1bhk_central_monthly_local']:,} | {b['currency']} {b['rent_1bhk_central_monthly_local']:,} |",
        f"| Other Living Costs / mo | {a['currency']} {a['other_living_costs_monthly_local']:,} | {b['currency']} {b['other_living_costs_monthly_local']:,} |",
        f"| Monthly Savings (Local) | {a['currency']} {a[sav_local_key]:,} | {b['currency']} {b[sav_local_key]:,} |",
        f"| Monthly Savings (USD) | ${a[sav_usd_key]:,} | ${b[sav_usd_key]:,} |",
        f"| Savings Rate (% of Net) | {a[sav_rate_key]:.1f}% | {b[sav_rate_key]:.1f}% |",
        f"| PPP Index (SF = 100) | {a['ppp_index_vs_sf_100']:.1f} | {b['ppp_index_vs_sf_100']:.1f} |",
        "",
        f"- **Monthly Savings Delta ({b['hub']} vs {a['hub']}):** {sign}${delta_mo_usd:,}/mo ({sign}${delta_yr_usd:,}/yr)",
        f"- **Break-even Gross in {b['hub']}** (to match {a['hub']}'s ${a[sav_usd_key]:,}/mo USD savings): **{b['currency']} {eq_gross_b_local:,}/yr**",
        f"- **Interactive multi-currency 4-year RSU & tax calculator:** https://tivrin.com/tools/offer-compare",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze 2026 global cost of living & tech/finance pay across 16 hubs.")
    parser.add_argument("--level", choices=["mid", "senior"], default="senior", help="Experience band to rank/compare (default: senior)")
    parser.add_argument("--region", type=str, default=None, help="Filter hubs by region (India, GCC, APAC, Europe, North America)")
    parser.add_argument("--compare", nargs=2, metavar=("HUB_A", "HUB_B"), help="Compare two hubs head-to-head")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown", help="Output format")
    args = parser.parse_args()

    hubs = load_hubs()
    if args.compare:
        a = find_hub(hubs, args.compare[0])
        b = find_hub(hubs, args.compare[1])
        print(format_comparison(a, b, args.level, args.format))
        return

    if args.region:
        filtered = [h for h in hubs if h["region"].lower() == args.region.strip().lower()]
        if not filtered:
            regions = sorted({h["region"] for h in hubs})
            raise SystemExit(f"No hubs in region '{args.region}'. Available regions: {', '.join(regions)}")
        hubs = filtered

    print(format_ranking(hubs, args.level, args.format))


if __name__ == "__main__":
    main()
