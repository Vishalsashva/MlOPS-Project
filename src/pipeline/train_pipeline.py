import sys
from src.components.data_ingestion import DataIngestion
from src.components.data_transformation import DataTransformation
from src.components.model_trainer import ModelTrainer
import mlflow

class TrainPipeline:
    def __init__(self):
        pass

    def run_pipeline(self):
        try:
            print("Running Data Ingestion")
            obj = DataIngestion()
            train_data_path, test_data_path = obj.initiate_data_ingestion()

            print("Running Data Transformation")
            data_transformation = DataTransformation()
            train_arr, test_arr, _ = data_transformation.initiate_data_transformation(train_data_path, test_data_path)

            print("Running Model Trainer")
            # Set MLflow experiment
            mlflow.set_experiment("Water_Quality_Prediction")
            
            model_trainer = ModelTrainer()
            acc, f1 = model_trainer.initiate_model_trainer(train_arr, test_arr)
            
            print(f"Training Pipeline completed successfully. Final Model Accuracy: {acc}")
        except Exception as e:
            print(f"Error in pipeline: {e}")
            raise e

if __name__ == "__main__":
    pipeline = TrainPipeline()
    pipeline.run_pipeline()
