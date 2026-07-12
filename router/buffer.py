from collections import deque


class Buffer:

    def __init__(

        self,

        capacity_bytes

    ):

        self.capacity = capacity_bytes

        self.current_bytes = 0

        self.storage = deque()

        self.received = 0

        self.dropped = 0

    def enqueue(

        self,

        packet

    ):

        self.received += 1

        if (

            self.current_bytes

            +

            packet.size_bytes

            >

            self.capacity

        ):

            packet.dropped = True

            self.dropped += 1

            return False

        self.storage.append(

            packet

        )

        self.current_bytes += (

            packet.size_bytes

        )

        return True

    def remove(

        self,

        packet

    ):

        self.current_bytes -= (

            packet.size_bytes

        )

    @property
    def occupancy(

        self

    ):

        return (

            self.current_bytes

            /

            self.capacity

        )

    @property
    def loss_rate(

        self

    ):

        if self.received == 0:

            return 0

        return (

            self.dropped

            /

            self.received

        )