from collections import defaultdict

from collections import deque

from config.network_params import (

    TRAFFIC_CLASSES

)


class WFQ:

    def __init__(self):

        self.queues = defaultdict(

            deque

        )

        self.weights = {

            k: v["weight"]

            for k, v

            in TRAFFIC_CLASSES.items()

        }

        self.deficit = {

            k: 0

            for k

            in self.weights

        }

        self.quantum = {

            k: self.weights[k] * 1500

            for k

            in self.weights

        }

        self.order = list(

            self.weights.keys()

        )

        self.index = 0

    def enqueue(

        self,

        packet

    ):

        self.queues[

            packet.traffic_class

        ].append(

            packet

        )

    def dequeue(

        self

    ):

        checked = 0

        while checked < len(

            self.order

        ):

            flow = self.order[

                self.index

            ]

            self.deficit[

                flow

            ] += self.quantum[

                flow

            ]

            if self.queues[flow]:

                packet = self.queues[

                    flow

                ][0]

                if (

                    packet.size_bytes

                    <=

                    self.deficit[flow]

                ):

                    self.deficit[

                        flow

                    ] -= packet.size_bytes

                    self.index = (

                        self.index + 1

                    ) % len(

                        self.order

                    )

                    return self.queues[

                        flow

                    ].popleft()

            self.index = (

                self.index + 1

            ) % len(

                self.order

            )

            checked += 1

        return None

    def empty(

        self

    ):

        return all(

            len(q) == 0

            for q

            in self.queues.values()

        )

    def size(

        self

    ):

        return sum(

            len(q)

            for q

            in self.queues.values()

        )