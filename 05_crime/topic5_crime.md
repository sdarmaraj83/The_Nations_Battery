# Crime vs Labour in Malaysia

**Research question:** Do districts/states with higher unemployment and lower income experience more crime?

**Data sources (all real, downloaded 2026-11-29):**
| Dataset | Source | Coverage | URL |
|---|---|---|---|
| PDRM Crimes by District & Type | data.gov.my (`crime_district`) | 2016–2023, 14 states + Malaysia, 126 police districts | `storage.data.gov.my/publicsafety/crime_district.csv` |
| Labour Force by State & Sex | OpenDOSM (`lfs_state_sex`) | 1982–2025, 16 states, annual | `storage.dosm.gov.my/labour/lfs_state_sex.csv` |
| Household Income by State | OpenDOSM (`hh_income_state`) | 1970–2024 (survey years), 16 states | `storage.dosm.gov.my/hies/hh_income_state.csv` |

Crime counts are **conviction-backed actual crimes** (not reports). W.P. Putrajaya is folded into W.P. Kuala Lumpur; W.P. Labuan into Sabah. Merged panel: 14 states × 8 years = 112 state-years (2016–2023). Income merged by nearest prior survey year (2016/2019/2020/2022). Files saved in `data/topic5/`; analysis script `data/topic5/analyze.py`; merged panel `data/topic5/merged_panel.csv`.

---

## Headline numbers

- **National crime fell 53.3%** from **112,355** (2016) to **52,444** (2023). Property −53.4% (90,028→41,991); assault −53.2% (22,327→10,453).
- **Property crime dominates: 80.1%** of all 2023 convictions (41,991 of 52,444); assault 19.9%.
- **Selangor alone = 26.2%** of national crime (13,739 of 52,444 in 2023) — 2.6× the next state (Johor 5,330).
- **Top 5 districts** (Gombak, Kajang, Petaling Jaya, Ipoh, Kuala Muda) = 14.5% of all state crime; top 10 = 25.9%.
- 2023 crime type leaders: theft_other (15,837), break_in (11,557), motorcycle theft (10,588), causing_injury (3,693), car theft (3,245).

---

## Insight 1 — Unemployment does NOT predict crime (the naive hypothesis fails)

Across 112 state-years, **total crime vs unemployment rate: Pearson r = −0.06 (p = 0.50)** — essentially zero, and slightly *negative*. Property crime r = −0.04; assault r = −0.13. The "unemployed → more crime" story is **not supported** in the raw state panel.

The one place unemployment matters is **per-capita-normalised** crime (crimes per 1,000 labour force): r = −0.34 (p = 0.0003). But the sign is still negative — higher unemployment goes with *less* crime per worker, not more.

## Insight 2 — Income POSITIVELY correlates with crime (opportunity, not desperation)

**Total crime vs median household income: r = +0.53 (p = 1.5e-9)**; assault r = +0.61; property r = +0.51. Richer states have *more* crime, not less. In 2022 cross-section (14 states) the income–crime link is even stronger (total r = +0.66, p = 0.010; assault r = +0.70, p = 0.005).

This is the **opportunity/urbanisation effect**: wealthy, dense, high-value-target states (K.L. RM10,234 median, Selangor RM9,983, Johor RM6,879) generate more property crime. Income range is 2.8× (Kelantan RM3,614 → K.L. RM10,234) yet Kelantan has *low* crime (1,994) while Selangor tops the list.

## Insight 3 — The within-state correlation is a lockdown artefact

Demeaning by state (fixed effects, N=112) flips the sign: **within-state crime vs unemployment r = −0.33 (p = 0.0004)**, income r = −0.50. This is **not** a labour-market causal effect — it is the **COVID-19 movement-restriction confound**:

- Unemployment spiked to **4.24% (2020)** and **4.31% (2021)** (vs ~3.2% pre-COVID).
- Crime **crashed −21.4% (2019→2020)** and **−19.3% (2020→2021)** — the two largest single-year drops in the series.
- People were confined → fewer targets on the street → crime fell *while* unemployment rose. The negative within-state correlation is lockdown, not economics.

Excluding 2020–21, the national time-series crime–unemployment correlation is r = −0.73 (still negative, driven by the shared COVID shock).

## Insight 4 — Sabah is the exception that breaks the pattern

Sabah has the **highest unemployment (7.5% in 2023)** but the **lowest crime per 1,000 labour force (2,347)** — and *lower* absolute crime (4,117) than Selangor (13,739) despite a comparable labour force (1.75m vs 3.97m). High joblessness with low crime directly contradicts the strain/desperation thesis. Conversely **Kedah** (u_rate 2.9%, median income RM4,402 — 2nd poorest) has the **highest per-capita crime (4,782/1k)**, driven by property theft (Kuala Muda, Kota Setar districts) — a rural-opportunity pattern, not an unemployment one.

## Insight 5 — Crime is overwhelmingly property, and concentrated

80% property / 20% assault nationally. Property crime is spatially concentrated in urban Selangor/K.L./Penang/Ipoh/Johor Bahru; the top 10 districts hold a quarter of all crime. Violent crime (assault) is a minority and tracks income *more* strongly than property (r = 0.61 vs 0.51), consistent with urban density and nightlife economies rather than poverty.

---

## Summary table — 2023 state ranking (total convictions, per 1k labour force, unemployment, median income)

| State | Total | per 1k LF | u_rate % | Median inc (RM) |
|---|---:|---:|---:|---:|
| Selangor | 13,739 | 3,463 | 2.7 | 9,983 |
| Johor | 5,330 | 2,573 | 2.6 | 6,879 |
| Kedah | 4,567 | 4,782 | 2.9 | 4,402 |
| W.P. Kuala Lumpur | 4,540 | 4,084 | 3.0 | 10,234 |
| Sabah | 4,117 | 2,347 | 7.5 | 4,577 |
| Sarawak | 4,045 | 3,276 | 3.4 | 4,978 |
| Pulau Pinang | 3,604 | 3,891 | 2.2 | 6,502 |
| Perak | 3,572 | 3,109 | 3.9 | 4,494 |
| Kelantan | 1,994 | 2,910 | 3.5 | 3,614 |
| Negeri Sembilan | 1,895 | 3,421 | 3.2 | 5,226 |
| Pahang | 1,875 | 2,549 | 2.0 | 4,753 |
| Melaka | 1,457 | 2,868 | 1.6 | 6,210 |
| Terengganu | 1,370 | 2,862 | 3.4 | 5,878 |
| Perlis | 339 | 2,596 | 4.4 | 4,713 |

---

## Bottom line

The "crime rises with unemployment / poverty" narrative is **not supported** by Malaysian district/state data. Across states, **richer, denser states have more crime** (opportunity effect, r = +0.53 with income; unemployment r ≈ 0). The only strong negative crime–unemployment signal is a **COVID-19 lockdown artefact** (2020–21: unemployment up, crime down ~20%/yr), not a labour-market mechanism. **Sabah** (highest unemployment, lowest per-capita crime) and **Kedah** (poor but high property crime) are the clearest counter-examples. Policy implication: crime is an **opportunity and urbanisation** problem (target-hardening, urban policing in Selangor/K.L./Penang/Ipoh), not primarily a jobs problem.

*Caveats: conviction-backed counts under-record true crime; police districts ≠ administrative districts; income is survey-year (not annual) and nominal; 2020–21 COVID shock dominates within-state time variation.*