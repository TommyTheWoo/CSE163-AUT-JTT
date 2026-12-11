"""
Tests vehicle_registration_analysis.py data.
"""

import pandas as pd

import vehicle_registration_analysis as vra

FUELS = ['EV', 'PHEV', 'HEV', 'Gasoline']


def test_statistics() -> None:
    """
    Tests the summary statistics on values with known answers.
    """
    summary = vra.statistics(pd.DataFrame({'EV': [1.0, 2.0, 3.0, 4.0, 5.0]}))
    assert 3.0 == summary.loc['mean', 'EV']
    assert 2.0 == summary.loc['25%', 'EV']
    assert 3.0 == summary.loc['50%', 'EV']
    assert 5.0 == summary.loc['max', 'EV']
    assert 1.5811 == round(summary.loc['std', 'EV'], 4)


def test_avg_slope() -> None:
    """
    Tests the growth rates when every fuel type doubles each year.
    """
    data = {}
    for i, year in enumerate([2016, 2017, 2018, 2019]):
        n = 100 * 2 ** i
        data[year] = pd.DataFrame({
            'State': ['A', 'B'], 'EV': [n / 2, n / 2],
            'PHEV': [n / 2, n / 2], 'HEV': [n / 2, n / 2],
            'Gasoline': [n / 2, n / 2]})
    mean_change, table = vra.avg_slope(data)
    for fuel in FUELS:
        assert abs(100 - mean_change[fuel]) < 1e-6
        assert abs(100 - table.loc[fuel, 'Growth_%/yr']) < 1e-6


def main() -> None:
    test_statistics()
    test_avg_slope()
    print('All tests passed!')


if __name__ == '__main__':
    main()
