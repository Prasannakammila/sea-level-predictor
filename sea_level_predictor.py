import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")
    
    # Create scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue')
    
    # Create first line of best fit (all data)
    slope_all, intercept_all, r_value, p_value, std_err = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_all = list(range(df['Year'].min(), 2051))
    plt.plot(years_all, [slope_all * year + intercept_all for year in years_all], 'r', label='Best Fit: All Data')
    
    # Create second line of best fit (from year 2000 onward)
    df_recent = df[df['Year'] >= 2000]
    slope_recent, intercept_recent, r_value, p_value, std_err = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    years_recent = list(range(2000, 2051))
    plt.plot(years_recent, [slope_recent * year + intercept_recent for year in years_recent], 'g', label='Best Fit: 2000+')
    
    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    
    # Save plot
    plt.savefig('sea_level_plot.png')
    return plt.gcf()
