# 6-Week Release Schedule (High-Confidence Topics Only)

## Week 1 — Fuel prices & mobility
**Image:** fuel_price_mobility.png | **Output:** [topic4_fuel.md](topic4_fuel.md)

Every time I fill up, the price on the pump is a public data point — and so is every vehicle registration, every CPI print, every OPR decision. 🚗⛽

Most people don't realize Malaysia ranked #1 in the world in the Open Data Inventory (ODIN), with three official portals sitting open, documented, and API-ready:
🔹 data.gov.my — MOF weekly fuel prices, JPJ vehicle registrations
🔹 open.dosm.gov.my — CPI (transport component), population
🔹 data.bnm.gov.my — OPR decisions, lending rates

To show what happens when we connect them, I pulled MOF's weekly fuel series (2017–Nov 2026), JPJ's registration records (2000–Oct 2026), and OpenDOSM's CPI.

Here is what the numbers show about how Malaysians move when fuel bites:

1️⃣ The +77% Price Shock
RON95 averaged RM3.62 in 2026 vs RM2.05 in 2022–24 (+77%); diesel RM4.49 vs RM2.15 (+109%). Peaks: RON95 RM4.67, diesel RM6.72. Policy jumps: diesel subsidy removal 10 Jun 2024 (+56%), RON95→RM2.60 on 30 Sep 2025, then the Mar 2026 oil shock (+49% RON95 MoM, +82% diesel MoM).

2️⃣ Demand Didn't Collapse — It Transformed
2025 set a record 1.63M registrations; 2026 hit 1.44M (Jan–Oct). Petrol still 86.4% of new cars, but EV (74,815) is 87× its 2015 level and 17.4× since 2022; EV+hybrid = 8.3% of registrations (8.5% of new cars). Diesel cars collapsed 5,430 → 1,524.

3️⃣ Transport Is the Inflation Story
Oct 2026 CPI transport +4.19% YoY vs headline +1.92%. RON95↔Transport-CPI r=0.58; fuel price↔EV+hybrid share r=0.82 — expensive fuel is measurably accelerating electrification.

We don't have a data shortage in Malaysia. We have an awareness gap.

Which Malaysian open dataset or transport mode should I explore next? 👇

#OpenData #Malaysia #FuelPrices #EV #DataStorytelling #OpenDOSM #BankNegara #DigitalMalaysia

---

## Week 2 — Cost of living by state
**Image:** cost_of_living_states.png | **Output:** [topic1_cost_of_living.md](topic1_cost_of_living.md)

Every payslip and every price tag is a data point — and both are public. 💰📊

Most people don't realize Malaysia ranked #1 in the world in the Open Data Inventory (ODIN), with three official portals sitting open, documented, and API-ready:
🔹 data.gov.my — (cross-agency catalogue)
🔹 open.dosm.gov.my — CPI by state, formal-sector wages by state
🔹 data.bnm.gov.my — OPR decisions, ALR, deposit rates

To show what happens when we connect them, I pulled OpenDOSM's CPI by state (Oct 2026) and formal-sector median wages (Jun 2026), plus BNM's rate decisions.

Here is what the numbers show about who really feels the cost of living:

1️⃣ KL Is Most Affordable Despite High Prices
Median wage RM4,245 (2.3× Kelantan's RM1,827) vs CPI only ~5% higher → best affordability (32.5 CPI pts per RM1k wage) and highest real wage (RM3,074 in 2010 ringgit).

2️⃣ Most Expensive ≠ Richest
Putrajaya CPI 145.0 and Selangor 144.7 are the priciest; Selangor's wages (RM3,245) cushion it, Putrajaya's (RM2,700) less so. Negeri Sembilan has the highest inflation (2.6% YoY) on modest wages (RM2,545).

3️⃣ Cheapest ≠ Richest
Sabah (CPI 126.6, lowest) and Sarawak (129.8, lowest inflation 0.6%) have poor affordability (61.9/57.3) and low real wages (RM1,615/1,744). OPR held at 2.75% since 9 Jul 2025; ALR 4.54% vs 12-month FD 2.19% (~2.35 pp spread) — one national rate, very different realities.

We don't have a data shortage in Malaysia. We have an awareness gap.

Which Malaysian state or open dataset should I explore next? 👇

#OpenData #Malaysia #CostOfLiving #DataStorytelling #OpenDOSM #BankNegara #DigitalMalaysia

---

## Week 3 — Housing affordability
**Image:** housing_affordability.png | **Output:** [topic3_housing.md](topic3_housing.md)

Every loan approval is a data point — and the whole mortgage book is public. 🏠📊

Most people don't realize Malaysia ranked #1 in the world in the Open Data Inventory (ODIN), with three official portals sitting open, documented, and API-ready:
🔹 data.gov.my — (cross-agency catalogue)
🔹 open.dosm.gov.my — District-level population, household income
🔹 data.bnm.gov.my — Housing loans by purpose, household credit

To show what happens when we connect them, I pulled OpenDOSM's district population & income and BNM's household credit data.

Here is what the numbers show about whether Malaysians can afford a home:

1️⃣ Zero Districts Affordable
Across 157 matched districts, the median household cannot afford the average home in ANY district. National affordability ratio 0.40 (population-weighted 0.60). Median affordable loan RM309k vs market avg RM722k — a 2.3× gap.

2️⃣ Selangor Closest, Still Short
Selangor 0.92 (closest), Pulau Pinang 0.73, Terengganu 0.58 … Kelantan 0.34. Even Ulu Langat (RM11,404 median income, top district) reaches only 0.99.

3️⃣ The Credit Book Tells the Same Story
Housing loans outstanding RM929B (37.7% of household debt, CAGR 6.5%). 58.5% of residential loans > RM500k; only 16.2% < RM300k. Monthly applications ~RM44B, approval rate ~35–40%.

We don't have a data shortage in Malaysia. We have an awareness gap.

Which Malaysian housing market or open dataset should I explore next? 👇

#OpenData #Malaysia #Housing #Affordability #DataStorytelling #OpenDOSM #BankNegara #DigitalMalaysia

---

## Week 4 — Crime vs unemployment myth-bust
**Image:** crime_vs_unemployment.png | **Output:** [topic5_crime.md](topic5_crime.md)

Every police report is a data point — and the whole crime series is public. 🚔📊

Most people don't realize Malaysia ranked #1 in the world in the Open Data Inventory (ODIN), with three official portals sitting open, documented, and API-ready:
🔹 data.gov.my — PDRM crime by district & type
🔹 open.dosm.gov.my — Unemployment & income by state
🔹 data.bnm.gov.my — (monetary context)

To show what happens when we connect them, I pulled PDRM's crime series (2016–2023) and OpenDOSM's labour & income data.

Here is what the numbers show about the "unemployment causes crime" narrative:

1️⃣ The Narrative Fails
Total crime vs unemployment across 112 state-years: r=−0.06 (p=0.50) — essentially zero. Crime fell 53.3% (112,355 → 52,444) while unemployment spiked to 4.24%/4.31% in 2020/21 (COVID confinement, not economics).

2️⃣ Richer States Have More Crime
Crime vs income: r=+0.53 (p=1.5e-9) — an opportunity effect. Property = 80.1% of crime; Selangor = 26.2% of national total. Top 10 districts = 25.9% of all crime (Gombak, Kajang, Petaling Jaya lead).

3️⃣ Counter-Examples
Sabah: highest unemployment (7.5%), lowest per-capita crime (2,347/1k). Kedah: poor (RM4,402) but highest per-capita crime (4,782/1k). Crime is an opportunity/urbanisation problem, not a jobs problem.

We don't have a data shortage in Malaysia. We have an awareness gap.

Which Malaysian open dataset or crime series should I explore next? 👇

#OpenData #Malaysia #Crime #DataStorytelling #OpenDOSM #DigitalMalaysia

---

## Week 5 — PriceCatcher inflation tracker
**Image:** pricecatcher_inflation.png | **Output:** [topic8_pricecatcher.md](topic8_pricecatcher.md)

Every grocery receipt is a data point — and PriceCatcher captures 1.68M of them. 🛒📊

Most people don't realize Malaysia ranked #1 in the world in the Open Data Inventory (ODIN), with three official portals sitting open, documented, and API-ready:
🔹 data.gov.my — PriceCatcher (1.68M records, 2,137 premises, 341 items)
🔹 open.dosm.gov.my — CPI by division
🔹 data.bnm.gov.my — OPR decisions

To show what happens when we connect them, I pulled PriceCatcher (Nov 2026), OpenDOSM's CPI (Oct 2026), and BNM's OPR.

Here is what the numbers show about inflation on the ground vs. on paper:

1️⃣ Controlled Items Are Locked
Controlled rice (SST 5%): RM26/10kg nationwide (CV 0.3%). Chicken RM8.76/kg (6.8% state spread). Cooking oil (branded 5kg) RM30.6–30.8 (CV <3%). Subsidy targeting works.

2️⃣ Fresh Produce Is Wild
Ginger CV 408%, tamarind 191% — extreme dispersion. PriceCatcher's daily granularity detects fresh-food shocks weeks before CPI.

3️⃣ Transport Leads Inflation
Oct 2026 CPI transport +4.19% YoY vs headline +1.92% (core ~1.37%). Food & bev +1.70%, clothing/footwear +0.32% (near-flat). OPR 2.75% held since Jul 2025; real policy rate ≈ +1.4%. Urban premium (KL/Putrajaya) 15–23% above rural states.

We don't have a data shortage in Malaysia. We have an awareness gap.

Which Malaysian open dataset or price series should I explore next? 👇

#OpenData #Malaysia #Inflation #PriceCatcher #DataStorytelling #OpenDOSM #BankNegara #DigitalMalaysia

---

## Week 6 — Births/marriages demography
**Image:** births_demography.png | **Output:** [topic6_demography.md](topic6_demography.md)

Every birth certificate and marriage registration is a data point — and the whole series is public. 👶💍

Most people don't realize Malaysia ranked #1 in the world in the Open Data Inventory (ODIN), with three official portals sitting open, documented, and API-ready:
🔹 data.gov.my — JPN annual live births by state (2000–2025)
🔹 open.dosm.gov.my — Population by state, marriages
🔹 data.bnm.gov.my — Household credit (debt, housing loans)

To show what happens when we connect them, I pulled JPN births, OpenDOSM population & marriages, and BNM household credit data.

Here is what the numbers show about Malaysia's demographic trajectory:

1️⃣ The Baby Bust
Births fell from 537,853 (CBR 22.9/1,000) in 2000 to 396,175 (CBR 11.6/1,000) in 2025 — a 26.3% decline. Top-3 states (Selangor, Johor, Sabah) = 42.2% of national births.

2️⃣ A Demographic Divide
Selangor has the most births (78,164) but low CBR (10.6); Terengganu (18.7) and Kelantan (16.7) have the highest CBR. Malaysia population 2026: 34.39M; Selangor largest at 7.45M.

3️⃣ Credit Headwind
Marriages down 6.6% (203,741 in 2017 → 190,304 in 2024). Household debt RM1,716B (+5.6% YoY), 61.2% housing, 13.9% cars; debt-to-GDP ~84.8%, DSR ~33%. Falling births/marriages = long-term demographic headwind for household credit growth despite stable debt-servicing capacity.

We don't have a data shortage in Malaysia. We have an awareness gap.

Which Malaysian open dataset or demographic series should I explore next? 👇

#OpenData #Malaysia #Demography #DataStorytelling #OpenDOSM #BankNegara #DigitalMalaysia
