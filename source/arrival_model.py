import numpy as np


class ArrivalModel:

    def __init__(

        self,

        packets

    ):

        self.packets = sorted(

            packets,

            key=lambda p:

            p.timestamp

        )

    def packet_rate(

        self

    ):

        duration = (

            self.packets[-1].timestamp

            -

            self.packets[0].timestamp

        )

        return (

            len(self.packets)

            /

            duration

        )

    def interarrival_times(

        self

    ):

        timestamps = [

            p.timestamp

            for p

            in self.packets

        ]

        return np.diff(

            timestamps

        )

    def average_interarrival(

        self

    ):

        return np.mean(

            self.interarrival_times()

        )

    def burstiness(

        self

    ):

        ia = (

            self.interarrival_times()

        )

        return (

            np.std(ia)

            /

            np.mean(ia)

        )