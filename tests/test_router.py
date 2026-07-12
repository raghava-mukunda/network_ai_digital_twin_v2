from traffic.pcap_reader import PCAPReader

from router.router import Router

from simulation.event_engine import EventEngine

from metrics.delay import DelayMetric

from metrics.jitter import JitterMetric

from metrics.throughput import ThroughputMetric

from metrics.loss import LossMetric


reader = PCAPReader(

    "dataset/traces/bigFlows.pcap"

)

packets = reader.read(

    limit=5000

)


for algorithm in [

    "FIFO",

    "PQ",

    "WFQ",

    "HTB"

]:

    print()

    print("=" * 60)

    print(algorithm)

    print("=" * 60)

    router = Router(

        algorithm

    )

    engine = EventEngine(

        router

    )

    router = engine.run(

        packets

    )

    departed = router.departed

    print(

        "Departed :",

        len(departed)

    )

    print(

        "Delay :",

        DelayMetric.compute(

            departed

        )

    )

    print(

        "Jitter :",

        JitterMetric.compute(

            departed

        )

    )

    print(

        "Throughput :",

        ThroughputMetric.compute(

            departed

        )

    )

    print(

        "Loss :",

        LossMetric.compute(

            router

        )

    )