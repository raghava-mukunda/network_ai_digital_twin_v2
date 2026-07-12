from traffic.pcap_reader import (
    PCAPReader
)

from evaluation.benchmark import (
    Benchmark
)


reader = PCAPReader(

    "dataset/traces/bigFlows.pcap"

)

packets = reader.read(

    limit=50000

)

benchmark = Benchmark(

    packets

)

for scale in [

    1,

    2,

    5,

    10,

    20,

    50,

    100

]:

    print()

    print("=" * 80)

    print(

        f"LOAD x{scale}"

    )

    print("=" * 80)

    results = (

        benchmark.evaluate(

            scale

        )

    )

    for scheduler, metrics in results.items():

        print()

        print(

            scheduler

        )

        print(

            metrics

        )