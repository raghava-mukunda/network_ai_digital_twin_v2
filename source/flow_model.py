from collections import defaultdict


class Flow:

    def __init__(

        self,

        flow_id

    ):

        self.flow_id = flow_id

        self.packets = []

        self.total_bytes = 0

        self.start_time = None

        self.end_time = None

    def add_packet(

        self,

        packet

    ):

        self.packets.append(

            packet

        )

        self.total_bytes += (

            packet.size_bytes

        )

        if self.start_time is None:

            self.start_time = (

                packet.timestamp

            )

        self.end_time = (

            packet.timestamp

        )

    @property
    def duration(self):

        if self.start_time is None:

            return 0

        return (

            self.end_time

            -

            self.start_time

        )

    @property
    def packet_count(self):

        return len(

            self.packets

        )

    @property
    def throughput(self):

        if self.duration == 0:

            return 0

        return (

            self.total_bytes

            *

            8

            /

            self.duration

        )


class FlowBuilder:

    def build(

        self,

        packets

    ):

        flows = defaultdict(

            lambda: None

        )

        for packet in packets:

            if (

                flows[packet.flow_id]

                is None

            ):

                flows[packet.flow_id] = (

                    Flow(

                        packet.flow_id

                    )

                )

            flows[packet.flow_id].add_packet(

                packet

            )

        return list(

            flows.values()

        )