from scapy.all import (

    PcapReader

)

from scapy.layers.inet import (

    IP,

    TCP,

    UDP

)

from traffic.packet import (

    Packet

)

from traffic.protocol_classifier import (

    ProtocolClassifier

)

from config.network_params import (

    HEADER_BYTES

)


class PCAPReader:


    def __init__(

        self,

        filename

    ):

        self.filename = filename


    def read(

        self,

        limit=None

    ):


        packets = []

        count = 0


        print(

            "\nReading PCAP...\n"

        )


        with PcapReader(

            self.filename

        ) as capture:


            for pkt in capture:


                if IP not in pkt:

                    continue


                count += 1


                if (

                    count % 10000

                    ==

                    0

                ):

                    print(

                        f"{count:,} packets"

                    )


                if (

                    limit is not None

                    and

                    count > limit

                ):

                    break


                src_port = 0

                dst_port = 0

                protocol = "OTHER"


                if TCP in pkt:

                    protocol = "TCP"

                    src_port = pkt[TCP].sport

                    dst_port = pkt[TCP].dport


                elif UDP in pkt:

                    protocol = "UDP"

                    src_port = pkt[UDP].sport

                    dst_port = pkt[UDP].dport


                traffic_class, priority = (

                    ProtocolClassifier.classify(

                        protocol,

                        src_port,

                        dst_port

                    )

                )


                flow = (

                    f"{pkt[IP].src}_"

                    f"{pkt[IP].dst}_"

                    f"{src_port}_"

                    f"{dst_port}_"

                    f"{protocol}"

                )


                packets.append(

                    Packet(

                        packet_id=count,

                        flow_id=flow,

                        timestamp=float(pkt.time),

                        source_ip=pkt[IP].src,

                        destination_ip=pkt[IP].dst,

                        source_port=src_port,

                        destination_port=dst_port,

                        protocol=protocol,

                        traffic_class=traffic_class,

                        priority=priority,

                        payload_bytes=len(pkt),

                        header_bytes=HEADER_BYTES

                    )

                )


        print(

            f"\nLoaded {len(packets):,} packets"

        )

        return packets