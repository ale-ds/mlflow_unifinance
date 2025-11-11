
import os
import sys
import structlog
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from utils.config import load_config

logger = structlog.get_logger()

class DataPreprocessor:
    
    def __init__(
            self, 
            pipe: Pipeline) -> None:
        self.pipe = pipe
        self.treined_pipe = None

    def fit_pipeline(self, df: pd.DataFrame):
        logger.info("Training data preprocessing pipeline...")
        self.trained_pipe = self.pipe.fit(df)
        logger.info("Data preprocessing pipeline trained.")
    
    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        if self.trained_pipe is None:
            raise ValueError("Pipeline has not been trained. Please call train() before transform().")
        logger.info("Transforming data using the trained pipeline...")
        data_preprocessed = self.trained_pipe.transform(df)
        return data_preprocessed
    