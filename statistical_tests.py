"""
Statistical tests for the EV adoption project: terrain (Q1) and public
transit (Q2) against EV share of registrations.
"""

import pandas as pd
from scipy.stats import kruskal, spearmanr

from statsmodels.stats.multitest import multipletests

import registration_terrain_combined as rt
import ruggedness_stats as rs
import vehicle_registration_data as vrd

FUELS = ['EV', 'PHEV', 'HEV', 'Gasoline']
GROUP_LABELS = ['low', 'medium', 'high']
YEAR = 2020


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


def main() -> None:
    terrain = rs.read_ruggedness_data(
        '(read)ruggedness-scales-2020-tracts.xlsx',
        'Ruggedness Scales 2020 Data')
    vehicles = vrd.main()
    merged = rt.merge_data(terrain, vehicles, YEAR)
    results = {}
    p_values = []

    for fuel in FUELS:
        results[fuel] = terrain_tests(merged, fuel)
        p_values.append(results[fuel]['spearman_p'])
        p_values.append(results[fuel]['kruskal_p'])

    adjusted = multipletests(p_values, method='holm')[1]

    for i, fuel in enumerate(FUELS):
        results[fuel]['spearman_p_holm'] = adjusted[2 * i]
        results[fuel]['kruskal_p_holm'] = adjusted[2 * i + 1]

    print(f'Q1: Terrain and registration shares, {YEAR}')
    print('Holm correction across eight terrain tests.')
    terrain_table = pd.DataFrame(results).T
    print(terrain_table.to_string(
        float_format=lambda value: f'{value:.4f}'
    ))


if __name__ == '__main__':
    main()
