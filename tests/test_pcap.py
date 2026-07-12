from traffic.pcap_reader import (
    PCAPReader
)


def main():

    reader = PCAPReader(

        "dataset/traces/bigFlows.pcap"

    )

    packets = reader.read(

        limit=50000

    )

    print()

    print("================================")

    print("FIRST PACKET")

    print("================================")

    print(packets[0])

    print()

    print("Total Packets")

    print(len(packets))

    print()

    print("Traffic Classes")

    classes = {}

    for p in packets:

        classes[p.traffic_class] = (

            classes.get(

                p.traffic_class,

                0

            )

            + 1

        )

    print(classes)


if __name__ == "__main__":

    main()