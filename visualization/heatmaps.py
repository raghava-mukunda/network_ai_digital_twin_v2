import os

import pandas as pd

import matplotlib.pyplot as plt


class HeatMapGenerator:

    def __init__(

        self,

        dataframe

    ):

        self.df = dataframe

        os.makedirs(

            "results",

            exist_ok=True

        )

    def draw(

        self,

        metric,

        title,

        filename

    ):

        pivot = self.df.pivot(

            index="Queue",

            columns="Load",

            values=metric

        )

        fig, ax = plt.subplots(

            figsize=(10,4)

        )

        image = ax.imshow(

            pivot.values,

            aspect="auto"

        )

        ax.set_xticks(

            range(

                len(

                    pivot.columns

                )

            )

        )

        ax.set_xticklabels(

            pivot.columns

        )

        ax.set_xlabel(

            "Traffic Load"

        )

        ax.set_yticks(

            range(

                len(

                    pivot.index

                )

            )

        )

        ax.set_yticklabels(

            pivot.index

        )

        ax.set_ylabel(

            "Queue Discipline"

        )

        ax.set_title(

            title

        )

        cbar = plt.colorbar(

            image

        )

        cbar.set_label(

            metric

        )

        for i in range(

            len(

                pivot.index

            )

        ):

            for j in range(

                len(

                    pivot.columns

                )

            ):

                ax.text(

                    j,

                    i,

                    f"{pivot.values[i,j]:.3f}",

                    ha="center",

                    va="center",

                    fontsize=8

                )

        plt.tight_layout()

        plt.savefig(

            f"results/{filename}",

            dpi=300

        )

        plt.close()

    def generate_all(

        self

    ):

        self.draw(

            "Delay",

            "Average Delay",

            "delay_heatmap.png"

        )

        self.draw(

            "Jitter",

            "Average Jitter",

            "jitter_heatmap.png"

        )

        self.draw(

            "Loss",

            "Packet Loss",

            "loss_heatmap.png"

        )

        self.draw(

            "Throughput",

            "Throughput",

            "throughput_heatmap.png"

        )

        self.draw(

            "QoS",

            "QoS Score",

            "qos_heatmap.png"

        )