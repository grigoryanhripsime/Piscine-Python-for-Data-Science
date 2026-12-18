import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    """
    Load a CSV file and display its dimensions.
    """

    if not isinstance(path, str):
        print("Error: Path must be a string.")
        return None

    if not path.lower().endswith(".csv"):
        print("Error: Please provide a filename ending in .csv.")
        return None

    try:
        df = pd.read_csv(path)
    except (OSError, ValueError) as error:
        print(f"Error loading {path!r}: {error}")
        return None

    print(f"Loading dataset of dimensions {df.shape}")
    return df
