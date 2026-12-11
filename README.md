# CSE163-AUT-JTT
Repository for the 2026 Autumn Quater final project of UW's CSES163. 
# Does geography influence EV adoption?

Final project for CSE 163 (Autumn 2026) by Jake Kim, Tommy Woo, and Thy Le.
We study whether terrain ruggedness (USDA Terrain Ruggedness Index) and public transit use (NTD ridership) are associated with electric vehicle (EV) registrations across US states, and how EV adoption changed from 2016 to 2025. The full write-up is in our report.

## 1. Setup

**Python:** 3.10 or newer (we developed with Python 3.13).

**Libraries:** install with

```
pip install -r requirements.txt
```

or manually: `pandas numpy matplotlib seaborn scipy openpyxl lxml`.
[CHECK: add any other imports, e.g. geopandas, if used.]

- `openpyxl` is needed to read the `.xlsx` data files.
- `lxml` is needed by `pandas.read_html`, which loads the vehicle
  registration tables.

**Internet connection:** required. The vehicle registration tables are
downloaded from the DOE Alternative Fuels Data Center
(https://afdc.energy.gov/vehicle-registration) each time the program runs.
[CHECK: confirm, and say if a local copy is used instead.]

## 2. Data

Datasets are already included in this repository.

| File | Source | Used for |
|---|---|---|
| `(read)ruggedness-scales-2020-tracts.xlsx` | USDA ERS, https://www.ers.usda.gov/data-products/area-and-road-ruggedness-scales | Area and road Terrain Ruggedness Index by census tract 
| `September 2026 Complete Monthly Ridership (with adjustments and estimates)_261102.xlsx` | National Transit Database, https://www.transit.dot.gov/ntd | Public transit ridership (unlinked passenger trips) by agency |
| name | DOE AFDC, https://afdc.energy.gov/vehicle-registration | Light-duty vehicle registrations by state and fuel type, 2016-2025 |


## 3. Files

**Analysis modules**

| File | Description |
|---|---|
| `ruggedness_stats.py` | Summarizes Terrain Ruggedness Index by state; produces `area_summary.csv`, `road_summary.csv`, `scatter_plot_area_TRI.png`, and `scatter_plot_road_TRI.png`. [CHECK] |
| `registration_terrain_combined.py` | Joins state-level terrain ruggedness with registrations (population-weighted Area TRI vs. fuel-type shares, 2020). [CHECK: list outputs/figures] |
| `transit_data.py` | Loads the NTD ridership workbook, attaches each agency's headquarters state, totals yearly ridership by state for 2016-2025, prints the EDA numbers, and saves `transit_ridership_by_year.png` and `top_states.png`. |
| `registration_transit_combined.py` | Joins transit ridership with registrations by state and computes correlations between fuel-type shares and ridership. [CHECK: list outputs/figures] |
| `vehicle_registration_data.py` | Loads the DOE vehicle registration tables for each year and returns them in one dictionary keyed by year. [CHECK] |
| `vehicle_registration_analysis.py` | Registration analysis and plots, such as `totals_by_year.png` and `washington_registered_vehicle_types.png`. [CHECK] |
| `read_vehicle_registration_html.py` | [CHECK: describe, or delete if it is an unused experiment.] |


**Tests**

| File | Description |
|---|---|
| `test_transit_data.py` | `assert`-based tests for `transit_data.py` on small hand-made data (state totals, missing values staying `NaN`, merge columns). |
| `test_vehicle_registration.py` | Tests for the vehicle registration modules. [CHECK] |
| `test_ruggedness.py` | Tests for `ruggedness_stats.py`. [CHECK] |

**Other files:** the `.png` files are figures used in the report, and
`area_summary.csv` and `road_summary.csv` are saved summary tables.
[CHECK: `tempCodeRunnerFile.python` and `__pycache__` should be deleted.]

## 4. How to reproduce our results

Run every command from the repository root.

1. Clone the repository and `cd` into it.
2. Install the requirements (Section 1).
3. Transit data EDA and figures:
   ```
   python transit_data.py
   ```
4. Vehicle registration analysis and figures:
   ```
   python vehicle_registration_analysis.py
   ```
5. Terrain ruggedness summaries and figures:
   ```
   python ruggedness_stats.py
   ```
6. Combined analyses (these import the modules above, so they also print or
   save the outputs of the earlier steps):
   ```
   python registration_transit_combined.py
   python registration_terrain_combined.py
   ```
7. [CHECK: add the commands that run the statistical tests (Spearman,
   Kruskal-Wallis, Friedman) and name the file that does it.]

Each script prints its numbers to the terminal and saves its figures as PNG
files in the repository root. [CHECK: expected run time, e.g. "about 1-2
minutes", and anything that is slow.]

## 5. Running the tests

```
python test_transit_data.py
python test_vehicle_registration.py
python test_ruggedness.py
```

Each prints `All tests passed!` [CHECK: confirm] if every `assert` succeeds.

## 6. Notes

- The program needs internet access for the vehicle registration tables.
- Wyoming and the Virgin Islands have no transit ridership data, so they are
  excluded from comparisons that use ridership.
- Puerto Rico and the Virgin Islands are dropped when joining with the
  registration data, which covers the 50 states and DC.
- [CHECK: anything else, e.g. paths you may need to change.]
