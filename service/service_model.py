class ServiceModel:

    def __init__(

        self,

        bandwidth

    ):

        self.bandwidth = bandwidth

        self.busy_until = 0

    def available(

        self,

        current_time

    ):

        return (

            current_time

            >=

            self.busy_until

        )

    def service_time(

        self,

        packet

    ):

        return (

            packet.size_bits

            /

            self.bandwidth

        )

    def reserve(

        self,

        packet,

        current_time

    ):

        start = max(

            current_time,

            self.busy_until

        )

        duration = (

            self.service_time(

                packet

            )

        )

        finish = (

            start

            +

            duration

        )

        packet.queue_delay = (

            start

            -

            packet.timestamp

        )

        packet.service_time = (

            duration

        )

        packet.departure_time = (

            finish

        )

        packet.total_delay = (

            packet.transmission_delay

            +

            packet.propagation_delay

            +

            packet.processing_delay

            +

            packet.queue_delay

            +

            duration

        )

        self.busy_until = finish

        return finish