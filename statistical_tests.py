"""
Statistical tests for the EV adoption project: terrain (Q1) and public
transit (Q2) against EV share of registrations.
"""

import pandas as pd
from scipy.stats import kruskal, spearmanr

import registration_terrain_combined as rt
import registration_transit_combined as rtc
import ruggedness_stats as rs
import transit_data as td
import vehicle_registration_data as vrd

FUELS = ['EV', 'PHEV', 'HEV', 'Gasoline']
GROUP_LABELS = ['low', 'medium', 'high']
YEAR = 2020


def state_population(terrain_data: pd.DataFrame) -> pd.Series:
    """
    Returns each state's 2020 population (summed over census tracts),
    indexed by state name.
    """
    pop = pd.to_numeric(terrain_data['Population'], errors='coerce')
    return pop.groupby(terrain_data['StateName20']).sum()


def terrain_tests(data: pd.DataFrame, fuel: str) -> dict[str, float]:
    """
    Takes the merged terrain/registration table (columns AreaTRI_Mean and
    '<fuel>_rate') and returns the Spearman correlation between terrain
    ruggedness and the fuel's registration share, plus a Kruskal-Wallis
    test comparing the share across low, medium, and high ruggedness
    terciles.
    """
    share = data[f'{fuel}_rate']
    rho, rho_p = spearmanr(data['AreaTRI_Mean'], share)
    groups = pd.qcut(data['AreaTRI_Mean'], 3, labels=GROUP_LABELS)
    samples = [share[groups == label] for label in GROUP_LABELS]
    h_stat, kw_p = kruskal(*samples)
    return {'spearman_rho': rho, 'spearman_p': rho_p,
            'kruskal_H': h_stat, 'kruskal_p': kw_p}


def transit_tests(transit: pd.DataFrame, vehicles: dict[int, pd.DataFrame],
                  year: int, population: pd.Series) -> pd.DataFrame:
    """
    Returns the Spearman correlation (and p-value) between ridership per
    person and each fuel's share of registrations, for the given year.
    States without ridership data are left out.
    """
    merged = rtc.state_merged(transit, vehicles, year)
    merged['per_person'] = merged[year] / merged['State'].map(population)
    merged = merged.dropna(subset=['per_person'])
    total = merged[FUELS].sum(axis=1)
    rows = {}
    for fuel in FUELS:
        rho, p_value = spearmanr(merged['per_person'], merged[fuel] / total)
        rows[fuel] = {'spearman_rho': rho, 'p_value': p_value,
                      'n_states': len(merged)}
    return pd.DataFrame(rows).T


def main() -> None:
    terrain = rs.read_ruggedness_data(
        '(read)ruggedness-scales-2020-tracts.xlsx',
        'Ruggedness Scales 2020 Data')
    vehicles = vrd.main()
    merged = rt.merge_data(terrain, vehicles, YEAR)
    for fuel in FUELS:
        print(fuel, terrain_tests(merged, fuel))
    print(transit_tests(td.main(), vehicles, YEAR, state_population(terrain)))


if __name__ == '__main__':
    main()
