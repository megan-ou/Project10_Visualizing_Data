import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

def graph_deaths_over_time(data: pd.DataFrame):
    """
    Function that reads data from a DataFrame and generates a graph of Covid deaths
    over time.

    Args:
        data(pd.DataFrame): DataFrame containing Covid death data

    Returns: Pandas DataFrame containing two columns of submission_date and tot_death calculated
     from the new_death column

    """
    # Reformat the data by grouping the data by state and summing the new death count
    deaths_over_time = data[['submission_date', 'new_death']].groupby(['submission_date']).sum()
    deaths_over_time.rename(columns={'new_death': 'tot_death'}, inplace=True)
    # groupby() makes state the DF's index value, reset index values here so state can be properly accessed
    deaths_over_time.reset_index(level=0, inplace=True)

    # Reformat date
    data['submission_date'] = pd.to_datetime(data['submission_date'], yearfirst=True)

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