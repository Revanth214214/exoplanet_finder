from exoplanet_finder.logging import logger
from exoplanet_finder.config.configuration import ConfigurationManager
from exoplanet_finder.components.data_transformation import DataTransformation


class DataTransformationTrainingPipeline:

    def __init__(self):
        pass

    def main(self):

        try:

            config = ConfigurationManager()

            data_transformation_config = (
                config.get_data_transformation_config()
            )

            data_transformation = DataTransformation(
                config=data_transformation_config
            )

            df = data_transformation.load_data()

            logger.info(
                f"Data Loaded Successfully: {df.shape}"
            )

            row = df.iloc[0]

            lc = data_transformation.load_lc(
                row["kepid"]
            )

            glob, loc, depth = (
                data_transformation.make_views(
                    lc,
                    row["tce_period"],
                    row["tce_time0bk"],
                    row["tce_duration"]
                )
            )

            logger.info(
                f"Global View Shape: {glob.shape}"
            )

            logger.info(
                f"Local View Shape: {loc.shape}"
            )

            logger.info(
                f"Depth: {depth}"
            )

        except Exception as e:

            raise e