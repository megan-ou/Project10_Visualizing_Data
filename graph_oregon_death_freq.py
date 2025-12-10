import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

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
    oregon_death_freq.fillna(0, inplace=True)

    return oregon_death_freq