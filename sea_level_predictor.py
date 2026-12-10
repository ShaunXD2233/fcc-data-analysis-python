import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import linregress


def draw_plot():
    # 1. Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    # 2. Create scatter plot
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.scatter(
        df["Year"],
        df["CSIRO Adjusted Sea Level"],
        label="Data",
        alpha=0.7,
    )

    # 3. Create first line of best fit (all data through 2050)
    res_all = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    years_all = np.arange(int(df["Year"].min()), 2051)
    ax.plot(
        years_all,
        res_all.intercept + res_all.slope * years_all,
        color="red",
        label="Best Fit (1880-2050)",
    )

    # 4. Create second line of best fit (year >= 2000 through 2050)
    df_recent = df[df["Year"] >= 2000]
    res_recent = linregress(
        df_recent["Year"],
        df_recent["CSIRO Adjusted Sea Level"],
    )
    years_recent = np.arange(2000, 2051)
    ax.plot(
        years_recent,
        res_recent.intercept + res_recent.slope * years_recent,
        color="green",
        label="Best Fit (2000-2050)",
    )

    # 5. Add labels and title
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")
    ax.legend()

    # 6. Save plot and return fig for testing (DO NOT MODIFY)
    plt.savefig("sea_level_plot.png")
    return fig


if __name__ == "__main__":
    draw_plot()
    print("SEA LEVEL PLOT GENERATED!")
