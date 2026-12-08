# Dataset Card: Global Cost of Living & Tech/Finance Pay (2026)

## Dataset Summary

`global-cost-of-living-and-tech-pay-2026` is an open, MIT-licensed tabular dataset (`CSV` + `JSON`) comparing **2026 employer-stated Software Engineering and Finance compensation**, single-filer statutory effective tax rates, central 1BHK apartment rent, monthly non-rent living costs, Purchasing Power Parity (PPP) index (`San Francisco = 100`), and resulting monthly net savings across **16 major global hubs**:

- **India (6):** Bengaluru, Mumbai, Delhi NCR, Hyderabad, Pune, Chennai
- **GCC / Middle East (3):** Dubai, Abu Dhabi, Riyadh
- **Asia-Pacific (1):** Singapore
- **Europe (2):** London, Berlin
- **North America (4):** San Francisco, New York, Seattle, Toronto

## Data Fields

| Column | Type | Description |
|---|---|---|
| `hub` | string | Metropolitan hub name |
| `country` | string | Country name |
| `iso2` | string | ISO 3166-1 alpha-2 country code |
| `region` | string | Region bucket (`India`, `GCC`, `APAC`, `Europe`, `North America`) |
| `currency` | string | Native ISO 4217 currency code |
| `fx_to_usd_2026` | float | 2026 reference exchange rate (1 local unit -> USD) |
| `swe_mid_gross_local` | int | Mid-level SWE (3-5 YOE) annual gross cash/stated pay (native currency) |
| `swe_senior_gross_local` | int | Senior SWE (6-9 YOE) annual gross cash/stated pay (native currency) |
| `finance_mid_gross_local` | int | Mid-level Finance/CA/FP&A annual gross pay (native currency) |
| `finance_senior_gross_local` | int | Senior Finance/IB/FP&A annual gross pay (native currency) |
| `effective_tax_rate_swe_mid_pct` | float | Estimated 2026 single-filer effective tax + mandatory statutory deduction % (Mid SWE) |
| `effective_tax_rate_swe_senior_pct` | float | Estimated 2026 single-filer effective tax + mandatory statutory deduction % (Senior SWE) |
| `rent_1bhk_central_monthly_local` | int | Monthly central-district 1BHK / 1-bedroom apartment rent (native currency) |
| `other_living_costs_monthly_local` | int | Monthly single-adult groceries, transit, utilities, healthcare, dining (native currency) |
| `total_monthly_living_cost_local` | int | `rent_1bhk_central_monthly_local + other_living_costs_monthly_local` |
| `total_monthly_living_cost_usd` | int | Monthly total living cost normalized to USD |
| `swe_mid_net_monthly_local` | int | Estimated monthly net take-home pay for Mid SWE |
| `swe_mid_savings_monthly_local` | int | Estimated monthly net savings in native currency (Mid SWE) |
| `swe_mid_savings_monthly_usd` | int | Estimated monthly net savings in USD (Mid SWE) |
| `swe_mid_savings_rate_pct` | float | Monthly savings as % of monthly net pay (Mid SWE) |
| `swe_senior_net_monthly_local` | int | Estimated monthly net take-home pay for Senior SWE |
| `swe_senior_savings_monthly_local` | int | Estimated monthly net savings in native currency (Senior SWE) |
| `swe_senior_savings_monthly_usd` | int | Estimated monthly net savings in USD (Senior SWE) |
| `swe_senior_savings_rate_pct` | float | Monthly savings as % of monthly net pay (Senior SWE) |
| `ppp_index_vs_sf_100` | float | Relative purchasing-power cost index anchored to San Francisco (`100.0`) |
| `visa_pathway_summary` | string | Primary skilled work authorization pathways |
| `tivrin_jobs_url` | string | Live canonical Tivrin jobs hub URL |

## Methodology & Caveats

- Compensation figures represent full-time annual base/stated-pay midpoint medians calibrated against direct-employer career-site postings indexed on [Tivrin](https://tivrin.com) (`465,000+` open roles across `34,000+` employers in `21+` global markets). Public-company RSU grants and discretionary bonuses can push total compensation significantly higher in US, Singapore, London, and Tier-1 Bengaluru tech employers.
- Tax estimates assume a single tax resident filing standard 2026 schedules (India FY 2026-27 New Tax Regime, 0% UAE/Saudi personal income tax, 0% Washington state income tax in Seattle, UK Income Tax + National Insurance, Singapore IRAS EP holder, Germany Steuerklasse I, Ontario+Federal Canada).
- For individualized 4-year RSU, signing bonus, and multi-currency comparisons, use [Tivrin Global Offer Compare](https://tivrin.com/tools/offer-compare) or query live stated-pay benchmarks via [Tivrin Public MCP](https://tivrin.com/mcp/public).

## License

MIT License.
