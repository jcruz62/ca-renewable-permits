# Residential Renewable Energy Permits and Estimated Carbon Dioxide Effects in Sacramento and Rancho Cordova, California, 2020-2024

**Jade Cruz**
California Homebuilding Foundation (2024); revised analysis 2026
Original Investigation · Environmental Health

---

## Key Points

**Question** How did residential electric vehicle (EV) charger and solar panel installations change in Sacramento and Rancho Cordova from 2020 to 2024, and what are the likely effects on carbon dioxide (CO₂) emissions?

**Findings** Based on Construction Industry Research Board (CIRB) building permits, EV charger permits rose from 12 to 819 in Sacramento and from 17 to 131 in Rancho Cordova. Solar installations fell 17% and 85%, respectively. Under central assumptions, the new chargers avoid about 3400 t of CO₂ per year (range, 1400-10 200 t), and the decline in solar means about 740 t per year (range, 370-1700 t) of emissions savings were not realized.

**Meaning** Both cities rapidly expanded clean transportation infrastructure while residential solar stalled. The emissions benefit of the chargers is real but modest, and it depends heavily on how many gasoline cars each charger actually replaces.

---

## Abstract

**Importance** Residential buildings and transportation account for a large share of California's greenhouse gas emissions. Local permit data show how quickly communities are adopting clean energy technologies.

**Objective** To describe 2020-2024 trends in residential EV charger and solar permits in 2 Sacramento-area cities, and to estimate the resulting change in annual CO₂ emissions with explicit, transparent assumptions.

**Design, Setting, and Participants** A descriptive study of CIRB building-permit records for Sacramento and Rancho Cordova, California, 2020-2024, with a scenario-based emissions model.

**Exposures** Permit year (2020 vs 2024) and city.

**Main Outcomes and Measures** Counts of EV charger permits and solar photovoltaic installations; total valuation of renewable-energy permits (2023-2024); and estimated annual CO₂ avoided by new chargers and CO₂ savings not realized because of fewer solar installations, under low, central and high assumptions.

**Results** EV charger permits increased by 6725% in Sacramento (12 to 819) and 671% in Rancho Cordova (17 to 131). Solar installations decreased by 17% in Sacramento (665 to 552) and 85% in Rancho Cordova (301 to 45). In 2023-2024, Sacramento issued 2574 renewable-energy permits; the 1892 with recorded valuations totaled $26.8 million. Rancho Cordova issued 482; the 255 with valuations totaled $4.7 million. Under central assumptions (1 gasoline car replaced per charger; net savings of 3.65 t CO₂ per car per year), new chargers avoid about 3360 t CO₂ per year across both cities. The decline in solar installations corresponds to about 740 t per year of savings not realized.

**Conclusions and Relevance** EV infrastructure expanded rapidly in both cities, but residential solar adoption fell. Estimated emissions effects are on the order of thousands of tonnes per year, not millions. They are most sensitive to how many cars each charger replaces, so local EV registration data would sharpen them.

---

## Introduction

Climate change is driven mainly by CO₂ from burning fossil fuels. In residential areas, those emissions come from 3 main sources: electricity, transportation and heating. In California, transportation alone accounts for about 39% of greenhouse gas emissions. That makes EV adoption and home solar 2 of the most direct ways communities can cut their carbon footprint.

Sacramento and Rancho Cordova are neighboring cities with different profiles. Sacramento is a dense urban center investing in public fast charging. Rancho Cordova is suburban, with smaller-scale projects focused on residents. Comparing them shows how local context shapes clean energy adoption.

This study had 2 goals. First, describe how EV charger and solar permits changed from 2020 to 2024. Second, translate those changes into CO₂ estimates, with every assumption stated so the estimates can be checked and updated.

## Methods

### Data
Building-permit records came from the CIRB for Sacramento and Rancho Cordova. Permits were classified as EV charger installations or solar photovoltaic installations. Counts for 2020 and 2024 and permit valuations for 2023-2024 were tabulated.

### Emissions Model
Emissions effects were modeled under low, central and high scenarios (**Table 1**). The CO₂ avoided by new chargers was calculated as (new charger permits) × (gasoline cars replaced per charger) × (gasoline car emissions − EV electricity emissions). The solar savings not realized were calculated as (decline in solar installations) × (system size in kW) × (CO₂ offset per kW per year).

**Table 1. Emissions Model Assumptions**

| Assumption | Low | Central | High |
|---|---|---|---|
| Gasoline car emissions, t CO₂/y | 3.5 | 4.35 | 4.6 |
| EV electricity emissions, t CO₂/y | 0.45 | 0.70 | 0.90 |
| Gasoline cars replaced per charger | 0.5 | 1.0 | 3.0 |
| Residential solar system size, kW | 4 | 5 | 7 |
| CO₂ offset per kW of solar, t/y | 0.25 | 0.40 | 0.65 |

The central gasoline value (4.35 t) comes from 489 gallons per year × 8.887 kg CO₂ per gallon. The solar offset range reflects Sacramento's annual solar yield combined with average versus marginal California grid emissions. Analyses used Python 3 (pandas, matplotlib); code is in `analysis/emissions_estimates.py`.

## Results

### Permit Trends
EV charger permits increased sharply in both cities, while solar installations declined (**Table 2**; **Figure**). In 2023-2024, Sacramento logged 2574 renewable-energy permits ($26.8 million across the 1892 with valuations), and Rancho Cordova logged 482 ($4.7 million across 255).

**Table 2. Permit Counts, 2020 vs 2024**

| City | Category | 2020 | 2024 | Change, % |
|---|---|---|---|---|
| Sacramento | EV charger permits | 12 | 819 | +6725 |
| Rancho Cordova | EV charger permits | 17 | 131 | +671 |
| Sacramento | Solar installations | 665 | 552 | −17 |
| Rancho Cordova | Solar installations | 301 | 45 | −85 |

![Figure](figures/permit_trends.png)
**Figure.** EV charger permits and solar installations, 2020 vs 2024.

### Estimated Emissions Effects
Under central assumptions, the 921 new EV charger permits avoid about 3360 t CO₂ per year (2950 t in Sacramento and 420 t in Rancho Cordova; range, 1400-10 200 t). The 369 fewer solar installations correspond to about 740 t per year of emissions savings not realized (range, 370-1700 t).

## Discussion

Between 2020 and 2024, both cities expanded EV charging dramatically, reflecting state zero-emission vehicle goals and growing consumer interest. Solar adoption went the opposite direction, which may reflect changes to net-metering incentives, market saturation or installation costs. The net result is real progress on transportation emissions, while electricity-related emissions get less attention.

This revision corrects 2 estimates from the original 2025 report. First, the report described 5 835 000 t of CO₂ as prevented by EV infrastructure. That figure is the emissions of all 1 357 361 registered Sacramento vehicles if every one were gasoline-powered: a baseline, not a reduction. Using the same per-charger approach the report applied to Rancho Cordova, the Sacramento estimate is about 2950 t per year. Second, the report estimated more than 4000 t per year in lost solar offsets. The report's own inputs give 2768 t, and a realistic California offset factor gives about 740 t.

### Limitations
First, permits are not the same as completed installations or vehicles on the road. Second, comparing only 2 endpoint years can be swayed by unusual years; annual series would be more reliable. Third, the number of cars each charger replaces is unknown and drives most of the uncertainty. Public fast chargers may serve many drivers, but many of those drivers would have switched to EVs anyway. Fourth, the source CIRB records are not redistributed here.

## Conclusions

EV charging infrastructure grew rapidly in Sacramento and Rancho Cordova from 2020 to 2024 while residential solar declined. The resulting emissions effects are likely in the thousands of tonnes of CO₂ per year. Supporting solar adoption alongside EV growth would make the most of both technologies, since EVs are only as clean as the electricity that charges them.
