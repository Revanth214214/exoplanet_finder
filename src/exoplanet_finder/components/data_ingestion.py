import os
from pathlib import Path
import urllib.request
from exoplanet_finder.utils.common import *
from exoplanet_finder.logging import logger
from exoplanet_finder.entity.config_entity import DataIngestionConfig


class DataIngestion:

    def __init__(self, config):
        self.config = config

    def download_files(self):
        """
        Downloads the DR24 TCE dataset from Hugging Face
        and stores it in the artifacts directory.
        """

        if not os.path.exists(self.config.local_data_file):

            try:

                logger.info(
                    f"Downloading dataset from {self.config.source_url}"
                )

                filename, headers = urllib.request.urlretrieve(
                    self.config.source_url,
                    self.config.local_data_file
                )

                logger.info(
                    f"Downloaded file size: "
                    f"{get_size(Path(self.config.local_data_file))}"
                )

            except Exception as e:
                raise e

        else:

            logger.info(
                f"File already exists with size: "
                f"{get_size(Path(self.config.local_data_file))}"
            )