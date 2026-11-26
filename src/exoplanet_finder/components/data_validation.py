import os
import pandas as pd
from exoplanet_finder.logging import logger
from exoplanet_finder.utils.common import *
from exoplanet_finder.entity.config_entity import DataValidationConfig


class DataValidation:

    def __init__(self, config: DataValidationConfig):
        self.config = config


    def validate_all_columns(self):

        validation_status = True

        try:

            df = pd.read_csv(
                self.config.data_file,
                comment="#"
            )

            required_columns = [
                "kepid",
                "tce_period",
                "tce_time0bk",
                "tce_duration",
                "av_training_set"
            ]

            # Check columns
            for col in required_columns:

                if col not in df.columns:
                    validation_status = False
                    logger.info(f"Missing column: {col}")

            # Check nulls
            if df[required_columns].isnull().sum().sum() > 0:
                validation_status = False

            # Check labels
            valid_labels = [
                "PC",
                "AFP",
                "NTP",
                "UNK"
            ]

            if not set(
                df["av_training_set"]
                .dropna()
                .unique()
            ).issubset(valid_labels):

                validation_status = False

            # Check period
            if (df["tce_period"] <= 0).any():
                validation_status = False

            # Check duration
            if (df["tce_duration"] <= 0).any():
                validation_status = False

            with open(
                self.config.status_file,
                "w"
            ) as f:

                f.write(
                    f"Validation status: {validation_status}"
                )

        except Exception as e:
            raise e