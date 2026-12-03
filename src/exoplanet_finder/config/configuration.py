from exoplanet_finder import *
from exoplanet_finder.logging import logger
from exoplanet_finder.utils.common import *
from exoplanet_finder.constant import *
from exoplanet_finder.entity.config_entity import DataIngestionConfig
from exoplanet_finder.entity.config_entity import DataValidationConfig
from exoplanet_finder.entity.config_entity import DataTransformationConfig
from exoplanet_finder.entity.config_entity import ModelTrainerConfig
import os

class ConfigurationManager:
    def __init__(
        self,
        config_filepath = CONFIG_FILE_PATH,     # Access to constants
        params_filepath = PARAMS_FILE_PATH):

        self.config = read_yaml(config_filepath) # read all config and params yaml files
        self.params = read_yaml(params_filepath)

        create_directories([self.config.artifacts_root])

    def get_data_ingestion_config(self) -> DataIngestionConfig:
        config = self.config.data_ingestion

        create_directories([config.root_dir])

        data_ingestion_config = DataIngestionConfig(
            root_dir = config.root_dir,
            source_url = config.source_URL,
            local_data_file = config.local_data_file,
        )

        return data_ingestion_config
    def get_data_validation_config(self) -> DataValidationConfig:
        config = self.config.data_validation

        create_directories([config.root_dir])

        data_validation_config = DataValidationConfig(
            root_dir = config.root_dir,
            status_file = config.status_file,
            data_file=config.data_file
        )

        return data_validation_config    
    def get_data_transformation_config(self) -> DataTransformationConfig:
    
            config = self.config.data_transformation
    
            create_directories(
                [config.root_dir]
            )
    
            data_transformation_config = (
                DataTransformationConfig(
                    root_dir=config.root_dir,
                    data_file=config.data_file
                )
            )
    
            return data_transformation_config
    def get_model_trainer_config(self) -> ModelTrainerConfig:
    
            config = self.config.model_trainer
    
            create_directories(
                [config.root_dir]
            )
    
            model_trainer_config = (
                ModelTrainerConfig(
                    root_dir=config.root_dir,
                    trained_model_path=config.trained_model_path
                    )
            )   
    
            return model_trainer_config