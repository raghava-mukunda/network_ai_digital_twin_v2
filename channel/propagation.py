class PropagationModel:

    def __init__(

        self,

        distance,

        propagation_speed

    ):

        self.distance = distance

        self.propagation_speed = propagation_speed

    def delay(

        self

    ):

        return (

            self.distance

            /

            self.propagation_speed

        )