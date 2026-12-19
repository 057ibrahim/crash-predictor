"""Basic exploratory analysis for recorded crash-game results."""

import pandas as pd

DATA_FILE = "crash_results.csv"


def main():
    data = pd.read_csv(DATA_FILE)
    print(data.describe(include="all"))


if __name__ == "__main__":
    main()
