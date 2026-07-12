from collections import deque


class FIFO:

    def __init__(self):

        self.queue = deque()

    def enqueue(

        self,

        packet

    ):

        self.queue.append(

            packet

        )

    def dequeue(

        self

    ):

        if not self.queue:

            return None

        return self.queue.popleft()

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