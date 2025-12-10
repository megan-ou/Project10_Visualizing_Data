import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

def graph_deaths_by_state(data: pd.DataFrame):
    """
    Function that reads data from a DataFrame and generates a graph of Covid deaths
    by state.

    Args:
        data(pd.DataFrame): DataFrame containing Covid death data

    Returns: Pandas DataFrame containing two columns of state and tot_death calculated
     from the new_death column
    """
    deaths_by_state = format_dataframe(data,'state')

    #generate a column graph

    fig, ax = plt.subplots()
    ax.bar(deaths_by_state['state'], deaths_by_state['tot_death'])
    ax.set_xlabel('State', fontsize=14)
    ax.set_ylabel('Total Deaths', fontsize=14)
    #Rotate x-axis labels so that they fit better
    ax.tick_params(axis='x', labelrotation=90)
    ax.set_title('Total Covid Deaths by State: 01/22/2020-01/16/2022')

    plt.tight_layout()
    fig.savefig('deaths_by_state.png', transparent=False)

    return deaths_by_state

def graph_deaths_over_time(data: pd.DataFrame):
    """
    Function that reads data from a DataFrame and generates a graph of Covid deaths
    over time.

    Args:
        data(pd.DataFrame): DataFrame containing Covid death data

    Returns: Pandas DataFrame containing two columns of submission_date and tot_death calculated
     from the new_death column

    """
    deaths_over_time = format_dataframe(data, 'submission_date')

    #Calculate the rolling averages
    average = deaths_over_time.sort_values(by='submission_date')
    average['seven'] = average['tot_death'].rolling(window=7).mean()
    average['thirty'] = average['tot_death'].rolling(window=30).mean()
    average['ninety'] = average['tot_death'].rolling(window=90).mean()

    #generate an xy scatter diagram
    fig, ax = plt.subplots()
    ax.scatter(deaths_over_time['submission_date'], deaths_over_time['tot_death'], color='orange', label='Actual')

    #Plot 7 day average
    ax.plot(average['submission_date'], average['seven'], color='darkred', label='7-day Moving Average')
    #Plot 30 day average
    ax.plot(average['submission_date'], average['thirty'], color='blue', label='30-day Moving Average')
    #Plot 90 day average
    ax.plot(average['submission_date'], average['ninety'], color='green', label='90-day Moving Average')

    ax.set_xlabel('Submission Date', fontsize=14)
    ax.xaxis.set_major_locator(MaxNLocator(9))
    ax.tick_params(axis='x', labelrotation=45)
    ax.set_ylabel('Total Deaths', fontsize=14)
    ax.set_title('Covid Deaths Over Time: 01/22/2020-01/16/2022')
    ax.legend()

    plt.tight_layout()
    fig.savefig('deaths_over_time.png', transparent=False)

    return deaths_over_time

def graph_oregon_death_freq(data: pd.DataFrame):
    """
    Function that reads data from a DataFrame and generates a graph of OR death frequency.

    Args:
        data(pd.DataFrame): DataFrame containing Covid death data

    Returns: Pandas DataFrame containing two columns of bin and tot_death calculated
     from the new_death column

    """
    #Isolate all deaths in Oregon by grouping new_death by state and isolating oregon
    state_deaths = data[['state', 'new_death']]
    mask = state_deaths['state'] == 'OR'
    or_deaths = state_deaths[mask].copy()
    or_deaths.reset_index(level=0,inplace=True)
    #Drop extra columns, all we need are number values
    or_deaths.drop(columns=['index','state'], inplace=True)


    #Use the hist method to find bin frequencies and bin endpoints for new_deaths by day
    #First find max number of new deaths to calculate the final bin value and create an array of
    # bin values
    max_deaths = or_deaths.max()
    last_bin = round(max_deaths['new_death'], -1)
    bins_start = np.array([0,1,2,5])
    bins_increment = np.arange(start=10, stop=last_bin+20, step=10)

    bins = np.concatenate((bins_start,bins_increment))

    #Create histogram
    fig, ax = plt.subplots()
    ax.hist(or_deaths, bins=bins, color='darkred')
    ax.set_title('Oregon: Frequency of Daily New Deaths')
    ax.set_xlabel('New Deaths (Daily)')
    ax.set_ylabel('New Death Frequency')
    plt.tight_layout()
    fig.savefig('OR_death_freq.png')

    #Create pd DataFrame to return
    bin_data = plt.hist(or_deaths, bins=bins)

    bin_df = pd.DataFrame(bin_data[1])
    tot_death = pd.DataFrame(bin_data[0])

    oregon_death_freq = pd.concat([bin_df,tot_death], axis=1)
    columns = ['bin', 'tot_death']
    oregon_death_freq.columns = columns
    oregon_death_freq.fillna(0)
    oregon_death_freq.fillna(0, inplace=True)

    return oregon_death_freq


def format_dataframe(data: pd.DataFrame, group):
    """
    Helper function that takes in a DataFrame and creates a new DataFrame
    with the necessary columns/data used to generate a graph

    Args:
        data(pd.DataFrame): DataFrame needed to be formatted
        group(String): column to be extracted

    Returns: Formatted DataFrame

    """

    # Reformat the data by grouping the data by state and summing the new death count
    new_dataframe = data[[group, 'new_death']].groupby([group]).sum()
    new_dataframe.rename(columns={'new_death': 'tot_death'}, inplace=True)
    # groupby() makes state the DF's index value, reset index values here so state can be properly accessed
    new_dataframe.reset_index(level=0, inplace=True)

    #Reformat date
    data['submission_date'] = pd.to_datetime(data['submission_date'],yearfirst=True)

    return new_dataframe