import os

from ai.train_decision_tree import (

    DecisionTreeTrainer

)


os.makedirs(

    "models",

    exist_ok=True

)


DecisionTreeTrainer().train(

    "results/queue_dataset.csv"

)