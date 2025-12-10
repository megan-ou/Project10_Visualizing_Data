import pandas as pd
import matplotlib.pyplot as plt

def graph_deaths_by_state(data: pd.DataFrame):
    """
    Function that reads data from a DataFrame and generates a graph of Covid deaths
    by state.

    Args:
        data(pd.DataFrame): DataFrame containing Covid death data

    Returns: Pandas DataFrame containing two columns of state and tot_death calculated
     from the new_death column
    """
    # Reformat the data by grouping the data by state and summing the new death count
    data['date'] = pd.to_datetime(data['submission_date'])
    deaths_by_state = data[['state', 'new_death']].groupby(['state']).sum()
    deaths_by_state.rename(columns={'new_death': 'tot_death'}, inplace=True)
    # groupby() makes state the DF's index value, reset index values here so state can be properly accessed
    deaths_by_state.reset_index(level=0, inplace=True)
    # print(deaths_by_state); check to see if DF is generated properly

    # generate a column graph

    fig, ax = plt.subplots()
    ax.bar(deaths_by_state['state'], deaths_by_state['tot_death'])
    ax.set_xlabel('State', fontsize=14)
    ax.set_ylabel('Total Deaths', fontsize=14)
    # Rotate x-axis labels so that they fit better
    ax.tick_params(axis='x', labelrotation=90)
    ax.set_title('Total Covid Deaths by State: 01/22/2020-01/16/2022')

    fig.savefig('deaths_by_state.png', transparent=False)

    return deaths_by_state