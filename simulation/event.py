from dataclasses import dataclass, field

from traffic.packet import Packet


@dataclass(order=True)
class Event:

    # heap ordering
    time: float

    priority: int

    # ignored by heap ordering
    event_type: str = field(compare=False)

    packet: Packet = field(compare=False)