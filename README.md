# CSE163-AUT-JTT
Repository for the 2026 Autumn Quarter final project of UW's CSE 163. 

# Does geography influence EV adoption?

Final project for CSE 163 (Autumn 2026) by Jake Kim, Tommy Woo, and Thy Le. We study whether state-level terrain ruggedness (USDA Terrain Ruggedness Index) and public transit use (NTD ridership) are associated with electric vehicle (EV) registrations across US states, and how EV registrations changed from 2016 to 2025. The analysis and results are described in our report.

## 1. Setup

**Python:** 3.10 or newer (developed with Python 3.13).

Install the required libraries from the repository root:

```
pip install -r requirements.txt
```

(`pandas numpy scipy matplotlib seaborn requests lxml openpyxl`.)
`openpyxl` reads the `.xlsx` data files and `lxml` is required by
`pandas.read_html`.

## 2. Data

Datasets are included in this repository.

| File | Source | Used for |
|---|---|---|
| `(read)ruggedness-scales-2020-tracts.xlsx` | USDA ERS, https://www.ers.usda.gov/data-products/area-and-road-ruggedness-scales | Area and road Terrain Ruggedness Index by census tract 
| `vehicle_registration_data.py` | Converted from html. DOE AFDC, https://afdc.energy.gov/vehicle-registration | Light-duty vehicle registrations by state and fuel type, 2016-2025 |
| `September 2026 Complete Monthly Ridership (with adjustments and estimates)_261102.xlsx` | National Transit Database, https://www.transit.dot.gov/ntd | Public transit ridership (unlinked passenger trips) by agency |


## 3. Files

**Data processing modules**

| File | Description |
|---|---|
| `ruggedness_stats.py` | Reads the tract-level terrain data, computes TRI summary statistics by state, and saves `area_summary.csv`, `road_summary.csv`, `scatter_plot_area_TRI.png`, and `scatter_plot_road_TRI.png`. |
| `vehicle_registration_data.py` | Downloads and parses the AFDC registration table for each year 2016-2025 and returns a dictionary of tables (State, EV, PHEV, HEV, Gasoline) keyed by year. |
| `transit_data.py` | Loads the NTD ridership workbook, attaches each agency's headquarters state, totals yearly ridership by state for 2016-2025, prints the EDA numbers, and saves the plots `transit_ridership_by_year.png` and `top_states.png`. |


**Analysis modules**

| File | Description |
|---|---|
| `statistical_tests.py` | Runs the hypothesis tests: Spearman correlation and Kruskal-Wallis for terrain (Q1) |
| `registration_terrain_combined.py` | Computes population-weighted Area TRI per state, joins it with registrations, and saves `terrain_vehicle_combined.png`. |
| `registration_transit_combined.py` | Joins ridership and registrations by state and prints the correlations between fuel-type share and ridership; saves `transit_registration_regression.png` and `corr_over_time.png`. |
| `vehicle_registration_analysis.py` | Checks the registration data for missing values, plots national registrations by fuel type over time (`totals_by_year.png`) and one state's fuel distribution (`washington_registered_vehicle_types.png`), and prints the growth-rate regressions of log registrations on year (Q3). |

**Tests**

| File | Description |
|---|---|
| `test_transit_data.py` | Tests for `transit_data.py` on small hand-made data. |
| `test_vehicle_registration.py` | Test `vehicle_registration_analysis.py`. |
| `test_ruggedness.py` | Tests for `ruggedness_stats.py`, and returns the number of missing values. |
| `test_combined.py` | Tests for the combined datasets `registration_terrain_combined` and `registration_transit_combined`. |

The `.png` and `.csv` files in the repository are outputs used in the report. Running the scripts regenerates them.

## 4. How to run

Run each command from the repository root, in this order:

1. `python transit_data.py` (transit EDA numbers and figures)
2. `python vehicle_registration_analysis.py` (registration EDA, plots, and growth rates)
3. `python ruggedness_stats.py` (terrain summaries and figures)
4. `python registration_transit_combined.py` (transit vs. registration correlations and figures)
5. `python registration_terrain_combined.py` (terrain vs. registration figure)
6. `python statistical_tests.py` (hypothesis test results)

## 5. Running the tests

```
python test_transit_data.py
python test_vehicle_registration.py
python test_ruggedness.py
python test_combined.py
```


## 6. Notes

- Wyoming and the Virgin Islands have no ridership values and are left out of comparisons that use ridership.
- Puerto Rico and the Virgin Islands are dropped when joining with the registration data, which covers the 50 states and DC.
