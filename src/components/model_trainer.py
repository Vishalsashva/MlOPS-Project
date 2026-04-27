import os
import sys
from dataclasses import dataclass
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from src.utils import save_object
import mlflow
import mlflow.sklearn

@dataclass
class ModelTrainerConfig:
    trained_model_file_path: str = os.path.join("artifacts", "model.pkl")

class ModelTrainer:
    def __init__(self):
        self.model_trainer_config = ModelTrainerConfig()

    def initiate_model_trainer(self, train_array, test_array):
        try:
            print("Splitting training and test input data")
            X_train, y_train, X_test, y_test = (
                train_array[:, :-1],
                train_array[:, -1],
                test_array[:, :-1],
                test_array[:, -1]
            )

            # Start MLflow run
            with mlflow.start_run():
                model = XGBClassifier(n_estimators=100, learning_rate=0.1, random_state=42)
                model.fit(X_train, y_train)

                predicted = model.predict(X_test)

                # Metrics
                acc = accuracy_score(y_test, predicted)
                prec = precision_score(y_test, predicted)
                rec = recall_score(y_test, predicted)
                f1 = f1_score(y_test, predicted)

                # Log to MLflow
                mlflow.log_param("n_estimators", 100)
                mlflow.log_param("learning_rate", 0.1)
                mlflow.log_metric("accuracy", acc)
                mlflow.log_metric("precision", prec)
                mlflow.log_metric("recall", rec)
                mlflow.log_metric("f1_score", f1)
                
                # MLflow model registry (local for now)
                mlflow.sklearn.log_model(model, "model")

                print(f"Model Training completed. Acc: {acc:.4f}, F1: {f1:.4f}")

                save_object(
                    file_path=self.model_trainer_config.trained_model_file_path,
                    obj=model
                )

                return acc, f1

        except Exception as e:
            raise e
