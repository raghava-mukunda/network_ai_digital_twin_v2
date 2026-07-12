from dataclasses import dataclass


@dataclass

class Packet:

    packet_id: int

    flow_id: str

    timestamp: float

    source_ip: str

    destination_ip: str

    source_port: int

    destination_port: int

    protocol: str

    traffic_class: str

    priority: int

    payload_bytes: int

    header_bytes: int

    transmission_delay: float = 0

    propagation_delay: float = 0

    processing_delay: float = 0

    queue_delay: float = 0

    service_time: float = 0

    departure_time: float = 0

    total_delay: float = 0

    corrupted: bool = False

    dropped: bool = False


    @property

    def size_bytes(self):

        return (

            self.payload_bytes

            +

            self.header_bytes

        )


    @property

    def size_bits(self):

        return (

            self.size_bytes

            *

            8

        )


    def __repr__(self):

        return (

            f"<Packet "

            f"id={self.packet_id} "

            f"{self.traffic_class} "

            f"{self.size_bytes}B>"
        )