class TrafficWindow:

    def __init__(

        self,

        window_size

    ):

        self.window_size = (

            window_size

        )

    def split(

        self,

        packets

    ):

        windows = []

        if len(

            packets

        ) == 0:

            return windows

        start = (

            packets[0].timestamp

        )

        end = (

            start

            +

            self.window_size

        )

        current = []

        for packet in packets:

            if (

                packet.timestamp

                <= end

            ):

                current.append(

                    packet

                )

            else:

                windows.append(

                    current

                )

                current = [

                    packet

                ]

                start = (

                    packet.timestamp

                )

                end = (

                    start

                    +

                    self.window_size

                )

        if current:

            windows.append(

                current

            )

        return windows