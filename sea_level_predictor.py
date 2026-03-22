import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Load data
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(16, 6))
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], label='Original Data')

    # Line of best fit 1 — using all data (1880 to 2050)
    slope1, intercept1, _, _, _ = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_ext1 = pd.Series(range(1880, 2051))
    ax.plot(years_ext1, intercept1 + slope1 * years_ext1,
            color='red', label='Best Fit Line (1880-2050)')

    # Line of best fit 2 — using data from 2000 onwards
    df_recent = df[df['Year'] >= 2000]
    slope2, intercept2, _, _, _ = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    years_ext2 = pd.Series(range(2000, 2051))
    ax.plot(years_ext2, intercept2 + slope2 * years_ext2,
            color='green', label='Best Fit Line (2000-2050)')

    # Labels and title
    ax.set_title('Rise in Sea Level')
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.legend()

    fig.savefig('sea_level_plot.png')
    return ax

# ---- Test it ----
draw_plot()
print("Done! Check sea_level_plot.png in your folder.")
