import pandas as pd

from visualization.heatmaps import (

    HeatMapGenerator

)


def main():

    df = pd.read_csv(

        "results/results.csv"

    )

    HeatMapGenerator(

        df

    ).generate_all()

    print()

    print(

        "Heatmaps Generated"

    )

    print(

        "results/"

    )


if __name__ == "__main__":

    main()