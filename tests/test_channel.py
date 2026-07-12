from traffic.pcap_reader import (

    PCAPReader

)

from channel.channel_model import (

    ChannelModel

)

from service.service_model import (

    ServiceModel

)

from config.network_params import (

    DEFAULT_BANDWIDTH,

    DEFAULT_DISTANCE,

    DEFAULT_PROPAGATION_SPEED,

    DEFAULT_BER,

    DEFAULT_PROCESSING_DELAY

)


reader = PCAPReader(

    "dataset/traces/bigFlows.pcap"

)

packets = reader.read(

    limit=20

)

channel = ChannelModel(

    DEFAULT_BANDWIDTH,

    DEFAULT_DISTANCE,

    DEFAULT_PROPAGATION_SPEED,

    DEFAULT_BER,

    DEFAULT_PROCESSING_DELAY

)

service = ServiceModel(

    DEFAULT_BANDWIDTH

)

print()

for packet in packets:

    packet = channel.process(

        packet

    )

    packet = service.serve(

        packet

    )

    print(

        packet.packet_id,

        packet.traffic_class,

        round(

            packet.total_delay,

            8

        ),

        packet.corrupted

    )