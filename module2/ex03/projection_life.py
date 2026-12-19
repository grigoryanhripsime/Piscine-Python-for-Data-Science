import matplotlib.pyplot as plt
from load_csv import load


def main():
    """
    Plot life expectancy against GDP per capita in 1900.
    """
    try:
        gdp = load("income_per_person_gdppercapita_ppp_inflation_adjusted.csv")
        life = load("life_expectancy_years.csv")

        if gdp is None or life is None:
            print("Error: Failed to load the datasets.")
            return

        gdp = gdp[["country", "1900"]].rename(columns={"1900": "gdp"})
        life = life[["country", "1900"]].rename(
            columns={"1900": "life_expectancy"}
        )

        result = gdp.merge(life, on="country").dropna()
        result = result[result["gdp"] > 0]

        if result.empty:
            print("Error: No valid data found for 1900.")
            return

        plt.scatter(result["gdp"], result["life_expectancy"],
                    label="Countries")
        plt.xscale("log")
        plt.xticks([300, 1000, 10000], ["300", "1k", "10k"])
        plt.title("1900")
        plt.xlabel("Gross domestic product per capita")
        plt.ylabel("Life Expectancy")
        plt.legend(loc="upper left")
        plt.tight_layout()
        plt.show()
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
