class WindowGenerator:

    def __init__(

        self,

        window_size

    ):

        self.window_size = window_size

    def generate(

        self,

        packets

    ):

        if len(packets) == 0:

            return []

        windows = []

        current = []

        start = packets[0].timestamp

        end = start + self.window_size

        for packet in packets:

            if packet.timestamp <= end:

                current.append(packet)

            else:

                windows.append(current)

                current = [packet]

                start = packet.timestamp

                end = start + self.window_size

        if current:

            windows.append(current)

        return windows