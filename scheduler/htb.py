from collections import deque


class HTBClass:

    def __init__(

        self,

        rate,

        bucket

    ):

        self.rate = rate

        self.bucket = bucket

        self.tokens = bucket

        self.queue = deque()


class HTB:

    def __init__(self):

        self.classes = {

            "VoIP":

            HTBClass(

                60e6,

                5e6

            ),

            "Video":

            HTBClass(

                30e6,

                5e6

            ),

            "FTP":

            HTBClass(

                10e6,

                5e6

            )

        }

    def enqueue(

        self,

        packet

    ):

        self.classes[

            packet.traffic_class

        ].queue.append(

            packet

        )

    def dequeue(

        self

    ):

        for cls in [

            "VoIP",

            "Video",

            "FTP"

        ]:

            queue = self.classes[

                cls

            ].queue

            if queue:

                return queue.popleft()

        return None

    def empty(

        self

    ):

        return all(

            len(

                self.classes[c].queue

            ) == 0

            for c

            in self.classes

        )

    def size(

        self

    ):

        total = 0

        for c in self.classes:

            total += len(

                self.classes[c].queue

            )

        return total