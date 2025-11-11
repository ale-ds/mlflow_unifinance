import sys
import os
import joblib
import structlog

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from utils.config import load_config

logger = structlog.get_logger()

def save_model(model) -> None:
    model_name = load_config().get('model_name')
    current_dir = os.path.dirname(os.path.abspath(__file__))
    relative_path = os.path.join('..', '..', 'data', 'processed', model_name)
    model_path = os.path.normpath(os.path.join(current_dir, relative_path))
    logger.info(f"Saving model to: {model_path}")  # Log para depuração
    joblib.dump(
        model, 
        model_path
    )