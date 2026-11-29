# Cost of Living by State in Malaysia

**Topic:** Cost of living by state — CPI × formal-sector wages × OPR/lending rates  
**Date:** 29 Nov 2026  
**Output file:** `C:\Users\10086185\The_Nations_Battery\topic1_cost_of_living.md`  
**Working data:** `C:\Users\10086185\The_Nations_Battery\data\`

## Datasets used (all open, CC-BY 4.0)

| Dataset | Source | URL | Frequency | Coverage |
|---|---|---|---|---|
| Monthly CPI by State & Division (2-digit) | OpenDOSM (DOSM) | https://storage.dosm.gov.my/cpi/cpi_2d_state.parquet | Monthly | 2010-01 to 2026-10, 16 states, index base 2010=100 |
| Monthly CPI Inflation by State & Division | OpenDOSM (DOSM) | https://storage.dosm.gov.my/cpi/cpi_2d_state_inflation.parquet | Monthly | YoY & MoM inflation by state |
| Monthly Formal Sector Wages by State | OpenDOSM (DOSM) | https://storage.dosm.gov.my/labour/formal_wages_state.parquet | Monthly | 2022-01 to 2026-06, median monthly wage (RM), EPF/SOCSO-administered |
| Annual Salaries & Wages by State & Sex | OpenDOSM (DOSM) | https://storage.dosm.gov.my/labour/wages_state.parquet | Annual | 2010-2025, median & mean by state/sex |
| Overnight Policy Rate (OPR) Decisions | BNM | https://data.bnm.gov.my/dataset/opr_decisions.csv | Irregular | 2004-05 to 2026-11 |
| Monthly Interest Rates | BNM | https://data.bnm.gov.my/dataset/interest_rates_monthly.csv | Monthly | Jan 1997 – Sep 2026 |

## Methodology

- Cost-of-living level = state CPI index (division "overall", latest month Oct 2026), base 2010 = 100.
- Formal-sector wage = median monthly wage of Malaysian formal employees (latest Jun 2026), employer-state basis.
- Real purchasing power = nominal median wage ÷ CPI index × 100 (2010 ringgit).
- Affordability = CPI index per RM 1,000 of median wage (higher = less affordable).
- Monetary context = BNM OPR and commercial-bank lending/deposit rates (Sep 2026).

## Key figures (latest available)

**National (Malaysia):** CPI index 137.7 | CPI inflation 1.92% YoY | median formal wage RM 3,000 | 7.20 million formal employees.

**BNM monetary policy:** OPR held at **2.75%** since 9 Jul 2025 (last change), corridor ceiling 3.00% / floor 2.50%. Sep 2026 commercial-bank rates: Base Rate 3.46%, Base Lending Rate 6.43%, Average Lending Rate 4.54%, weighted avg lending 4.67%, 12-month fixed deposit 2.19%.

**State CPI index (Oct 2026), high → low:** Putrajaya 145.0, Selangor 144.7, Johor 142.6, Pulau Pinang 140.1, KL 138.1, …, Sabah 126.6.

**State CPI inflation YoY (Oct 2026):** Negeri Sembilan 2.6% (highest), Kedah 2.5%, Putrajaya/Johor 2.3%; Sarawak 0.6% (lowest), Kelantan 1.1%.

**State formal median wage (Jun 2026):** KL RM 4,245 (highest), Selangor RM 3,245, Pinang RM 3,000; Kelantan RM 1,827 (lowest), Perlis RM 1,864, Sabah RM 2,045.

## Insights

- **Kuala Lumpur is the most affordable high-wage state despite a high price level.** KL's median formal wage (RM 4,245) is 2.3× Kelantan's (RM 1,827), while its CPI index (138.1) is only ~5% above Kelantan's (131.0). Result: KL has the best affordability (32.5 CPI points per RM 1,000 wage) and the highest real purchasing power (RM 3,074 in 2010 ringgit), whereas Kelantan is the least affordable (71.7) with the weakest real wage (RM 1,395). High nominal wages in KL more than offset its higher prices.
- **The highest cost of living is in the federal territories and Selangor, not necessarily the lowest wages.** Putrajaya (CPI 145.0) and Selangor (144.7) are the most expensive states. Selangor pairs this with strong wages (RM 3,245 → affordability 44.6, real wage RM 2,243), but Putrajaya's smaller wage base (RM 2,700) makes it relatively less affordable (53.7) despite the highest price level.
- **Johor and Negeri Sembilan face an inflation–wage squeeze.** Johor has the 3rd-highest CPI (142.6) with elevated 2.3% YoY inflation but a modest median wage (RM 2,727, affordability 52.3). Negeri Sembilan records the highest state inflation (2.6% YoY) with a below-average wage (RM 2,545, affordability 54.0), so prices are outpacing incomes fastest there.
- **Borneo states have the lowest price levels but among the weakest purchasing power.** Sabah (CPI 126.6, lowest) and Sarawak (129.8, lowest inflation 0.6%) are the cheapest places to live, yet their median wages (Sabah RM 2,045; Sarawak RM 2,264) yield poor affordability (Sabah 61.9, Sarawak 57.3) and low real wages (Sabah RM 1,615; Sarawak RM 1,744) — low prices do not translate into high living standards.
- **Monetary policy is neutral-tight and not state-differentiated.** With OPR at 2.75% since July 2025 and commercial Average Lending Rate at 4.54% (Base Lending Rate 6.43%) versus 12-month fixed deposits at 2.19%, borrowing costs are ~2.35 pp above deposit returns. This uniform rate stance hits debt-servicing hardest in low-wage states (Kelantan, Perlis, Kedah), where median wages are closest to the minimum-wage floor and debt service consumes a larger share of income.

## State-level detail (latest month)

| State | CPI index (Oct 26) | CPI YoY | Median formal wage (Jun 26, RM) | Formal employees | Real wage (2010 RM) | Affordability (CPI per RM1k wage) |
|---|---|---|---:|---:|---:|---:|
| W.P. Putrajaya | 145.0 | 2.3 | 2,700 | 32,787 | 1,862 | 53.7 |
| Selangor | 144.7 | 2.1 | 3,245 | 2,033,500 | 2,243 | 44.6 |
| Johor | 142.6 | 2.3 | 2,727 | 776,158 | 1,912 | 52.3 |
| Pulau Pinang | 140.1 | 1.6 | 3,000 | 585,196 | 2,141 | 46.7 |
| W.P. Kuala Lumpur | 138.1 | 1.8 | 4,245 | 1,470,589 | 3,074 | 32.5 |
| Negeri Sembilan | 137.4 | 2.6 | 2,545 | 177,878 | 1,852 | 54.0 |
| Pahang | 136.4 | 2.2 | 2,300 | 175,646 | 1,686 | 59.3 |
| Melaka | 133.7 | 1.8 | 2,645 | 184,181 | 1,978 | 50.6 |
| Kedah | 131.5 | 2.5 | 2,064 | 257,276 | 1,570 | 63.7 |
| Terengganu | 131.1 | 1.3 | 2,164 | 149,872 | 1,651 | 60.6 |
| Kelantan | 131.0 | 1.1 | 1,827 | 98,027 | 1,395 | 71.7 |
| Perak | 130.8 | 1.5 | 2,264 | 324,681 | 1,731 | 57.8 |
| Sarawak | 129.8 | 0.6 | 2,264 | 527,146 | 1,744 | 57.3 |
| Perlis | 127.8 | 1.0 | 1,864 | 19,085 | 1,459 | 68.6 |
| W.P. Labuan | 127.6 | 2.2 | 2,145 | 18,777 | 1,681 | 59.5 |
| Sabah | 126.6 | 1.9 | 2,045 | 365,840 | 1,615 | 61.9 |

## Caveats

- CPI measures price changes, not absolute price levels; cross-state index levels are not perfectly comparable across different baskets, but DOSM uses a consistent COICOP framework.
- Wages are formal-sector only (EPF/SOCSO contributors), median, employer-state basis; informal and gig workers are excluded.
- CPI is monthly (Oct 2026) while formal wages are quarterly (Jun 2026) — matched as latest available.
- OPR/lending rates are national; no state-level interest-rate series exists.
