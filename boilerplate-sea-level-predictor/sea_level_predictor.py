import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    sea_level_df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    plot_figure, plot_axes = plt.subplots(figsize=(8,5))
    scatter_plot = plt.scatter(sea_level_df["Year"], sea_level_df["CSIRO Adjusted Sea Level"])

    # Create first line of best fit
    # Includes the whole data range
    all_years_line_fit = linregress(sea_level_df["Year"], sea_level_df["CSIRO Adjusted Sea Level"])

    # Create second line of best fit
    # Fitting from year 2000 to most recent
    year_2000_mask = sea_level_df["Year"] >= 2000
    recent_years_line_fit = linregress(sea_level_df[year_2000_mask]["Year"], sea_level_df[year_2000_mask]["CSIRO Adjusted Sea Level"])

    # Add labels and title
    all_years_range = range(1880, 2051, 1)
    recent_years_range = range(2000, 2051, 1)
    
    plt.plot(all_years_range, all_years_line_fit.slope*all_years_range+all_years_line_fit.intercept, color="red")
    plt.plot(recent_years_range, recent_years_line_fit.slope*recent_years_range+recent_years_line_fit.intercept, color='green')
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")

    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()