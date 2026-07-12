import pandas as pd


class DatasetLoader:

    def __init__(

        self,

        filename

    ):

        self.filename = filename

    def load(

        self

    ):

        df = pd.read_csv(

            self.filename

        )

        X = df.drop(

            columns=["label"]

        )

        y = df["label"]

        return X, y