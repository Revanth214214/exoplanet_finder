from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class DataIngestionConfig:
    root_dir:Path
    source_url: str
    local_data_file:Path

@dataclass(frozen=True)
class DataValidationConfig:
    root_dir: Path
    status_file: str
    data_file: Path

@dataclass(frozen=True)
class DataTransformationConfig:
    root_dir: Path
    data_file: Path

@dataclass(frozen=True)
class ModelTrainerConfig:
    root_dir: Path
    trained_model_path: Path