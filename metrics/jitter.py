import numpy as np


class JitterMetric:

    @staticmethod
    def compute(

        packets

    ):

        if len(

            packets

        ) < 2:

            return 0

        delays = [

            p.total_delay

            for p

            in packets

        ]

        return float(

            np.mean(

                np.abs(

                    np.diff(

                        delays

                    )

                )

            )

        )