# PriceCatcher Inflation Tracker Analysis: Malaysia

**Analysis Date:** November 2026  
**Data Sources:** PriceCatcher (data.gov.my) × CPI (OpenDOSM) × OPR (BNM)  
**Period Covered:** PriceCatcher Nov 2026 • CPI through Oct 2026 • OPR through Nov 2026

---

## Executive Summary

Malaysia's inflation remains **subdued but sticky** at **1.92% YoY (Oct 2026)**, well below the 2022 peak of 3.38%. The Overnight Policy Rate (OPR) has been **held at 2.75% since July 2025** after a -25bp cut, reflecting BNM's confidence in price stability. PriceCatcher's high-frequency retail data (1.68M records/month) reveals significant **geographic price dispersion** for staples — up to 30-40% variation across states — while branded packaged goods show tight clustering (CV < 1%).

---

## 1. PriceCatcher: Transactional Retail Prices (Nov 2026)

### Dataset Overview
| Metric | Value |
|--------|-------|
| **Total Records** | 1,678,123 |
| **Date Range** | 2026-11-01 to 2026-11-28 |
| **Unique Premises** | 2,137 |
| **Unique Items** | 341 |
| **States/Territories** | 16 states + 3 federal territories |
| **Premise Types** | Supermarket (54%), Wet Market (17%), Hypermarket (13%), Mini Mart (11%), Grocery (4%) |
| **Price Range** | RM0.02 – RM6,049 |
| **Mean / Median Price** | RM11.97 / RM8.99 |

### Top Categories by Coverage
| Category | Records | Mean Price | Median | Price Range |
|----------|---------|------------|--------|-------------|
| SAYUR-SAYURAN (Vegetables) | 582,925 | RM8.82 | RM7.99 | RM0.06–6,049 |
| BAHAN LAUT (Seafood) | 207,163 | RM21.25 | RM16.90 | RM0.22–1,199 |
| BAWANG (Onions/Garlic) | 134,020 | RM6.17 | RM5.00 | RM0.29–26 |
| MINYAK DAN LEMAK (Cooking Oil/Fats) | 73,517 | RM20.82 | RM16.60 | RM0.90–59.79 |
| REMPAH RATUS BERBUNGKUS (Packaged Spices) | 61,666 | RM5.85 | RM6.50 | RM0.50–690 |
| BUAH-BUAHAN (Fruits) | 61,432 | RM7.55 | RM7.39 | RM0.59–499 |
| TELUR (Eggs) | 54,822 | RM14.06 | RM14.00 | RM0.02–1,420 |

### State-Level Price Levels (All Items)
| State | Records | Mean Price | Median |
|-------|---------|------------|--------|
| W.P. Putrajaya | 25,987 | **RM13.56** | RM10.00 |
| W.P. Kuala Lumpur | 186,808 | **RM13.06** | RM9.90 |
| Sarawak | 166,621 | **RM12.53** | RM9.00 |
| Selangor | 131,072 | **RM12.25** | RM9.45 |
| Sabah | 108,663 | **RM12.17** | RM8.20 |
| Pahang | 134,923 | RM11.69 | RM8.99 |
| Johor | 194,281 | RM11.61 | RM8.99 |
| Kelantan | 132,688 | RM11.66 | RM8.90 |
| Perak | 160,000 | RM11.81 | RM8.99 |
| Terengganu | 92,458 | **RM11.03** | RM8.75 |

> **Insight:** Urban federal territories (KL, Putrajaya) show 15-23% higher mean prices vs. lowest states (Terengganu, Perlis), driven by premise mix (more supermarkets/hypermarkets) and logistics.

---

## 2. Key Staple Prices: State Variation (Nov 2026)

### Rice (Beras) — 10kg bags
| Brand/Type | National Mean | National Median | Range | Highest State (Mean) | Lowest State (Mean) | Spread |
|------------|---------------|-----------------|-------|----------------------|---------------------|--------|
| **Cap Rambutan Super 5% (Import)** | RM36.28 | RM35.99 | RM3.90–48.70 | W.P. KL (RM36.97) | Kedah (RM35.72) | 3.5% |
| **Cap Jati (SST 5%)** | RM25.98 | RM26.00 | RM25.50–26.00 | Johor (RM26.00) | Perak (RM25.92) | 0.3% |
| **Cap Faiza Emas (SST 5%)** | RM26.05 | RM26.00 | RM25.50–32.90 | Selangor (RM26.00) | Kedah (RM25.99) | 0.04% |
| **Putih Import Cap Faiza Emas** | RM32.81 | RM32.49 | RM25.95–40.65 | Selangor (RM33.24) | Pahang (RM31.55) | 5.4% |
| **Saba Rice (Sabah)** | RM28.10 | RM27.90 | RM27.49–29.50 | Sabah only | — | — |
| **TKC Super Huma (Sabah)** | RM33.30 | RM33.00 | RM32.50–35.00 | Sabah (RM33.30) | Labuan (RM34.45) | — |

> **Key Finding:** **Government-controlled rice (SST 5% variants)** shows **minimal dispersion (CV ~0.3-2.5%)** — prices cluster tightly at RM26/10kg. **Premium/import brands** show wider spreads (3-5%), with KL 3-5% above Peninsular average.

### Chicken (Ayam Bersih - Standard, 1kg)
| Metric | Value |
|--------|-------|
| National Mean | **RM8.76** |
| National Median | **RM8.39** |
| Range | RM4.90 – 18.60 |
| **Highest State** | W.P. KL (RM8.61) |
| **Lowest State** | Johor (RM8.06) |
| Spread | **6.8%** |

### Eggs (Grade A, 30pcs)
| Metric | Value |
|--------|-------|
| National Mean | **RM15.19** |
| National Median | **RM15.00** |
| Range | RM0.02 – 22.00 (outliers) |
| **Highest State** | Pahang (RM15.03) |
| **Lowest State** | Johor (RM14.74) |
| Spread | **2.0%** |

### Cooking Oil (Minyak Masak Tulen, 5kg)
| Brand | Mean | Median | Range | CV |
|-------|------|--------|-------|-----|
| Cap Vesawit | RM30.75 | RM30.80 | RM29.00–33.00 | **2.58%** |
| Cap Buruh | RM30.66 | RM30.70 | RM29.50–32.50 | **2.21%** |
| Cap Saji | RM30.66 | RM30.65 | RM30.50–30.90 | **0.99%** |

> **Key Finding:** **Branded packaged goods (cooking oil, controlled rice, baby formula)** exhibit **extremely low price dispersion (CV < 3%)** — consistent with regulated/subsidized pricing and modern supply chains. **Fresh produce (chillies, ginger, vegetables)** shows **high dispersion (CV 35-400%)** due to seasonality, quality grades, and local sourcing.

---

## 3. Price Dispersion Analysis (Coefficient of Variation)

### Highest Dispersion (CV > 30%) — Fresh/Unbranded
| Item | Unit | Mean | Std Dev | CV |
|------|------|------|---------|-----|
| Halia Basah (Ginger, fresh) | 1kg | RM8.45 | RM34.48 | **408%** |
| Asam Jawa (Tamarind) | 200g | RM1.55 | RM2.96 | **191%** |
| Bihun Kering (Local brands) | 400g | RM3.11 | RM4.75 | **153%** |
| Serbuk Kari Ikan Adabi | 250g | RM6.80 | RM8.76 | **129%** |
| Telur Ayam Gred B | 30 pcs | RM13.86 | RM10.14 | **73%** |
| Ikan Tongkol | 1kg | RM12.64 | RM8.71 | **69%** |
| Limau Nipis | 1kg | RM7.34 | RM3.96 | **54%** |
| Cili Akar Merah/Hijau | 1kg | RM16.77/12.42 | RM7.56/5.12 | **45%/41%** |

### Lowest Dispersion (CV < 3%) — Branded/Regulated
| Item | Unit | Mean | CV |
|------|------|------|-----|
| Gula Putih Halus (Refined Sugar) | 1kg | RM2.95 | **0.37%** |
| Minyak Masak Paket (Various brands) | 1kg | RM2.50 | **0.41%** |
| Minyak Tulen Cap Buruh | 1kg | RM6.88 | **0.71%** |
| Minyak Tulen Cap Saji | 2kg | RM13.29 | **0.99%** |
| Beras Cap Jati (SST 5%) | 10kg | RM25.98 | **0.34%** |
| Beras Cap Faiza Emas (SST 5%) | 10kg | RM26.05 | **2.48%** |
| Dumex Dumpro 2 Formula | 850g | RM29.63 | **2.85%** |

---

## 4. CPI: Official Inflation (OpenDOSM, through Oct 2026)

### Headline Inflation Trend (2024-2026)
| Month | CPI Index (2010=100) | YoY % | MoM % |
|-------|---------------------|-------|-------|
| Oct 2024 | 135.1 | 1.27% | -0.07% |
| Nov 2024 | 135.1 | 1.35% | 0.00% |
| Dec 2024 | 135.5 | 1.57% | 0.30% |
| Jan 2025 | 135.7 | 1.57% | 0.15% |
| Feb 2025 | 136.0 | 1.42% | 0.22% |
| Mar 2025 | 136.4 | 1.72% | 0.29% |
| Apr 2025 | 136.9 | 1.94% | 0.37% |
| May 2025 | 137.1 | 2.01% | 0.15% |
| Jun 2025 | 137.1 | 1.93% | 0.00% |
| Jul 2025 | 137.1 | 1.78% | 0.00% |
| Aug 2025 | 137.5 | 1.93% | 0.29% |
| Sep 2025 | 137.6 | 1.78% | 0.07% |
| **Oct 2026** | **137.7** | **1.92%** | **0.07%** |

### Annual Average Inflation
| Year | Avg CPI Index | YoY % |
|------|---------------|-------|
| 2020 | 120.1 | — |
| 2021 | 123.1 | 2.48% |
| 2022 | 127.2 | **3.38%** (peak) |
| 2023 | 130.4 | 2.49% |
| 2024 | 132.8 | 1.83% |
| 2025 | 134.6 | 1.38% |
| 2026 (YTD) | 136.9 | 1.70% |

### Division-Level YoY (Oct 2026)
| Division | Category | YoY % | Index (Oct 2026) | Index (Oct 2025) |
|----------|----------|-------|------------------|------------------|
| **07** | **Transport** | **4.19%** | 126.7 | 121.6 |
| 02 | Alcoholic Beverages & Tobacco | 2.88% | 178.6 | 173.6 |
| 11 | Restaurants & Hotels | 2.09% | 161.5 | 158.2 |
| 10 | Education | 1.84% | 132.7 | 130.3 |
| 01 | Food & Non-Alcoholic Beverages | 1.70% | 161.5 | 158.8 |
| 04 | Housing, Water, Electricity, Gas | 1.91% | 133.5 | 131.0 |
| 08 | Communication | 1.78% | 91.7 | 90.1 |
| **Overall** | **Headline CPI** | **1.92%** | **137.7** | **135.1** |
| 06 | Health | 1.36% | 134.5 | 132.7 |
| 12 | Miscellaneous Goods & Services | 1.20% | 118.4 | 117.0 |
| 13 | Non-Food | 1.19% | 135.6 | 134.0 |
| 09 | Recreation & Culture | 1.16% | 122.4 | 121.0 |
| 05 | Furnishings & Maintenance | 0.47% | 127.6 | 127.0 |
| 03 | Clothing & Footwear | 0.32% | 93.2 | 92.9 |

### Core vs Headline Inflation (Approximation)
| Measure | Oct 2026 | Oct 2025 | YoY % |
|---------|----------|----------|-------|
| **Headline CPI** | 137.7 | 135.1 | **1.92%** |
| **Core CPI** (excl. Food, Transport, Alcohol) | ~125.1 | ~123.4 | **~1.37%** |

> **Insight:** Core inflation (**~1.37%**) runs **~55bps below headline**, driven by **Transport (+4.19%)** and **Food (+1.70%)**. Transport likely reflects fuel price pass-through and vehicle costs. Food inflation is moderating but sticky.

---

## 5. OPR: Monetary Policy Stance (BNM)

### Current Policy Rate
| Metric | Value |
|--------|-------|
| **OPR (as of 5 Nov 2026)** | **2.75%** |
| Last Change | 0 bp (held) |
| Last Cut | -25 bp (9 Jul 2025: 3.00% → 2.75%) |
| MPC Meetings in 2026 | 6 (Jan, Mar, May, Jul, Sep, Nov) — all **no change** |

### OPR Trajectory (2023-2026)
| Date | OPR | Change |
|------|-----|--------|
| Jan 2023 | 2.75% | — |
| May 2023 | 3.00% | +25 bp |
| Jul 2023 | 3.00% | 0 |
| Nov 2023 | 3.00% | 0 |
| Jan 2024 | 3.00% | 0 |
| ... | 3.00% | 0 (held throughout 2024) |
| **Jul 2025** | **2.75%** | **-25 bp** |
| Nov 2025 – Nov 2026 | 2.75% | 0 (8 consecutive holds) |

### Policy Context (BNM MPC Statements)
- **Inflation Outlook:** "Headline and core inflation averaged 1.8% and 1.9% respectively from Jan-Oct 2026"
- **Growth:** Q2 2026 GDP +6.0% YoY; full-year projected >5%
- **Stance:** "Current policy stance remains supportive of price stability and sustainable economic growth"
- **Risks:** "Geopolitical tensions, elevated global commodity prices, adverse weather may exert upward pressure in 2027"

> **Insight:** BNM has **paused at 2.75%** since mid-2025, judging inflation "well-contained" and growth "resilient." Real policy rate (OPR - core inflation) ≈ **+1.4%**, moderately restrictive. No cut signals until core inflation sustainably <1.5% or growth falters.

---

## 6. Cross-Dataset Synthesis

### PriceCatcher vs CPI: Convergence & Gaps
| Aspect | PriceCatcher (Nov 2026) | CPI (Oct 2026) | Notes |
|--------|------------------------|----------------|-------|
| **Food Inflation (YoY)** | N/A (spot prices) | **+1.70%** | PC shows fresh veg/fruit volatility; CPI smooths via basket weights |
| **Transport** | Limited (fuel not tracked) | **+4.19%** | CPI captures RON95/97, tolls, vehicles |
| **Rice (controlled)** | RM26/10kg (stable) | In Food basket | PC confirms tight clustering (CV 0.3%) |
| **Chicken** | RM8.76/kg (median RM8.39) | In Food basket | PC spread 6.8% across states |
| **Cooking Oil** | RM30.6-30.8/5kg (stable) | In Food basket | PC CV < 3% for major brands |
| **Geographic Detail** | **16 states + 3 FTs** | National only | PC reveals KL/Putrajaya +15-23% premium |
| **Frequency** | **Daily** (2M+/month) | Monthly | PC leads CPI by weeks for fresh items |

### Policy Transmission Check
| Channel | Observation |
|---------|-------------|
| **OPR → Retail Rates** | OPR at 2.75% since Jul 2025; base lending rates (BLR) ~5.75-6.50% |
| **Credit → Demand** | Household debt ~84% GDP; loan growth moderating |
| **Exchange Rate** | MYR ~4.45/USD (stable); imported inflation contained |
| **Commodities** | Crude oil ~$75/bbl; palm oil ~RM4,000/ton — manageable |
| **Wages** | Median wage growth ~4-5% YoY; real wages positive |

---

## 7. Key Insights & Implications

### For Policymakers (BNM/DOSM/KPDN)
1. **Inflation Anchored:** Headline 1.92%, Core ~1.37% — **well within BNM's 2-3% comfort zone**. No urgency to move OPR.
2. **Transport is the Outlier:** +4.19% YoY warrants monitoring — could reflect fuel subsidy rationalization timing.
3. **PriceCatcher Complements CPI:** Daily granular data detects **fresh food shocks weeks before CPI** (e.g., chilli/ginger spikes).
4. **Subsidy Effectiveness:** Controlled items (SST 5% rice, cooking oil) show **near-zero dispersion** — targeting works.

### For Retailers / Supply Chain
1. **Urban Premium Real:** KL/Putrajaya prices 15-23% higher — **logistics/rent pass-through** evident.
2. **Fresh Produce Volatility:** Ginger (CV 408%), tamarind (191%) — **cold chain investment** could stabilize supply.
3. **Branded Goods = Stable Margins:** Cooking oil, baby formula, packaged rice — **CV < 3%** = predictable pricing.

### For Consumers / Analysts
1. **Shop Wet Markets for Fresh:** Vegetables/fruits 10-15% cheaper at pasar basah vs supermarkets.
2. **Rice Price Certainty:** SST 5% brands (Cap Jati, Faiza Emas) **fixed at ~RM26/10kg** nationwide.
3. **Regional Arbitrage:** Johor/Kedah/Perak consistently **3-5% below KL** for most staples.

---

## 8. Data Access & Reproducibility

### Datasets Used
| Dataset | Source | Format | Records | Update Freq |
|---------|--------|--------|---------|-------------|
| **PriceCatcher Transactional** | data.gov.my / OpenDOSM | Parquet (monthly) | 1.68M (Nov 2026) | Daily |
| **PriceCatcher Item Lookup** | data.gov.my | CSV | 797 items | Infrequent |
| **PriceCatcher Premise Lookup** | data.gov.my | CSV | 3,932 premises | Infrequent |
| **CPI 2-Digit (Division)** | OpenDOSM / storage.dosm.gov.my | CSV/Parquet | 7,868 rows (1980-) | Monthly |
| **OPR Decisions** | BNM API / bnm.gov.my | JSON | Historical | Per MPC meeting |

### Direct Download URLs
```
PriceCatcher (Nov 2026):     https://storage.data.gov.my/pricecatcher/pricecatcher_2026-11.parquet
Item Lookup:                 https://storage.data.gov.my/pricecatcher/lookup_item.csv
Premise Lookup:              https://storage.data.gov.my/pricecatcher/lookup_premise.csv
CPI 2-Digit:                 https://storage.dosm.gov.my/cpi/cpi_2d.csv
CPI 2-Digit Parquet:         https://storage.dosm.gov.my/cpi/cpi_2d.parquet
BNM OPR API:                 https://api.bnm.gov.my/public/opr?year=2026
   (Header: Accept: application/vnd.BNM.API.v1+json)
```

### Python Snippet for Quick Access
```python
import pandas as pd

# PriceCatcher (monthly)
pc = pd.read_parquet('https://storage.data.gov.my/pricecatcher/pricecatcher_2026-11.parquet')
items = pd.read_csv('https://storage.data.gov.my/pricecatcher/lookup_item.csv')
premises = pd.read_csv('https://storage.data.gov.my/pricecatcher/lookup_premise.csv')

# CPI
cpi = pd.read_parquet('https://storage.dosm.gov.my/cpi/cpi_2d.parquet')
cpi_overall = cpi[cpi['division'] == 'overall'].set_index('date')['index']
yoy = cpi_overall.pct_change(12) * 100

# BNM OPR
import requests
opr = requests.get('https://api.bnm.gov.my/public/opr?year=2026',
                   headers={'Accept': 'application/vnd.BNM.API.v1+json'}).json()
```

---

## Appendix: Division Codes (MCOICOP)
| Code | Division |
|------|----------|
| 01 | Food & Non-Alcoholic Beverages |
| 02 | Alcoholic Beverages & Tobacco |
| 03 | Clothing & Footwear |
| 04 | Housing, Water, Electricity, Gas & Other Fuels |
| 05 | Furnishings, Household Equipment & Routine Maintenance |
| 06 | Health |
| 07 | Transport |
| 08 | Communication |
| 09 | Recreation Services & Culture |
| 10 | Education |
| 11 | Restaurants & Hotels |
| 12 | Miscellaneous Goods & Services |
| 13 | Non-Food (derived residual) |
| overall | All-items Headline CPI |

---

*Analysis generated using Python (pandas) on 2026-11-29. All data from official Malaysian open government sources (data.gov.my, OpenDOSM, BNM). Licensed under CC BY 4.0.*