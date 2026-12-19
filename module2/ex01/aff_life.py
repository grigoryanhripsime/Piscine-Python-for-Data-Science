import matplotlib.pyplot as plt
from load_csv import load


def main():
    """Display the life expectancy of Armenia over time."""
    country = "Armenia"

    try:
        df = load("life_expectancy_years.csv")

        if df is None:
            print("Error: Failed to load the life expectancy dataset.")
            return

        result = df[df["country"] == country]

        if result.empty:
            print(f"Error: Country {country!r} was not found.")
            return

        years = result.columns[1:].astype(int)
        life_expectancy = result.iloc[0, 1:].astype(float)

        plt.plot(years, life_expectancy)
        plt.title(f"{country} Life expectancy Projections")
        plt.xlabel("Year")
        plt.ylabel("Life expectancy")
        plt.xticks(range(1800, 2101, 40))
        plt.tight_layout()
        plt.show()
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
