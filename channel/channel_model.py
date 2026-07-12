from channel.propagation import (

    PropagationModel

)

from channel.transmission import (

    TransmissionModel

)

from channel.error_model import (

    ErrorModel

)


class ChannelModel:

    def __init__(

        self,

        bandwidth,

        distance,

        propagation_speed,

        ber,

        processing_delay

    ):

        self.transmission = (

            TransmissionModel(

                bandwidth

            )

        )

        self.propagation = (

            PropagationModel(

                distance,

                propagation_speed

            )

        )

        self.error = (

            ErrorModel(

                ber

            )

        )

        self.processing_delay = (

            processing_delay

        )

    def process(

        self,

        packet

    ):

        packet.transmission_delay = (

            self.transmission.delay(

                packet

            )

        )

        packet.propagation_delay = (

            self.propagation.delay()

        )

        packet.processing_delay = (

            self.processing_delay

        )

        packet.corrupted = (

            self.error.packet_error(

                packet

            )

        )

        return packet