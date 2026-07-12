import copy


class ArrivalScaler:

    def __init__(

        self,

        scale

    ):

        self.scale = scale

    def scale_packets(

        self,

        packets

    ):

        packets = copy.deepcopy(

            packets

        )

        if len(

            packets

        ) == 0:

            return packets

        start = packets[0].timestamp

        for packet in packets:

            relative = (

                packet.timestamp

                -

                start

            )

            packet.timestamp = (

                start

                +

                relative

                /

                self.scale

            )

        return packets