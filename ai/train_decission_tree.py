import joblib

from sklearn.tree import DecisionTreeClassifier

from sklearn.model_selection import train_test_split

from sklearn.metrics import (

    accuracy_score,

    classification_report

)

from ai.dataset_loader import (

    DatasetLoader

)


class DecisionTreeTrainer:

    def __init__(

        self,

        max_depth=8

    ):

        self.model = (

            DecisionTreeClassifier(

                max_depth=max_depth,

                random_state=42

            )

        )

    def train(

        self,

        csv_file

    ):

        X, y = DatasetLoader(

            csv_file

        ).load()

        X_train,\

        X_test,\

        y_train,\

        y_test = train_test_split(

            X,

            y,

            test_size=0.2,

            random_state=42,

            stratify=y

        )

        self.model.fit(

            X_train,

            y_train

        )

        predictions = (

            self.model.predict(

                X_test

            )

        )

        accuracy = accuracy_score(

            y_test,

            predictions

        )

        print()

        print("="*60)

        print("Decision Tree")

        print("="*60)

        print()

        print(

            "Accuracy:",

            accuracy

        )

        print()

        print(

            classification_report(

                y_test,

                predictions

            )

        )

        joblib.dump(

            self.model,

            "models/decision_tree.pkl"

        )

        print(

            "Model Saved"

        )