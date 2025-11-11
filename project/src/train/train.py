
import os
import sys
import pandas as pd

import structlog
import joblib

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from utils.config import load_config
from utils.save import save_model

logger = structlog.get_logger()

class Training:
    
    def __init__(
            self, 
            X_train: pd.DataFrame, 
            y_train: pd.Series) -> None:
        self.X_train = X_train
        self.y_train = y_train
        self.model_name = load_config().get('model_name')
    
    def train(self, model):
        logger.info("Training model...")
        model.fit(
            self.X_train, 
            self.y_train
        )
        logger.info("Model training completed.")
        save_model(model)
        logger.info(f"Model saved as {self.model_name}.")
        return model