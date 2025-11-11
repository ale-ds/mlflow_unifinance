import os
import sys
import structlog
import pandas as pd

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from utils.config import load_config

class DataLoad:
    """
    A class used to load data from config files.    
    Attributes:
        None
    """
    
    def __init__(self) -> None:
        pass

    def load_data(self, key: str) -> pd.DataFrame:
        """
        Load data from a config file using a key.

        Parameters:
            key (str): The key to use in the config file to find the dataset path.

        Returns:
            pd.DataFrame: The loaded data.

        Raises:
            ValueError: If no path is found for the given key.
            FileNotFoundError: If the file at the path is not found.
            Exception: If any other error occurs while loading the data.
        """
        logger = structlog.get_logger()
        try:
            config = load_config()
            dataset_file = config.get(key)
            logger.info(f"Loading data from file: {dataset_file} for key: {key} from config file")
            if not dataset_file:
                raise ValueError(f"No path found for key: {key}")
            data = pd.read_csv(f'{dataset_file}')
            return data[load_config().get('columns_to_use')]
        except ValueError as e:
            logger.error(f"ValueError: {e}")
        except FileNotFoundError as e:
            logger.error(f"File not found: {dataset_file}. Error: {e}")
        except Exception as e:
            logger.error(f"Error loading data: {e}")
        
        return pd.DataFrame()