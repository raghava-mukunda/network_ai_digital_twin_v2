class TransmissionModel:

    def __init__(

        self,

        bandwidth

    ):

        self.bandwidth = bandwidth

    def delay(

        self,

        packet

    ):

        return (

            packet.size_bits

            /

            self.bandwidth

        )