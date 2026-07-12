from scheduler.fifo import FIFO
from scheduler.priority import PriorityQueueScheduler
from scheduler.wfq import WFQ
from scheduler.htb import HTB


class Scheduler:

    def __init__(

        self,

        algorithm

    ):

        algorithm = algorithm.upper()

        if algorithm == "FIFO":

            self.scheduler = FIFO()

        elif algorithm == "PQ":

            self.scheduler = PriorityQueueScheduler()

        elif algorithm == "WFQ":

            self.scheduler = WFQ()

        elif algorithm == "HTB":

            self.scheduler = HTB()

        else:

            raise ValueError(

                f"Unknown Scheduler : {algorithm}"

            )

        self.algorithm = algorithm

    def enqueue(

        self,

        packet

    ):

        self.scheduler.enqueue(

            packet

        )

    def dequeue(

        self

    ):

        return self.scheduler.dequeue()

    def empty(

        self

    ):

        return self.scheduler.empty()

    def size(

        self

    ):

        return self.scheduler.size()