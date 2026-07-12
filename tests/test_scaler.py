from traffic.pcap_reader import (
    PCAPReader
)

from source.arrival_scaler import (
    ArrivalScaler
)


reader = PCAPReader(

    "dataset/traces/bigFlows.pcap"

)

packets = reader.read(

    limit=20

)

print()

print("Original")

for p in packets[:5]:

    print(

        p.timestamp

    )

print()

scaled = (

    ArrivalScaler(

        10

    ).scale_packets(

        packets

    )

)

print("Scaled x10")

for p in scaled[:5]:

    print(

        p.timestamp

    )