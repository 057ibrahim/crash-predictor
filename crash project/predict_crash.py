"""Experimental crash-game analysis; not a reliable predictor."""

import pandas as pd

DATA_FILE = "crash_results.csv"


def main():
    data = pd.read_csv(DATA_FILE)
    print("Rows:", len(data))
    print(data.tail())
    print("Historical statistics do not predict future independent outcomes.")


if __name__ == "__main__":
    main()
