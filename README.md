# Renewable Energy Permits and Carbon Footprint: Sacramento & Rancho Cordova

Full write-up: [REPORT.md](REPORT.md)

Jade Cruz · Research Analyst, California Homebuilding Foundation (Jul – Dec 2024)

From 2020 to 2024, how did residential renewable-energy installations change in Sacramento and Rancho Cordova, and what do those changes mean for CO₂ emissions? The data are Construction Industry Research Board (CIRB) building permits. This repo holds the cleaned-up numbers and a transparent recalculation of the emissions estimates from the original paper.

![Permit trends](figures/permit_trends.png)

## Findings from the permit data
| | 2020 | 2024 | Change |
|---|---|---|---|
| Sacramento EV charger permits | 12 | 819 | +6,725% |
| Rancho Cordova EV charger permits | 17 | 131 | +671% |
| Sacramento solar PV installations | 665 | 552 | −17% |
| Rancho Cordova solar PV installations | 301 | 45 | −85% |

- 2023–2024: Sacramento issued 2,574 renewable-energy permits. The 1,892 with valuations totaled $26.8M. Rancho Cordova issued 482 permits; the 255 with valuations totaled $4.7M.
- EV charging grew explosively, while residential solar declined. That points to growing momentum on transportation emissions alongside a stall on electricity emissions.

## Recomputed emissions estimates
![Emissions ranges](figures/emissions_ranges.png)

| | Low | Central | High |
|---|---|---|---|
| CO₂ avoided per year by new EV chargers (both cities) | 1,405 t | 3,362 t | 10,223 t |
| CO₂ offset lost per year from fewer solar installs (both cities) | 369 t | 738 t | 1,679 t |

All assumptions are listed at the top of [`analysis/emissions_estimates.py`](analysis/emissions_estimates.py). The biggest unknown is how many gasoline cars each new charger permit actually replaces (0.5–3).

## Reproduce
```bash
pip install pandas matplotlib
python analysis/emissions_estimates.py
```

## Layout
```
data/permit_summary.csv          permit counts reported in the final paper (CIRB source data not redistributed)
analysis/emissions_estimates.py  trends, emissions recalculation with low/central/high assumptions, figures
results/                         CSV outputs
figures/                         plots
```
