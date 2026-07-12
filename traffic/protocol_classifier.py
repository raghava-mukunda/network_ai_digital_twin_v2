from config.network_params import (

    TCP_PORTS,

    UDP_PORTS,

    VIDEO_PORTS,

    TRAFFIC_CLASSES

)


class ProtocolClassifier:


    @staticmethod

    def classify(

        protocol,

        src_port,

        dst_port

    ):


        ports = [

            src_port,

            dst_port

        ]


        if protocol == "TCP":

            for port in ports:

                if port in TCP_PORTS:

                    name = TCP_PORTS[port]

                    if name == "FTP":

                        return (

                            "FTP",

                            TRAFFIC_CLASSES["FTP"]["priority"]

                        )

                    if name in [

                        "HTTP",

                        "HTTPS"

                    ]:

                        return (

                            "Video",

                            TRAFFIC_CLASSES["Video"]["priority"]

                        )


        if protocol == "UDP":

            for port in ports:

                if port in UDP_PORTS:

                    name = UDP_PORTS[port]

                    if name == "VoIP":

                        return (

                            "VoIP",

                            TRAFFIC_CLASSES["VoIP"]["priority"]

                        )

            for port in ports:

                if port in VIDEO_PORTS:

                    return (

                        "Video",

                        TRAFFIC_CLASSES["Video"]["priority"]

                    )


        return (

            "FTP",

            TRAFFIC_CLASSES["FTP"]["priority"]

        )