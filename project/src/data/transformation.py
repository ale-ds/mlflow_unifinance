import os
import sys
import pandas as pd

from sklearn.model_selection import train_test_split

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from utils.config import load_config

class DataTransformer:
    
    def __init__(
            self, 
            dataframe: pd.DataFrame) -> None:
        
        self.dataframe = dataframe
        self.target_name = load_config().get('target_name')

    def separate_features_target(self):
        X = self.dataframe.drop(columns=[self.target_name])
        y = self.dataframe[self.target_name]
        return X, y
    
    def split_data(self):
        X, y = self.separate_features_target()
        X_train, X_valid, y_train, y_valid = train_test_split(
            X, 
            y, 
            test_size=load_config().get('test_size'), 
            random_state=load_config().get('random_state'), 
            stratify=y
        )
        return X_train, X_valid, y_train, y_valid