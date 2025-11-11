import os
import sys
import structlog
import pandas as pd

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
import pandera.pandas as pa
from collections import Counter
from data.load import DataLoad
from utils.config import load_config

logger = structlog.get_logger()

class DataValidator:

    def __init__(self) -> None:
        self.columns_to_use = load_config().get('columns_to_use')
        logger.info(f"Columns to use for validation: {self.columns_to_use}")  # Log para depuração

    def check_shape_data(self, df: pd.DataFrame) -> bool:
        if Counter(df.columns) == Counter(self.columns_to_use):
            logger.info("Data shape is as expected.")
            return True
        else:
            logger.error("Data shape is NOT as expected.")
            return False

    def check_columns(self, df: pd.DataFrame) -> bool:
        schema = pa.DataFrameSchema({
            "target": 
            pa.Column(
                int,
                checks=[
                    pa.Check.isin([0, 1]),
                    pa.Check(lambda x: x >= 0)
                ],
                coerce=True
            ),
            "TaxaDeUtilizacaoDeLinhasNaoGarantidas": pa.Column(float, nullable=True),
            "Idade": pa.Column(int, nullable=True),
            "NumeroDeVezes30-59DiasAtrasoNaoPior": pa.Column(int, nullable=True),
            "TaxaDeEndividamento": pa.Column(float, nullable=True),
            "RendaMensal": pa.Column(float, nullable=True),
            "NumeroDeLinhasDeCreditoEEmprestimosAbertos": pa.Column(int, nullable=True),
            "NumeroDeVezes90DiasAtraso": pa.Column(int, nullable=True),
            "NumeroDeEmprestimosOuLinhasImobiliarias": pa.Column(int, nullable=True),
            "NumeroDeVezes60-89DiasAtrasoNaoPior": pa.Column(int, nullable=True),
            "NumeroDeDependentes": pa.Column(float, nullable=True)
        })

        try:
            logger.info("Validating data columns...")
            schema.validate(df)
            return True
        except Exception as e:
            logger.error(f"Data columns check failed: {e}")
            return False
        
    def run(self, df: pd.DataFrame) -> bool:
        shape_check = self.check_shape_data(df)
        columns_check = self.check_columns(df)
        validation_passed = shape_check and columns_check
        if validation_passed:
            logger.info("All data validation checks passed.")
        else:
            logger.error("Data validation checks failed.")
        return validation_passed