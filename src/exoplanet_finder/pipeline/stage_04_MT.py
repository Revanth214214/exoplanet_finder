from exoplanet_finder.logging import logger
from exoplanet_finder.config.configuration import ConfigurationManager
from exoplanet_finder.components.model_trainer import ModelTrainer


class ModelTrainerPipeline:

    def __init__(self):
        pass

    def main(self):

        try:

            config = ConfigurationManager()

            model_trainer_config = (
                config.get_model_trainer_config()
            )

            model_trainer = ModelTrainer(
                config=model_trainer_config
            )

            model = (
                model_trainer.build_model()
            )

            model_trainer.save_model(
                model
            )

        except Exception as e:

            raise e