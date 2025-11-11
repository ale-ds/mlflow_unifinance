
import os
import sys
import pandas as pd

import structlog

from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_val_score

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

logger = structlog.get_logger()

class Evaluation:
    
    def __init__(self, model, x, y, n_splits=5, random_state=42) -> None:
        self.model = model
        self.x = x
        self.y = y
        self.n_splits = n_splits
        self.random_state = random_state
        
    
    def cross_evaluate(self):
        skf = StratifiedKFold(
            n_splits=self.n_splits, 
            shuffle=True, 
            random_state=self.random_state
        )
        logger.info(f"Starting cross-validation with {self.n_splits} splits.")
        
        scores = cross_val_score(
            self.model, 
            self.x, 
            self.y, 
            cv=skf, 
            scoring='roc_auc'
        )
        logger.info(f"Cross-validation scores: {scores}")
        return scores
        
        
    def roc_auc_score(self, model, x: pd.DataFrame, y: pd.Series):
        logger.info("Calculating ROC AUC score...")
        y_probs = model.predict_proba(x)[:, 1]
        score = roc_auc_score(y, y_probs)
        logger.info(f"ROC AUC score: {score}")
        return score
    
    @staticmethod
    def evaluate_predictions(y_true: pd.Series, y_probs: pd.Series):
        logger.info("Evaluating predictions with ROC AUC score...")
        score = roc_auc_score(y_true, y_probs)
        logger.info(f"ROC AUC score for predictions: {score}")
        return score