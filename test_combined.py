"""
Tests for the combined terrain/transit and registration analyses, using
small hand-made data.
"""

import numpy as np
import pandas as pd

import registration_terrain_combined as rtc
import registration_transit_combined as rtrc


def test_aggregate_terrain() -> None:
    """
    Tests the population-weighted state TRI: (10*1 + 20*3) / 4 = 17.5.
    """
    terrain = pd.DataFrame({
        'StateName20': ['Alabama', 'Alabama', 'Alaska'],
        'Population': ['1', '3', '10'],
        'AreaTRI_Mean': [10.0, 20.0, 5.0]})
    result = rtc.aggregate_terrain(terrain).set_index('StateName20')
    assert 17.5 == result.loc['Alabama', 'AreaTRI_Mean']
    assert 5.0 == result.loc['Alaska', 'AreaTRI_Mean']


def test_merge_data() -> None:
    """
    Tests the EV share of registrations, including numbers with commas.
    """
    terrain = pd.DataFrame({
        'StateName20': ['Alabama', 'Alaska'],
        'Population': [4, 1], 'AreaTRI_Mean': [10.0, 5.0]})
    vehicles = {2020: pd.DataFrame({
        'State': ['Alabama', 'Alaska'], 'EV': ['1,000', '10'],
        'PHEV': [0, 0], 'HEV': [0, 0], 'Gasoline': ['99,000', '90']})}
    merged = rtc.merge_data(terrain, vehicles, 2020).set_index('State')
    assert 1.0 == merged.loc['Alabama', 'EV_rate']
    assert 10.0 == merged.loc['Alaska', 'EV_rate']


def test_correlations() -> None:
    """
    Tests correlations when shares rise or fall exactly with ridership.
    """
    transit = pd.DataFrame(
        {2020: [1e6, 2e6, 3e6, 4e6]},
        index=pd.Index(['AL', 'AK', 'AZ', 'AR'], name='HQ State'))
    vehicles = {2020: pd.DataFrame({
        'State': ['Alabama', 'Alaska', 'Arizona', 'Arkansas'],
        'EV': [10, 20, 30, 40], 'PHEV': [4, 3, 2, 1],
        'HEV': [5, 5, 5, 5], 'Gasoline': [81, 72, 63, 54]})}
    result = rtrc.correlations(transit, vehicles, 2020)
    assert 1.0 == result['EV']
    assert -1.0 == result['PHEV']
    assert -1.0 == result['Gasoline']


def test_missing_ridership() -> None:
    """
    Tests that a state with no ridership stays in the merge as missing,
    while a state absent from the transit table is dropped.
    """
    transit = pd.DataFrame({2020: [1e6, np.nan]},
                           index=pd.Index(['AL', 'WY'], name='HQ State'))
    vehicles = {2020: pd.DataFrame({
        'State': ['Alabama', 'Wyoming', 'Arizona'], 'EV': [1, 2, 3],
        'PHEV': [1, 1, 1], 'HEV': [1, 1, 1], 'Gasoline': [7, 6, 5]})}
    merged = rtrc.state_merged(transit, vehicles, 2020)
    assert 2 == len(merged)
    assert 1 == merged[2020].isna().sum()


def main() -> None:
    test_aggregate_terrain()
    test_merge_data()
    test_correlations()
    test_missing_ridership()
    print('All tests passed!')


if __name__ == '__main__':
    main()
