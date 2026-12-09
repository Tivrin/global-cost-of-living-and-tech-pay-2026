# Global Cost of Living & Tech/Finance Pay (2026)

[![CI Data Integrity](https://github.com/Tivrin/global-cost-of-living-and-tech-pay-2026/actions/workflows/ci.yml/badge.svg)](https://github.com/Tivrin/global-cost-of-living-and-tech-pay-2026/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Open **2026 CSV + JSON dataset** and zero-dependency Python analyzer comparing employer-stated **Tech (Software Engineering)** and **Finance** pay bands, 2026 effective tax rates, central 1BHK rent, non-rent living costs, PPP index, and **monthly net savings power** across **16 global career hubs**.

Maintained by [Tivrin](https://tivrin.com) (`500,000+` open roles across `34,000+` employers in `21+` global markets).

---

## 2026 Senior SWE Monthly Savings Leaderboard (All 16 Hubs)

| Rank | Hub | Region | Annual Gross (Senior SWE) | Effective Tax | 1BHK + Living / mo | Monthly Savings (USD) | Savings Rate | PPP (SF=100) |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Seattle** | North America | USD 260,000 | 29.0% | USD 3,900 ($3,900) | **$11,483** | 74.6% | 77.2 |
| 2 | **San Francisco** | North America | USD 285,000 | 37.5% | USD 5,300 ($5,300) | **$9,544** | 64.3% | 100.0 |
| 3 | **New York** | North America | USD 270,000 | 38.5% | USD 5,850 ($5,850) | **$7,988** | 57.7% | 104.5 |
| 4 | **Riyadh** | GCC | SAR 420,000 | 0.0% | SAR 9,400 ($2,507) | **$6,828** | 73.1% | 52.8 |
| 5 | **Abu Dhabi** | GCC | AED 408,000 | 0.0% | AED 11,100 ($3,023) | **$6,236** | 67.4% | 60.2 |
| 6 | **Dubai** | GCC | AED 420,000 | 0.0% | AED 13,300 ($3,622) | **$5,909** | 62.0% | 68.5 |
| 7 | **Singapore** | APAC | SGD 175,000 | 9.8% | SGD 5,450 ($4,060) | **$5,739** | 58.6% | 78.4 |
| 8 | **Toronto** | North America | CAD 175,000 | 34.5% | CAD 3,800 ($2,736) | **$4,141** | 60.2% | 62.0 |
| 9 | **London** | Europe | GBP 115,000 | 36.8% | GBP 3,400 ($4,318) | **$3,374** | 43.9% | 82.6 |
| 10 | **Berlin** | Europe | EUR 102,000 | 42.5% | EUR 2,500 ($2,700) | **$2,578** | 48.8% | 56.4 |
| 11 | **Bengaluru** | India | INR 4,500,000 | 24.5% | INR 66,000 ($779) | **$2,562** | 76.7% | 27.5 |
| 12 | **Hyderabad** | India | INR 4,000,000 | 23.2% | INR 56,000 ($661) | **$2,360** | 78.1% | 25.0 |
| 13 | **Delhi NCR** | India | INR 4,100,000 | 23.5% | INR 63,000 ($743) | **$2,341** | 75.9% | 26.8 |
| 14 | **Pune** | India | INR 3,700,000 | 22.2% | INR 54,000 ($637) | **$2,193** | 77.5% | 24.4 |
| 15 | **Mumbai** | India | INR 4,200,000 | 23.8% | INR 86,000 ($1,015) | **$2,132** | 67.8% | 31.8 |
| 16 | **Chennai** | India | INR 3,500,000 | 21.5% | INR 51,000 ($602) | **$2,100** | 77.7% | 23.6 |

---

## Repository Contents

- [`data/hubs-2026.csv`](data/hubs-2026.csv) — Flat 16-row CSV ready for Excel, Google Sheets, DuckDB, Polars, or Pandas
- [`data/hubs-2026.json`](data/hubs-2026.json) — Structured JSON with metadata, methodology, and hub records
- [`scripts/analyze.py`](scripts/analyze.py) — Zero-dependency Python CLI (with optional `to_dataframe()` Pandas helper) for ranking, regional filtering, and head-to-head relocation break-even calculations
- [`scripts/validate_data.py`](scripts/validate_data.py) — CI data-integrity suite enforcing CSV/JSON parity and exact math invariants
- [`DATASET_CARD.md`](DATASET_CARD.md) — Column dictionary, tax assumptions, and methodology

---

## Quickstart CLI (`scripts/analyze.py`)

Requires Python 3.9+ (no `pip install` needed):

```bash
# Rank all 16 hubs by Senior SWE monthly USD savings
python3 scripts/analyze.py

# Compare Mid-level SWE across India's 6 hubs
python3 scripts/analyze.py --level mid --region India

# Head-to-head relocation & break-even gross salary comparison
python3 scripts/analyze.py --compare Bengaluru Dubai
python3 scripts/analyze.py --compare "San Francisco" Seattle --level senior

# Machine-readable JSON output
python3 scripts/analyze.py --compare London Singapore --format json
```

### Pandas One-Liner

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/Tivrin/global-cost-of-living-and-tech-pay-2026/main/data/hubs-2026.csv")
print(df.sort_values("swe_senior_savings_monthly_usd", ascending=False)[["hub", "currency", "swe_senior_savings_monthly_usd", "swe_senior_savings_rate_pct"]])
```

---

## Live Interactive Calculators & Real-Time APIs

- **4-Year Multi-Currency Offer Compare (RSU + Tax + Scripts):** https://tivrin.com/tools/offer-compare
- **India FY 2026-27 CTC to In-Hand Salary Calculator:** https://tivrin.com/tools/salary-calculator
- **Multi-Currency Hike & Real Raise Calculator:** https://tivrin.com/tools/salary-hike
- **2026 Global Hiring Pulse Report:** https://tivrin.com/reports/hiring-pulse-2026
- **1-Click Career-Portal Autofill Extension:** https://tivrin.com/extension · **Download Apps:** https://tivrin.com/download
- **Live Stated-Pay Benchmarks API (Zero Auth):** https://tivrin.com/api/public/salary-benchmarks
- **Public Zero-Auth MCP Server (`io.github.Tivrin/tivrin-mcp-server`):** https://tivrin.com/mcp/public
- **OpenAPI 3.1 Specification:** https://tivrin.com/openapi.json
- **Companion Stated-Salary Dataset:** [Tivrin/global-salary-benchmarks-2026](https://github.com/Tivrin/global-salary-benchmarks-2026)


## Tivrin Live Tools & Feeds (`500,000+` Verified Roles · `28` Markets)

- **100%-Remote Global Jobs XML Feed (`10,700+` roles):** [`https://tivrin.com/feeds/generic-remote.xml`](https://tivrin.com/feeds/generic-remote.xml)
- **Global Visa Sponsor & Eligibility Checker:** [tivrin.com/tools/visa-checker](https://tivrin.com/tools/visa-checker)
- **ATS Resume vs JD Match:** [tivrin.com/tools/jd-match](https://tivrin.com/tools/jd-match)
- **ATS Resume Score:** [tivrin.com/tools/resume-score](https://tivrin.com/tools/resume-score)
- **MCP Server (`tivrin-mcp-server 1.3.1`, 9 Tools):** [Connector Docs](https://tivrin.com/connector) (`npx -y github:Tivrin/tivrin-mcp-server` or `https://tivrin.com/mcp/public`)

## License

MIT License — see [LICENSE](LICENSE).
