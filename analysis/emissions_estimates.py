"""
Recompute the emissions estimates from the CIRB renewable-permit study with
every assumption written down and a low / central / high range.

Run from the repo root:
    python analysis/emissions_estimates.py

Why this exists: the 2025 paper mixed two different quantities.
  * Sacramento "5,835,000 t CO2" = emissions of ALL 1,357,361 registered
    vehicles if every one were gasoline (1,357,361 x 4.3 t). That is a
    baseline, not a reduction caused by new EV chargers.
  * Rancho Cordova "~500 t CO2" = new chargers x roughly one EV each x
    emissions per car. That IS a per-charger reduction estimate.
This script applies the per-charger logic to both cities, subtracts the
electricity an EV uses, and redoes the "lost solar" arithmetic.

All assumptions are inputs below. They are planning-level assumptions, not
measured values; change them and rerun.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# ---------------------------------------------------------------------------
# Assumptions (low, central, high)
# ---------------------------------------------------------------------------
# Gasoline car: the paper's 489 gallons/yr x 8.887 kg CO2/gallon ~= 4.35 t/yr.
GASOLINE_CAR_TONNES_PER_YEAR = {"low": 3.5, "central": 4.35, "high": 4.6}

# EV electricity: ~3,000-3,500 kWh/yr x California grid ~0.15-0.25 t CO2/MWh.
EV_ELECTRICITY_TONNES_PER_YEAR = {"low": 0.45, "central": 0.7, "high": 0.9}

# How many gasoline cars does one new charger permit actually replace?
# The paper assumed 1. A home charger ~1 car; a public fast charger can serve
# many cars, but many of those drivers would have gone electric anyway.
CARS_REPLACED_PER_CHARGER = {"low": 0.5, "central": 1.0, "high": 3.0}

# Residential system size and annual CO2 offset per kW of solar.
# ~1,500-1,700 kWh/kW/yr in Sacramento x 0.15-0.4 t CO2/MWh
# (average vs. marginal grid intensity).
SOLAR_SYSTEM_KW = {"low": 4.0, "central": 5.0, "high": 7.0}
SOLAR_TONNES_PER_KW_YEAR = {"low": 0.25, "central": 0.4, "high": 0.65}

# The paper's per-kW factor, kept for comparison.
PAPER_SOLAR_TONNES_PER_KW_YEAR = 1.5

SCENARIOS = ["low", "central", "high"]

Path("figures").mkdir(exist_ok=True)
Path("results").mkdir(exist_ok=True)

# ---------------------------------------------------------------------------
# 1. Permit trends
# ---------------------------------------------------------------------------
permits = pd.read_csv(filepath_or_buffer="data/permit_summary.csv")
trend = permits.pivot_table(index=["city", "category"], columns="year", values="count").reset_index()
trend["change"] = trend[2024] - trend[2020]
trend["percent_change"] = (100 * trend["change"] / trend[2020]).round(1)
print("Permit trends 2020 -> 2024")
print(trend.to_string(index=False))

# ---------------------------------------------------------------------------
# 2. Avoided emissions from new EV chargers (per year, once in use)
# ---------------------------------------------------------------------------
ev_rows = []
for city in ["Sacramento", "Rancho Cordova"]:
    city_trend = trend.loc[(trend["city"] == city) & (trend["category"] == "ev_charger_permits")]
    new_chargers = int(city_trend["change"].iloc[0])
    for scenario in SCENARIOS:
        net_per_car = GASOLINE_CAR_TONNES_PER_YEAR[scenario] - EV_ELECTRICITY_TONNES_PER_YEAR[scenario]
        avoided = new_chargers * CARS_REPLACED_PER_CHARGER[scenario] * net_per_car
        ev_rows.append({"city": city, "scenario": scenario, "new_chargers": new_chargers,
                        "avoided_tonnes_per_year": round(avoided)})
ev_table = pd.DataFrame(data=ev_rows)

# ---------------------------------------------------------------------------
# 3. "Lost" solar offsets from fewer installations in 2024 vs 2020
# ---------------------------------------------------------------------------
solar_rows = []
for city in ["Sacramento", "Rancho Cordova"]:
    city_trend = trend.loc[(trend["city"] == city) & (trend["category"] == "solar_pv_installations")]
    fewer_installations = int(-city_trend["change"].iloc[0])
    for scenario in SCENARIOS:
        lost = fewer_installations * SOLAR_SYSTEM_KW[scenario] * SOLAR_TONNES_PER_KW_YEAR[scenario]
        solar_rows.append({"city": city, "scenario": scenario, "fewer_installations": fewer_installations,
                           "lost_offset_tonnes_per_year": round(lost)})
solar_table = pd.DataFrame(data=solar_rows)

paper_style_lost = (solar_table.loc[solar_table["scenario"] == "central", "fewer_installations"].sum()
                    * 5 * PAPER_SOLAR_TONNES_PER_KW_YEAR)

print("\nAvoided CO2 from new EV chargers (t/yr)")
print(ev_table.pivot(index="city", columns="scenario", values="avoided_tonnes_per_year")[SCENARIOS])
print("\nLost solar offsets (t/yr)")
print(solar_table.pivot(index="city", columns="scenario", values="lost_offset_tonnes_per_year")[SCENARIOS])
print(f"\nPaper's own inputs (369 fewer installs x 5 kW x 1.5 t/kW) give {paper_style_lost:,.0f} t/yr, "
      f"not 'over 4,000'.")

ev_table.to_csv(path_or_buf="results/ev_avoided_emissions.csv", index=False)
solar_table.to_csv(path_or_buf="results/solar_lost_offsets.csv", index=False)

# ---------------------------------------------------------------------------
# 4. Figures
# ---------------------------------------------------------------------------
plt.rcParams.update({"figure.dpi": 150, "axes.spines.top": False, "axes.spines.right": False})

figure, axes = plt.subplots(nrows=1, ncols=2, figsize=(10, 4))
for axis, category, title in zip(axes, ["ev_charger_permits", "solar_pv_installations"],
                                 ["EV charger permits", "Solar PV installations"]):
    for city, color in [("Sacramento", "#2E6FBA"), ("Rancho Cordova", "#E8A33D")]:
        city_rows = permits.loc[(permits["city"] == city) & (permits["category"] == category)]
        axis.plot(city_rows["year"], city_rows["count"], marker="o", color=color, linewidth=2, label=city)
        for _, row in city_rows.iterrows():
            axis.annotate(text=f"{row['count']:,}", xy=(row["year"], row["count"]),
                          textcoords="offset points", xytext=(0, 7), ha="center", fontsize=9)
    axis.set_xticks(ticks=[2020, 2024])
    axis.set_title(title)
    axis.set_ylabel("Count")
axes[0].legend(frameon=False)
figure.suptitle("2020 vs 2024: EV chargers surged while residential solar declined", y=1.02)
figure.tight_layout()
figure.savefig(fname="figures/permit_trends.png", bbox_inches="tight")
plt.close(fig=figure)

# Range plot: avoided vs lost, with the paper's figure for scale.
central_ev = ev_table.groupby(by="scenario")["avoided_tonnes_per_year"].sum()
central_solar = solar_table.groupby(by="scenario")["lost_offset_tonnes_per_year"].sum()
figure, axis = plt.subplots(figsize=(8, 3.6))
labels = ["EV chargers: avoided", "Solar decline: lost offset"]
for row_index, values in enumerate([central_ev, central_solar]):
    axis.plot([values["low"], values["high"]], [row_index, row_index], color="#9AA5B1", linewidth=6,
              solid_capstyle="round")
    axis.plot(values["central"], row_index, marker="o", color="#D1495B", markersize=9)
    axis.annotate(text=f"{values['central']:,.0f} t/yr (range {values['low']:,.0f}–{values['high']:,.0f})",
                  xy=(values["high"], row_index), xytext=(8, -4), textcoords="offset points", fontsize=9)
axis.set_yticks(ticks=[0, 1], labels=labels)
axis.set_xlabel("Tonnes CO2 per year, both cities combined")
axis.set_xlim(left=0, right=max(central_ev["high"], central_solar["high"]) * 1.8)
axis.set_ylim(bottom=-0.6, top=1.6)
axis.set_title("Recomputed annual emissions effects (dot = central assumption, bar = low–high)")
figure.tight_layout()
figure.savefig(fname="figures/emissions_ranges.png", bbox_inches="tight")
plt.close(fig=figure)
print("\nFigures written to figures/")
