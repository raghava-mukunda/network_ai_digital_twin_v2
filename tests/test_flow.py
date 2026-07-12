from traffic.pcap_reader import (
    PCAPReader
)

from source.flow_model import (
    FlowBuilder
)

from source.arrival_model import (
    ArrivalModel
)

from traffic.traffic_window import (
    TrafficWindow
)


reader = PCAPReader(

    "dataset/traces/bigFlows.pcap"

)

packets = reader.read(

    limit=50000

)

print()

print("Building Flows...")

builder = FlowBuilder()

flows = builder.build(

    packets

)

print(

    "Flows:",

    len(flows)

)

print()

print(

    "Packet Rate:",

    ArrivalModel(

        packets

    ).packet_rate()

)

print(

    "Average IAT:",

    ArrivalModel(

        packets

    ).average_interarrival()

)

print(

    "Burstiness:",

    ArrivalModel(

        packets

    ).burstiness()

)

print()

windows = (

    TrafficWindow(

        1.0

    ).split(

        packets

    )

)

print(

    "Windows:",

    len(windows)

)

print(

    "Packets in First Window:",

    len(

        windows[0]

    )

)