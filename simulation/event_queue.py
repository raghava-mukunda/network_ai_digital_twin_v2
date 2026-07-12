import heapq


class EventQueue:

    def __init__(self):

        self.events = []

    def push(

        self,

        event

    ):

        heapq.heappush(

            self.events,

            event

        )

    def pop(

        self

    ):

        if len(

            self.events

        ) == 0:

            return None

        return heapq.heappop(

            self.events

        )

    def empty(

        self

    ):

        return len(

            self.events

        ) == 0

    def size(

        self

    ):

        return len(

            self.events

        )