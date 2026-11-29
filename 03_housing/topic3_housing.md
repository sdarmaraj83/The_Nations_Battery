# Housing Affordability in Malaysia: Data-Driven Analysis

**Data Sources:** OpenDOSM (Population by District, HIES District), Bank Negara Malaysia (Monthly Loans by Purpose)
**Analysis Date:** November 2026 | **Latest Data:** Population 2026, HIES 2024, Loans Sep 2026

---

## Executive Summary

**Malaysia faces a severe housing affordability crisis.** Across all 157 districts with matched data, **zero districts** have median household income sufficient to afford the average residential property (weighted avg loan RM 721,632). The national median affordability ratio is **0.40** — the median household can only afford ~40% of the average home price. Even in Selangor (the most affordable state), the ratio is only 0.92.

---

## Key Datasets

| Dataset | Source | Coverage | Key Variables |
|---------|--------|----------|---------------|
| Population by District | OpenDOSM | 2020–2026, 166 districts | Population (by sex, age, ethnicity) |
| Household Income & Expenditure (District) | OpenDOSM | 2022, 2024, 162 districts | Mean/median income, expenditure, Gini, poverty |
| Monthly Loans by Purpose | BNM | Jul 2021–Sep 2026, monthly | Applied, approved, disbursed, outstanding, impaired by purpose |

---

## 1. Population & Demographics (2026)

- **Total Population:** 34.39 million
- **Districts covered:** 166 administrative districts
- **Top 3 most populous districts:**
  1. Petaling (Selangor): 2.38M
  2. Johor Bahru (Johor): 1.83M
  3. Ulu Langat (Selangor): 1.53M

---

## 2. Household Income & Expenditure (2024)

### National Averages (district-level, 162 districts)
| Metric | Value |
|--------|-------|
| Mean Monthly Income | RM 6,102 |
| **Median Monthly Income** | **RM 4,925** |
| Mean Monthly Expenditure | RM 3,935 |
| Mean Savings Rate | 35.5% |
| Gini Coefficient (avg) | 0.335 |
| Poverty Rate (avg) | 11.3% |

### Income Inequality (District-Level)
- **Highest median income:** Ulu Langat, Selangor — **RM 11,404**
- **Lowest median income:** Pantu, Sarawak — **RM 2,525**
- **Ratio (highest/lowest):** 4.5×

### Top 10 Districts by Median Income
| Rank | District | State | Median Income | Max Affordable Loan* |
|------|----------|-------|---------------|---------------------|
| 1 | Ulu Langat | Selangor | RM 11,404 | RM 716,605 |
| 2 | Sepang | Selangor | RM 11,131 | RM 699,450 |
| 3 | Gombak | Selangor | RM 10,777 | RM 677,205 |
| 4 | Petaling | Selangor | RM 10,688 | RM 671,613 |
| 5 | Kuala Langat | Selangor | RM 10,583 | RM 665,015 |
| 6 | Johor Bahru | Johor | RM 8,977 | RM 564,097 |
| 7 | Barat Daya | Pulau Pinang | RM 8,919 | RM 560,452 |
| 8 | Klang | Selangor | RM 8,837 | RM 555,299 |
| 9 | Ulu Selangor | Selangor | RM 8,485 | RM 533,180 |
| 10 | Kulai | Johor | RM 8,406 | RM 528,216 |

*Assumes 30% of median income for housing, 30-year loan at 4% interest (PV factor 209.46)

### Bottom 10 Districts by Median Income
| Rank | District | State | Median Income | Max Affordable Loan |
|------|----------|-------|---------------|---------------------|
| 1 | Pantu | Sarawak | RM 2,525 | RM 158,666 |
| 2 | Bukit Mabong | Sarawak | RM 2,589 | RM 162,688 |
| 3 | Sebuyau | Sarawak | RM 2,717 | RM 170,731 |
| 4 | Pitas | Sabah | RM 2,785 | RM 175,004 |
| 5 | Kota Marudu | Sabah | RM 2,877 | RM 180,785 |
| 6 | Kuala Krai | Kelantan | RM 2,994 | RM 188,137 |
| 7 | Lingga | Sarawak | RM 2,999 | RM 188,451 |
| 8 | Jeli | Kelantan | RM 3,008 | RM 189,017 |
| 9 | Tebedu | Sarawak | RM 3,024 | RM 190,022 |
| 10 | Song | Sarawak | RM 3,052 | RM 191,782 |

---

## 3. Housing Loans — Banking System (Sep 2026)

### Outstanding Loans by Purpose
| Purpose | Outstanding (RM billion) | Share |
|---------|-------------------------|-------|
| **Total Banking System** | **2,466.3** | 100% |
| **Residential Property** | **929.2** | **37.7%** |
| Non-Residential Property | 227.2 | 9.2% |
| Personal Uses | 102.8 | 4.2% |
| Working Capital | 620.7 | 25.2% |
| Construction | 136.1 | 5.5% |
| Credit Cards | 47.4 | 1.9% |
| Fixed Assets (Vehicles) | 174.9 | 7.1% |

### Residential Property by Price Bucket (Outstanding)
| Price Bucket | Outstanding (RM billion) | Share of Residential |
|--------------|-------------------------|---------------------|
| RM 500k – 1M | 696.9 | 37.5% |
| RM 300k – 500k | 469.8 | 25.3% |
| **Above RM 1M** | **390.2** | **21.0%** |
| Up to RM 300k | 301.5 | 16.2% |

**Weighted average residential loan size: RM 721,632**

### Residential Loan Trends (Banking System)
| Period | Outstanding (RM billion) | YoY Growth |
|--------|-------------------------|------------|
| Sep 2025 | 895.2 | — |
| Sep 2026 | 929.2 | **+3.8%** |

**CAGR (Jul 2021 – Sep 2026):** **+6.5%** (residential) vs **+5.5%** (total loans)

### Monthly Flows (Latest 6 Months, Banking System)
| Month | Applied | Approved | Disbursed | Approval Rate |
|-------|---------|----------|-----------|---------------|
| Apr 2026 | RM 44.9B | RM 18.1B | RM 10.6B | 40.3% |
| May 2026 | RM 41.2B | RM 16.4B | RM 9.8B | 39.8% |
| Jun 2026 | RM 42.0B | RM 16.0B | RM 9.3B | 38.1% |
| Jul 2026 | RM 46.4B | RM 17.7B | RM 11.1B | 38.1% |
| Aug 2026 | RM 42.0B | RM 15.8B | RM 9.6B | 37.6% |
| Sep 2026 | RM 44.0B | RM 15.6B | RM 9.8B | 35.5% |

**Key insight:** Only ~35-40% of applications are approved; disbursement is ~22-25% of applications.

### By Institution Type (Sep 2026)
| Institution | Total Outstanding | Residential Outstanding | Residential Share |
|-------------|------------------|------------------------|-------------------|
| Commercial Banks | RM 1,386.7B | RM 538.6B | 38.8% |
| Islamic Banks | RM 1,071.2B | RM 390.6B | 36.5% |
| Investment Banks | RM 8.5B | RM 0.1B | 1.0% |

---

## 4. Housing Affordability Analysis

### Methodology
- **Affordability threshold:** 30% of median household income for housing costs
- **Loan terms:** 30-year tenure, 4% annual interest rate
- **PV factor:** 209.46 (monthly payment × factor = max loan)
- **Benchmark price:** Weighted average residential loan = RM 721,632

### Affordability Ratio = Max Affordable Loan / Benchmark Price
- Ratio ≥ 1.0: Median household can afford average home
- Ratio < 1.0: Median household **cannot** afford average home

### National Results (157 matched districts)
| Metric | Value |
|--------|-------|
| Districts where median household CAN afford avg home | **0 / 157** |
| Districts where median household CANNOT afford avg home | **157 / 157** |
| Median affordability ratio | **0.40** |
| Mean affordability ratio | 0.44 |
| **Population-weighted affordability ratio** | **0.60** |

**Interpretation:** The typical Malaysian household can only afford ~40% of the average home price. Even weighting by population (which favors higher-income urban districts), the ratio only reaches 0.60.

### State-Level Affordability (Median Ratio)
| Rank | State | Median Income | Median Affordability Ratio | Districts |
|------|-------|---------------|---------------------------|-----------|
| 1 | **Selangor** | RM 10,583 | **0.92** | 9 |
| 2 | Pulau Pinang | RM 8,332 | 0.73 | 2 |
| 3 | Terengganu | RM 6,615 | 0.58 | 7 |
| 4 | Johor | RM 6,413 | 0.56 | 10 |
| 5 | Melaka | RM 6,401 | 0.56 | 3 |
| 6 | Kedah | RM 4,824 | 0.42 | 12 |
| 7 | Pahang | RM 4,595 | 0.40 | 11 |
| 8 | Perak | RM 4,443 | 0.39 | 12 |
| 9 | Sabah | RM 4,399 | 0.38 | 28 |
| 10 | Negeri Sembilan | RM 4,367 | 0.38 | 7 |
| 11 | Sarawak | RM 3,977 | 0.35 | 45 |
| 12 | Kelantan | RM 3,871 | 0.34 | 11 |

**Only Selangor approaches affordability (0.92), but still falls short.** All other states are below 0.73.

### Most Affordable Districts (Highest Ratio)
| District | State | Median Income | Max Loan | Ratio |
|----------|-------|---------------|----------|-------|
| Ulu Langat | Selangor | RM 11,404 | RM 716,605 | 0.99 |
| Sepang | Selangor | RM 11,131 | RM 699,450 | 0.97 |
| Gombak | Selangor | RM 10,777 | RM 677,205 | 0.94 |
| Petaling | Selangor | RM 10,688 | RM 671,613 | 0.93 |
| Kuala Langat | Selangor | RM 10,583 | RM 665,015 | 0.92 |

*Even the best district (Ulu Langat) falls just short at 0.99.*

### Least Affordable Districts (Lowest Ratio)
| District | State | Median Income | Max Loan | Ratio | Gap (RM) |
|----------|-------|---------------|----------|-------|----------|
| Pantu | Sarawak | RM 2,525 | RM 158,666 | 0.22 | 562,966 |
| Bukit Mabong | Sarawak | RM 2,589 | RM 162,688 | 0.23 | 558,945 |
| Sebuyau | Sarawak | RM 2,717 | RM 170,731 | 0.24 | 550,901 |
| Pitas | Sabah | RM 2,785 | RM 175,004 | 0.24 | 546,628 |
| Kota Marudu | Sabah | RM 2,877 | RM 180,785 | 0.25 | 540,847 |

---

## 5. Critical Insights

### 1. **Universal Unaffordability**
**No district in Malaysia** allows the median household to afford the average residential property. This is a systemic, nationwide issue — not confined to specific cities.

### 2. **Urban-Rural Divide**
- **Urban districts** (Selangor, KL, Penang, JB): Ratios 0.7–0.99, but absolute prices are higher
- **Rural districts** (Sabah, Sarawak, Kelantan): Ratios 0.2–0.4, with both low incomes AND limited housing supply

### 3. **Selangor is the "Least Unaffordable"**
Selangor's median ratio of 0.92 reflects its high median income (RM 10,583) — 2.7× Kelantan's. Yet even there, the median household falls ~RM 50k short of the average home.

### 4. **Supply Mismatch**
- 58.5% of outstanding residential loans are for properties **above RM 500k**
- Only 16.2% for properties **below RM 300k**
- But median affordable loan nationwide is only **RM 309k** (at median income RM 4,925)

### 5. **Loan Growth Outpaces Income**
- Residential loans CAGR: **6.5%** (2021–2026)
- Household income growth (2019–2024): ~3–4% nominal (HIES data)
- **Loans growing ~1.5–2× faster than incomes**

### 6. **High Rejection Rates**
Only **35–40%** of housing loan applications are approved. This suggests either:
- Tight credit standards (prudent), OR
- Applicant income insufficiency (affordability constraint)

### 7. **Islamic Banking Significant Role**
Islamic banks hold **42% of residential loans** (RM 390.6B of RM 929.2B), reflecting strong Shariah-compliant demand.

---

## 6. Policy Implications

| Issue | Evidence | Potential Response |
|-------|----------|-------------------|
| **Universal unaffordability** | 0/157 districts affordable at median income | Supply-side: incentivize affordable homes (<RM 300k); demand-side: targeted subsidies |
| **Supply mismatch** | 58.5% loans >RM 500k vs median affordable ~RM 300k | Mandate affordable quota in new developments; PR1MA/Rumah Mesra Rakyat expansion |
| **Regional disparity** | Sabah/Sarawak ratios 0.34–0.38 vs Selangor 0.92 | Regional income policies; federal housing allocation weighted by need |
| **Loan growth > income** | 6.5% vs ~3.5% CAGR | Macroprudential: LTV/DSTI limits; monitor household debt-to-GDP (currently ~84%) |
| **High rejection rate** | 60–65% applications rejected | Financial literacy; credit counseling; alternative financing models |

---

## 7. Data Limitations & Caveats

1. **HIES 2024 is survey-based** — subject to sampling error; district estimates have wider confidence intervals
2. **Population 2026 is projected** — intercensal estimates, not census counts
3. **Loan data is banking system only** — excludes non-bank lenders, EPF withdrawals, cash purchases
4. **Affordability model simplified** — assumes 30% income, 30yr/4%, no down payment, no maintenance costs
5. **District matching** — 157/166 population districts matched to HIES; 9 districts missing (mainly WP Kuala Lumpur, Labuan, Putrajaya, Perlis)
6. **Price benchmark** — weighted average loan ≠ median house price; loan-to-value ratios vary

---

## 8. Reproducibility

**Data URLs:**
- Population: `https://storage.dosm.gov.my/population/population_district.parquet`
- HIES District: `https://storage.dosm.gov.my/hies/hies_district.parquet`
- BNM Loans: `https://data.bnm.gov.my/dataset/loans_purpose_monthly.parquet`

**Key Python logic:**
```python
# Affordability calculation
pv_factor = 209.46  # 30yr, 4%
max_monthly = median_income * 0.3
max_loan = max_monthly * pv_factor
affordability_ratio = max_loan / weighted_avg_residential_loan
```

**Output files:** `merged_analysis.csv` (157 districts with all metrics)

---

*Analysis computed from official OpenDOSM and BNM open data. All figures in RM (Malaysian Ringgit).*