import heapq


class PriorityQueueScheduler:

    def __init__(self):

        self.queue = []

        self.counter = 0

    def enqueue(

        self,

        packet

    ):

        heapq.heappush(

            self.queue,

            (

                -packet.priority,

                self.counter,

                packet

            )

        )

        self.counter += 1

    def dequeue(

        self

    ):

        if len(

            self.queue

        ) == 0:

            return None

        return heapq.heappop(

            self.queue

        )[2]

    def empty(

        self

    ):

        return len(

            self.queue

        ) == 0

    def size(

        self

    ):

        return len(

            self.queue

        )