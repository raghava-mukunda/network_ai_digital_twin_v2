import random


class ErrorModel:

    def __init__(

        self,

        ber

    ):

        self.ber = ber

    def packet_error(

        self,

        packet

    ):

        probability = (

            1

            -

            (

                1

                -

                self.ber

            )

            **

            packet.size_bits

        )

        return (

            random.random()

            <

            probability

        )