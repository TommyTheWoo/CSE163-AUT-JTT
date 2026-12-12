"""
Tests the ruggedness_stats.py file.
"""
import pandas as pd
import ruggedness_stats as rs


def missing_values(df: pd.DataFrame) -> int:
    """
    Takes in a DataFrame df, returns
    the count of any rows with missing values.
    """
    return len(df) - len(df.dropna())


def check_rows(df: pd.DataFrame) -> int:
    """
    Takes in a DataFrame df of the ruggedness file and
    returns any the number of rows that have a 0 value in both the RoadTRI_Min
    and RoadTRI_Count columns.
    """
    zero_min_rows = df[df['RoadTRI_Min'] == 0]
    zero_count_rows = (zero_min_rows['RoadTRI_Count'] == 0).sum()
    return zero_count_rows


def test_check_rows() -> None:
    """
    Tests that both values must be zero for a row to be counted.
    """
    data = pd.DataFrame({
        'RoadTRI_Min': [0, 0, 5],
        'RoadTRI_Count': [0, 3, 0]
    })
    assert check_rows(data) == 1


def test_missing_values() -> None:
    """
    Tests counting rows with missing values, including multiple
    missing values in the same row.
    """
    data = pd.DataFrame({
        'a': [1, None, None],
        'b': [2, 3, None]
    })
    assert missing_values(data) == 2


def test_tri_stats() -> None:
    """
    Tests state means and descending order for both TRI summaries.
    """
    data = pd.DataFrame({
        'StateName20': ['A', 'A', 'B'],
        'RoadTRI_Mean': [2, 4, 8],
        'AreaTRI_Mean': [10, 20, 5]
    })

    road = rs.road_tri_stats(data, 'StateName20', 'RoadTRI_Mean')
    assert list(road.index) == ['B', 'A']
    assert road.loc['A', 'mean'] == 3
    assert road.loc['B', 'mean'] == 8
    assert road.loc['A', 'count'] == 2

    area = rs.area_tri_stats(data, 'StateName20', 'AreaTRI_Mean')
    assert list(area.index) == ['A', 'B']
    assert area.loc['A', 'mean'] == 15
    assert area.loc['B', 'mean'] == 5


def main():
    test_check_rows()
    test_missing_values()
    test_tri_stats()

    df = rs.read_ruggedness_data(
        '(read)ruggedness-scales-2020-tracts.xlsx',
        'Ruggedness Scales 2020 Data'
    )
    assert check_rows(df) == 0
    print("All tests passed!")
    print(f'There are {missing_values(df)} rows with missing values.')


if __name__ == '__main__':
    main()
