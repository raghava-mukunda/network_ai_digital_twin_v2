import numpy as np


class DelayMetric:

    @staticmethod
    def compute(

        packets

    ):

        if len(

            packets

        ) == 0:

            return 0

        return float(

            np.mean(

                [

                    p.total_delay

                    for p

                    in packets

                ]

            )

        )