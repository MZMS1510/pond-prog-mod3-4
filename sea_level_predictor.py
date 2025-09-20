import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')


    # Create scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])


    # Create first line of best fit
    # Use linear regression on all data (1880-2013)
    result_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    slope_all, intercept_all = result_all.slope, result_all.intercept
    
    # Create line extending from first year to 2050
    years_extended = np.arange(df['Year'].min(), 2051)
    line_all = slope_all * years_extended + intercept_all
    plt.plot(years_extended, line_all, 'r-', label='Best fit line (1880-2013)')


    # Create second line of best fit
    # Filter data from year 2000 onwards
    df_recent = df[df['Year'] >= 2000]
    result_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    slope_recent, intercept_recent = result_recent.slope, result_recent.intercept
    
    # Create line extending from 2000 to 2050
    years_recent = np.arange(2000, 2051)
    line_recent = slope_recent * years_recent + intercept_recent
    plt.plot(years_recent, line_recent, 'g-', label='Best fit line (2000-2013)')


    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')

    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()