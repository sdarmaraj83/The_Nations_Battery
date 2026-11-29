# Vehicle Demand vs Credit in Malaysia

**Datasets used**
- JPJ vehicle registrations — data.gov.my (`registrations_type_fuel.csv`, monthly 2000-01 to 2026-10; `vehicles_2026.csv`, transactional 2026)
- GDP by state — OpenDOSM (`gdp_state_real_supply.csv`, annual 2015-2025, constant 2015 prices, RM million)
- BNM lending/deposit rates — data.gov.my / data.bnm.gov.my (`interest_rates.csv`, monthly 1997-01 to 2026-06)

All figures below are computed directly from these files.

---

## 1. Vehicle demand (JPJ registrations)

Total vehicle registrations reached an all-time high in 2025:

| Year | Total registrations | Cars | Motorcycles |
|------|--------------------:|-----:|------------:|
| 2019 | 1,259,019 | 612,973 | — |
| 2020 (COVID) | 1,163,998 | 552,359 | — |
| 2021 | 1,192,859 | 530,057 | — |
| 2022 | 1,522,725 | 744,762 | 719,042 |
| 2023 | 1,533,304 | 832,347 | 642,864 |
| 2024 | 1,570,670 | 856,292 | 656,511 |
| 2025 | 1,629,552 | 870,327 | 704,715 |
| 2026 (Jan–Oct) | 1,442,455 | 716,764 | 678,502 |

Key movements:
- **Cars**: +11.8% YoY in 2023 (744,762 → 832,347), +2.9% in 2024, +1.6% in 2025 (870,327 — record). 2026 (10 months) already at 716,764, on track to exceed 2025.
- **COVID shock**: car registrations fell 9.9% in 2020 (612,973 → 552,359), bottoming in 2021 (530,057), then rebounded sharply.
- **Motorcycles**: record 704,715 in 2025 (+7.3% vs 2024), roughly half of car volume.

Demand is structurally strong: 2025 total registrations (1.63M) are ~40% above the 2019 pre-COVID level (1.26M).

---

## 2. Credit cost (BNM lending rates, commercial banks)

| Rate | Jan 2022 | Jan 2023 | Jan 2024 | Jan 2025 | Jun 2026 |
|------|---------:|---------:|---------:|---------:|---------:|
| Base Rate (BR) | 2.96% | 3.46% | 3.71% | 3.71% | 3.46% |
| Base Lending Rate (BLR) | — | — | — | — | 6.43% |
| Average Lending Rate (ALR) | 3.28% | 4.97% | 5.40% | 5.06% | 4.54% |
| Weighted ALR (WALR) | — | — | — | — | ~4.69% |

Credit-cost cycle:
- ALR fell to a COVID-era low of **3.28% (2022)**, then tightened to a peak of **5.40% (2024)**, and has been easing since, to **4.54% (Jun 2026)**.
- BR followed the same arc: 2.96% (2022) → 3.71% (2024–25) → 3.46% (2026).
- BLR has been stable at **6.43%**.

---

## 3. Demand vs credit — the relationship

- **Correlation (monthly, Jul 2022–Jun 2026, overlapping period):** registrations vs BR = **−0.14**; vs ALR = **−0.25**. Weakly negative: higher lending rates are modestly associated with lower monthly registrations, but the relationship is not dominant.
- **More telling:** registrations kept climbing to a record 1.63M in 2025 even while ALR was at/near its peak (5.06–5.40%). Vehicle demand through 2022–2025 was driven mainly by the post-COVID rebound and pent-up demand, not by cheap credit.
- Since late 2025, rates have eased (ALR 5.06% → 4.54%; BR 3.71% → 3.46%) while registrations remain at record levels — lower borrowing costs are now a tailwind rather than a constraint.

Read: credit cost is a secondary modulator of Malaysian vehicle demand; income, new-model cycles, and motorcycle affordability appear to be the stronger drivers.

---

## 4. State dimension — GDP (OpenDOSM) as proxy for vehicle-market potential

State-level registrations cannot be robustly cross-tabbed with GDP: 87.2% of 2026 car registrations are recorded via "Rakan Niaga" (dealers) with no state tag, and only ~92k cars are assigned to a JPJ state office in 2026. State GDP is therefore used as the economic proxy for where vehicle demand pressure is likely greatest.

Overall GDP, constant 2015 prices (RM million):

| State | 2024 | 2025 | Growth 2024 | Growth 2025 |
|-------|-----:|-----:|------------:|------------:|
| Selangor | 432,930 | 460,114 | 6.4% | 6.3% |
| W.P. Kuala Lumpur | 251,947 | 265,104 | — | — |
| Sarawak | 148,189 | 153,511 | 3.8% | 3.6% |
| Johor | 158,348 | 170,947 | 6.5% | 8.0% |
| Pulau Pinang | 121,437 | 130,283 | 4.7% | 7.3% |
| Perak | 86,620 | 91,529 | 4.8% | 5.7% |
| Sabah | 84,506 | 88,774 | 1.2% | 5.1% |
| Pahang | 68,754 | 70,962 | 3.2% | 5.8% |
| Kedah | 54,102 | 56,303 | 4.1% | 4.2% |
| Negeri Sembilan | 54,335 | 55,767 | 2.6% | 4.6% |
| Melaka | 48,844 | 50,286 | 3.0% | 4.2% |
| Terengganu | 39,951 | 40,597 | 1.6% | 4.5% |
| Kelantan | 28,599 | 29,776 | 4.1% | 3.3% |
| W.P. Putrajaya | 13,702 | 14,366 | — | 2.0%* |
| W.P. Labuan | 8,553 | 8,700 | — | 1.7%* |

(*2025 growth for WP Putrajaya/Labuan not shown in growth extract.)

State takeaways:
- **Selangor is the largest state economy** (RM460 bil, 2025) — consistent with being the biggest vehicle market.
- **Johor is the fastest-growing state** (8.0% in 2025, ahead of the national 5.2%), followed by **Pulau Pinang (7.3%)** — these are the states where vehicle demand is likely expanding fastest.
- Johor (+RM12.6 bil), Selangor (+RM27.2 bil), KL (+RM13.2 bil) and Penang (+RM8.8 bil) together contributed ~73% of Malaysia's 2025 GDP increase — the same corridor that dominates vehicle demand.

---

## 5. Synthesis

- **Demand:** Malaysian vehicle registrations are at record highs (1.63M total / 870k cars in 2025), ~40% above pre-COVID 2019. Cars and motorcycles both at records.
- **Credit:** Borrowing cost peaked in 2024 (ALR 5.40%, BR 3.71%) and eased through 2025–26 (ALR 4.54%, BR 3.46% by Jun 2026).
- **Link:** The demand–credit correlation is weak (−0.14 to −0.25). Record registrations in 2025 occurred despite elevated rates, indicating demand is driven more by the post-COVID rebound and product cycle than by credit cost. The ongoing rate easing should support, not drive, demand going forward.
- **State:** Selangor is the largest economic base; Johor and Penang are the fastest-growing (8.0%, 7.3% in 2025) — the likely fastest-growing vehicle markets. A rigorous state-level registrations × GDP join is not possible with published data because most registrations lack a state tag.

**Caveats:** Registrations = vehicles registered for road use, not sales/imports. Lending rates are general commercial-bank rates, not auto-loan-specific (hire-purchase rates are capped under the Hire-Purchase Act 1967). GDP is annual; registrations are monthly. JPJ transactional file covers only 2026 for state-level work.
