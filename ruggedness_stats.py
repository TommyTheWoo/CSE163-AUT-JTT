"""
This file computes the statistics of the ruggedness dataset,
and creates plots that summurize the results.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="darkgrid", palette="muted")


def read_ruggedness_data(dataset_filepath: str, sheet: str) -> pd.DataFrame:
    """
    Reads the ruggedness Scales 2020 excel sheet as a DataFrame.
    """
    return pd.read_excel(dataset_filepath, sheet_name=sheet, header=1)


def road_tri_stats(df: pd.DataFrame, state_col: str,
                   road_tri: str) -> pd.DataFrame:
    """
    Returns the statistics of the Road_TRI_Mean column.
    States are sorted by mean in descending order.
    """
    road_tri_desc = (df.groupby(state_col)[road_tri].describe())
    road_stats = road_tri_desc.sort_values(by='mean', ascending=False)
    return road_stats


def area_tri_stats(df: pd.DataFrame, state_col: str,
                   area_TRI: str) -> pd.DataFrame:
    """
    Returns the statistics of the Area_TRI_Mean column.
    States are sorted by mean in descending order.
    """
    area_tri_desc = (df.groupby(state_col)[area_TRI].describe())
    area_stats = area_tri_desc.sort_values(by='mean', ascending=False)
    return area_stats


def state_road_tri_plot(stats: pd.DataFrame, state_col: str,
                        stat_col: str) -> None:
    """
    Takes in a DataFrame of the statistical summary of the mean
    road TRI, a state column and a statistical category column,
    then creates a scatter plot that shows all U.S. states
    ranked by mean road TRI.
    """
    stats = stats.reset_index()
    plt.figure(figsize=(8, 12))
    sns.scatterplot(data=stats, x=stat_col, y=state_col)
    plt.title('States ranked by mean road TRI (Terrain Ruggedness Index)',
              fontweight='bold')
    plt.ylabel('State')
    plt.xlabel('Total mean road TRI across 2020 census tracts (meters)')
    plt.savefig('scatter_plot_road_TRI.png',
                bbox_inches='tight')


def state_area_tri_plot(stats: pd.DataFrame, state_col: str,
                        stat_col: str) -> None:
    """
    Takes in a DataFrame of the statistical summary of the mean
    area TRI, a state column and a statistical category column,
    then creates a scatter plot that shows all U.S. states
    ranked by mean area TRI.
    """

    stats = stats.reset_index()
    plt.figure(figsize=(9, 12))
    sns.scatterplot(data=stats, x=stat_col, y=state_col)
    plt.title('States ranked by mean area TRI (Terrain Ruggedness Index)',
              fontweight='bold')
    plt.ylabel('State')
    plt.xlabel('Total mean area TRI across 2020 census tracts (meters)')
    plt.savefig('scatter_plot_area_TRI.png',
                bbox_inches='tight')


def main():
    df = read_ruggedness_data('(read)ruggedness-scales-2020-tracts.xlsx',
                              'Ruggedness Scales 2020 Data')
    road_summary = road_tri_stats(df, 'StateName20', 'RoadTRI_Mean')
    road_summary.to_csv('road_summary.csv')
    area_summary = area_tri_stats(df, 'StateName20', 'AreaTRI_Mean')
    area_summary.to_csv('area_summary.csv')
    state_road_tri_plot(road_summary, 'StateName20', 'mean')
    state_area_tri_plot(area_summary, 'StateName20', 'mean')
    return df


if __name__ == '__main__':
    main()
