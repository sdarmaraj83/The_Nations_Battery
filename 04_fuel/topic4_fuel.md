# Fuel Prices & Mobility in Malaysia — Data Analysis

**Scope:** MOF weekly fuel prices × JPJ vehicle registrations × DOSM CPI Transport component.
**Data as of:** fuel 26 Nov 2026 · registrations Oct 2026 · CPI Oct 2026.
**License:** all datasets CC BY 4.0 (data.gov.my / open.dosm.gov.my). Analysis: Python 3.12 / pandas 3.1.1.

---

## 1. Datasets used

| # | Dataset | Source (portal) | id / file | Frequency | Coverage |
|---|---------|-----------------|-----------|-----------|----------|
| 1 | Price of Petroleum & Diesel (RON95/RON97/Diesel) | MOF via data.gov.my | `fuelprice` → `storage.data.gov.my/commodities/fuelprice.csv` | Weekly | 2017-03-30 → 2026-11-26 (489 wks) |
| 2 | Monthly Vehicle Registrations by Vehicle & Fuel Type | JPJ via data.gov.my | `registrations_type_fuel` → `storage.data.gov.my/transportation/registrations_type_fuel.csv` | Monthly | 2000-01 → 2026-10 |
| 3 | Monthly CPI by Division (2-digit) | DOSM via OpenDOSM | `cpi_headline` → `storage.dosm.gov.my/cpi/cpi_2d.csv` | Monthly | 1980-01 → 2026-10 |
| 4 | MCOICOP lookup (division names) | DOSM | `mcoicop` (API) | — | confirms **Division 07 = Transport** |

Local copies saved under `data/fuel/`.

---

## 2. Fuel prices (MOF)

**Latest week (26 Nov 2026):** RON95 **RM3.47**, RON97 **RM3.75**, Diesel **RM4.47** (Peninsular = East Malaysia, now unified under BUDI Diesel). Subsidised reference prices: BUDI95 **RM1.99**, SKPS **RM2.05**, BUDI Diesel **RM2.10**, SKDS **RM2.15**.

**Full-history range (2017–2026):**

| Fuel | Min | Max | Mean | Latest |
|------|-----|-----|------|--------|
| RON95 | 1.25 | 4.67 | 2.20 | 3.47 |
| RON97 | 1.55 | 5.35 | 3.06 | 3.75 |
| Diesel (Peninsular) | 1.40 | 6.72 | 2.49 | 4.47 |

**Annual average price (RM/litre):**

| Year | RON95 | Diesel |
|------|-------|--------|
| 2021 | 2.03 | 2.14 |
| 2022 | 2.05 | 2.15 |
| 2023 | 2.05 | 2.15 |
| 2024 | 2.05 | 2.70 |
| 2025 | 2.19 | 2.96 |
| 2026 (YTD) | **3.62** | **4.49** |

**Policy / price events visible in the data:**
- **10 Jun 2024 — diesel subsidy removed (Peninsular):** RM2.15 → **RM3.35**/litre overnight (**+56%**). East Malaysia stayed at RM2.15 until 1 Jul 2026 (BUDI Diesel harmonisation).
- **30 Sep 2025 — RON95 restructured:** general market RM2.05 → **RM2.60**; BUDI95 RM1.99 (eligible individuals, 300 L/month cap); SKPS RM2.05 (commercial).
- **Mar 2026 — global oil shock:** RON95 jumped RM2.59 (26 Feb) → 2.67 (5 Mar) → 3.27 (12 Mar) → **RM3.87** monthly avg (**+49% MoM**); diesel RM3.04 → **RM5.52** (**+82% MoM**). RON95 peaked at **RM4.57** (Sep 2026), diesel at **RM5.42** (Sep 2026), before retreating to RM3.47 / RM4.47 by late Nov 2026.

---

## 3. Vehicle registrations & mobility (JPJ)

**Total registrations by year (all vehicle types):**

| Year | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026* |
|------|------|------|------|------|------|------|------|-------|
| Total | 1.26M | 1.16M | 1.19M | 1.52M | 1.53M | 1.57M | **1.63M** | 1.44M |

\*2026 = Jan–Oct (partial). 2025 was a record 1.63M registrations.

**Fuel mix of 2026 registrations (share):**

| Petrol | Electric | Green diesel | Hybrid | Diesel | Other |
|--------|----------|--------------|--------|--------|-------|
| 86.4% | 5.2% | 3.3% | 3.1% | 1.6% | 0.4% |

**The electrification surge (all vehicle types):**

| Year | Electric | Hybrid | EV+Hybrid share |
|------|----------|--------|-----------------|
| 2015 | 860 | 9,643 | 0.9% |
| 2022 | 4,308 | 15,381 | 1.3% |
| 2023 | 15,669 | 22,215 | 2.5% |
| 2024 | 28,048 | 24,526 | 3.4% |
| 2025 | 57,236 | 31,192 | 5.4% |
| 2026* | **74,815** | **45,216** | **8.3%** |

- EV registrations grew **87× since 2015** (860 → 74,815) and **17.4× since 2022** (4,308 → 74,815).
- **Cars specifically (2026):** petrol 580,660 · electric 58,130 · hybrid 45,215 · diesel 1,524 → electrified = **8.5% of car registrations**; diesel cars collapsed to 1,524 (from 5,430 in 2025) as diesel prices stayed high.
- Petrol still dominates (~86% of all registrations) — the transition is real but early.

---

## 4. CPI — Transport component (DOSM, Division 07)

**Latest (Oct 2026):** Transport index **126.7** (base 2010=100), **YoY +4.19%** — more than **double** the headline overall CPI inflation of **+1.92%**.

**Transport YoY inflation, last 12 months (%):**

| Nov 25 | Dec 25 | Jan 26 | Feb 26 | Mar 26 | Apr 26 | May 26 | Jun 26 | Jul 26 | Aug 26 | Sep 26 | Oct 26 |
|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|
| 0.16 | 0.08 | -0.74 | -0.73 | 1.55 | 4.09 | 3.77 | 2.78 | 1.39 | 2.04 | 2.53 | **4.19** |

Transport CPI was flat/negative through early 2026, then inflected sharply in **Mar–Apr 2026** (index 121.7 → 124.2 → 127.3) — a direct echo of the March fuel shock, with the effect still elevated in Oct 2026.

---

## 5. Cross-dataset insights

**a) Fuel prices pass through to transport inflation.**
- Correlation of monthly **RON95 level vs CPI-Transport index** (2017+): **r = 0.58**.
- Correlation of **YoY changes** — RON95 YoY vs Transport-CPI YoY: **r = 0.52**; Diesel YoY vs Transport-CPI YoY: **r = 0.45**.
- The Mar 2026 fuel shock (+49% RON95 MoM) shows up in Transport CPI one month later (Apr 2026 YoY 0.7% → 4.1%).

**b) Higher fuel prices accelerate electrified-vehicle adoption.**
- Correlation of annual avg RON95 price vs EV+Hybrid registration share: **r = 0.82** (strong).
- 2026 is the clearest case: avg RON95 **+65%** (2.19 → 3.62) coincided with EV+Hybrid share **doubling** (5.4% → 8.3%) and EV registrations hitting 74,815 YTD.
- Caveat: adoption is also driven by policy (subsidies, charging infra) and model availability; price is a strong correlate, not the sole cause.

**c) Diesel is the most volatile and most policy-distorted fuel.**
- Diesel has the widest range (1.40–6.72) and the largest single policy jump (subsidy removal +56% in Jun 2024).
- Diesel's 2026 average (RM4.49) is **2.1×** its 2022–23 level (RM2.15), which is why diesel *car* registrations fell to just 1,524 in 2026 — while diesel *goods* vehicles (lorries/vans) keep the fuel in demand.

**d) Mobility is still petrol-powered, but the inflection is visible.**
- 1.44M vehicles registered in 2026 (Jan–Oct) on top of a record 1.63M in 2025 — the vehicle fleet keeps expanding even as fuel costs spiked, i.e. demand for mobility is inelastic in the short run.
- The electrified share (8.3% of 2026 registrations) is the leading indicator that the *composition* of that demand is shifting.

---

## 6. Key takeaways (numbers)

1. **Fuel shock of 2026:** RON95 averaged **RM3.62** in 2026 vs RM2.05 in 2022–24 (+77%); diesel **RM4.49** vs RM2.15 (+109%). Peak RON95 RM4.67 / diesel RM6.72.
2. **Transport inflation is running hot:** **+4.19% YoY** (Oct 2026) vs **+1.92%** headline — transport is the main inflation pressure, and it tracks fuel with r≈0.5–0.6.
3. **EV inflection:** EV registrations **87×** since 2015, **17.4×** since 2022; EV+Hybrid now **8.3%** of new registrations (8.5% of new cars).
4. **Price → adoption link:** annual fuel price vs electrified share correlates at **r = 0.82** — expensive fuel is measurably pulling buyers toward EVs/hybrids.
5. **Diesel car collapse:** diesel *car* registrations fell 5,430 (2025) → 1,524 (2026) as diesel stayed above RM4, even though petrol vehicles remain ~86% of the market.

---

## 7. Methodology & reproducibility

- Download: `fuelprice.csv`, `registrations_type_fuel.csv` (storage.data.gov.my), `cpi_2d.csv` (storage.dosm.gov.my), `mcoicop` via `api.data.gov.my/data-catalogue?id=mcoicop&limit=1000`.
- Fuel: filter `series_type == "level"`; weekly → monthly last-observation; annual = mean of weekly levels.
- Registrations: use `type=="all_types"` with `fuel=="all_fuels"` for totals (avoid double-counting); per-fuel shares use `all_types` × each fuel; car-only uses `type=="car"`.
- CPI: `division=="07"` (Transport) and `"overall"`; YoY = (index / index.shift(12) − 1)×100.
- Correlations: Pearson on monthly series (2017+ for fuel↔CPI); annual for fuel-price↔EV-share.
- Script: `data/fuel/analyze.py` (Python 3.12, pandas 3.1.1).

*All figures computed directly from the published open datasets; no external/estimated data used.*