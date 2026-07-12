from router.router import Router

from simulation.event_engine import EventEngine

from metrics.delay import DelayMetric

from metrics.jitter import JitterMetric

from metrics.loss import LossMetric

from metrics.throughput import ThroughputMetric

from source.arrival_scaler import ArrivalScaler


class Benchmark:

    def __init__(

        self,

        packets

    ):

        self.original_packets = packets

    def evaluate(

        self,

        load_scale

    ):

        packets = (

            ArrivalScaler(

                load_scale

            ).scale_packets(

                self.original_packets

            )

        )

        results = {}

        for scheduler in [

            "FIFO",

            "PQ",

            "WFQ",

            "HTB"

        ]:

            router = Router(

                scheduler

            )

            engine = EventEngine(

                router

            )

            router = engine.run(

                packets

            )

            departed = (

                router.departed

            )

            results[

                scheduler

            ] = {

                "delay":

                DelayMetric.compute(

                    departed

                ),

                "jitter":

                JitterMetric.compute(

                    departed

                ),

                "throughput":

                ThroughputMetric.compute(

                    departed

                ),

                "loss":

                LossMetric.compute(

                    router

                )

            }

        return results