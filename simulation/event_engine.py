from simulation.event import Event

from simulation.event_queue import EventQueue


class EventEngine:

    def __init__(

        self,

        router

    ):

        self.router = router

        self.events = EventQueue()

        self.current_time = 0

    def initialize(

        self,

        packets

    ):

        for packet in packets:

            self.events.push(

                Event(

                    time=packet.timestamp,

                    priority=0,

                    event_type="ARRIVAL",

                    packet=packet

                )

            )

    def run(

        self,

        packets

    ):

        self.initialize(

            packets

        )

        processed = 0

        while not self.events.empty():

            event = self.events.pop()

            self.current_time = event.time

            if event.event_type == "ARRIVAL":

                accepted = self.router.arrival(

                    event.packet

                )

                if accepted:

                    result = self.router.schedule(

                        self.current_time

                    )

                    if result is not None:

                        packet, departure = result

                        self.events.push(

                            Event(

                                time=departure,

                                priority=1,

                                event_type="DEPARTURE",

                                packet=packet

                            )

                        )

            elif event.event_type == "DEPARTURE":

                self.router.departure(

                    event.packet

                )

                result = self.router.schedule(

                    self.current_time

                )

                if result is not None:

                    packet, departure = result

                    self.events.push(

                        Event(

                            time=departure,

                            priority=1,

                            event_type="DEPARTURE",

                            packet=packet

                        )

                    )

            processed += 1

            if processed % 10000 == 0:

                print(

                    f"Processed {processed:,} events"

                )

        return self.router