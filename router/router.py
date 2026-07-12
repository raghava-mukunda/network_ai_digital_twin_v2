from router.buffer import Buffer

from scheduler.scheduler import Scheduler

from channel.channel_model import ChannelModel

from service.service_model import ServiceModel

from config.network_params import (

    DEFAULT_BANDWIDTH,

    DEFAULT_DISTANCE,

    DEFAULT_PROPAGATION_SPEED,

    DEFAULT_BER,

    DEFAULT_PROCESSING_DELAY

)


class Router:

    def __init__(

        self,

        scheduler_name,

        buffer_size=250000

    ):

        self.buffer = Buffer(

            buffer_size

        )

        self.scheduler = Scheduler(

            scheduler_name

        )

        self.channel = ChannelModel(

            DEFAULT_BANDWIDTH,

            DEFAULT_DISTANCE,

            DEFAULT_PROPAGATION_SPEED,

            DEFAULT_BER,

            DEFAULT_PROCESSING_DELAY

        )

        self.service = ServiceModel(

            DEFAULT_BANDWIDTH

        )

        self.departed = []

    def arrival(

        self,

        packet

    ):

        packet = self.channel.process(

            packet

        )

        accepted = self.buffer.enqueue(

            packet

        )

        if accepted:

            self.scheduler.enqueue(

                packet

            )

        return accepted

    def schedule(

        self,

        current_time

    ):

        if self.scheduler.empty():

            return None

        if not self.service.available(

            current_time

        ):

            return None

        packet = self.scheduler.dequeue()

        self.buffer.remove(

            packet

        )

        departure = self.service.reserve(

            packet,

            current_time

        )

        return packet, departure

    def departure(

        self,

        packet

    ):

        self.departed.append(

            packet

        )