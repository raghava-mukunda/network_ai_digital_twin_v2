class ThroughputMetric:

    @staticmethod
    def compute(

        packets

    ):

        if len(

            packets

        ) == 0:

            return 0

        bits = sum(

            p.size_bits

            for p

            in packets

        )

        duration = (

            packets[-1].departure_time

            -

            packets[0].timestamp

        )

        if duration <= 0:

            return 0

        return bits / duration