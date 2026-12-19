import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from load_csv import load


def main():
    """
    Compare the populations of Armenia and France over time.
    """
    try:
        df = load("population_total.csv")

        if df is None:
            print("Error: Failed to load the population dataset.")
            return

        armenia = df.loc[df["country"] == "Armenia", "1800":"2050"]
        france = df.loc[df["country"] == "France", "1800":"2050"]

        if armenia.empty or france.empty:
            print("Error: Armenia or France was not found.")
            return

        years = armenia.columns.astype(int)

        armenia_population = armenia.iloc[0].apply(convert_population)
        france_population = france.iloc[0].apply(convert_population)

        plt.plot(years, armenia_population, label="Armenia")
        plt.plot(years, france_population, label="France")
        plt.title("Population Projections")
        plt.xlabel("Year")
        plt.ylabel("Population")
        plt.xticks(range(1800, 2051, 40))
        plt.gca().yaxis.set_major_formatter(FuncFormatter(format_population))
        plt.legend(loc="lower right")
        plt.tight_layout()
        plt.show()
    except Exception as error:
        print(f"Error: {error}")


def convert_population(value: str) -> float:
    """
    Convert an abbreviated population into a number.
    """
    if value.endswith("k"):
        return float(value[:-1]) * 1000
    if value.endswith("M"):
        return float(value[:-1]) * 1000000
    if value.endswith("B"):
        return float(value[:-1]) * 1000000000
    return float(value)


def format_population(value, position):
    """Format population using K, M or B."""
    if value >= 1e9:
        return f"{value / 1e9:g}B"
    if value >= 1e6:
        return f"{value / 1e6:g}M"
    if value >= 1e3:
        return f"{value / 1e3:g}K"
    return f"{value:g}"


if __name__ == "__main__":
    main()
