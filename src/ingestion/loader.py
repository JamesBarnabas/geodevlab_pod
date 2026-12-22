
from pathlib import Path
import geopandas as gpd
from src.common.logger import setup_logger
from src.config_loader import load_config

CONFIG_PATH = Path("config/config.yaml")
config = load_config(CONFIG_PATH)

logger = setup_logger(
    log_directory=config["logging"]["directory"],
    log_file_name=config["logging"]["filename"],
    log_level=config["logging"]["level"]
)


def load_spatial_data(file_path):

    file_path = Path(file_path)

    logger.info(f"Loading spatial dataset from: {file_path}")

    # Check whether the file exists
    if not file_path.exists():
        raise FileNotFoundError(
            f"Spatial dataset not found: {file_path}"
        )

    # Check supported file formats
    supported_formats = {
        extension.lower()
        for extension in config["input"]["supported_formats"]
    }

    if file_path.suffix.lower() not in supported_formats:
        raise ValueError(
            f"Unsupported file format: {file_path.suffix}. "
            f"Supported formats are: {supported_formats}"
        )

    # Read the spatial dataset using GeoPandas
    try:
        gdf = gpd.read_file(file_path)
        logger.info(f"Successfully loaded spatial dataset with {len(gdf)} records.")

    except Exception as error:
        logger.exception(
            f"Failed to read spatial dataset from {file_path}"
        )
        raise RuntimeError(
            f"Could not read spatial dataset: {file_path}"
        ) from error

    return gdf

def discover_spatial_files(input_directory=None, recursive=None):
    """
    Discover spatial files in the input directory based on configuration.
    """
    if recursive is not None and not isinstance(recursive, bool):
        raise TypeError("recursive must be True or False.")

    if input_directory is None:
        input_directory = config["input"]["directory"]

    input_directory = Path(input_directory)

    logger.info(
        f"Discovering spatial files in directory: {input_directory}"
    )

    # Check whether the input directory exists
    if not input_directory.exists():
        raise FileNotFoundError(
            f"Input directory not found: {input_directory}"
        )

    # Check whether the path is a directory
    if not input_directory.is_dir():
        raise NotADirectoryError(
            f"Input path is not a directory: {input_directory}"
        )

    # Retrieve supported file formats
    supported_formats = {
        extension.lower()
        for extension in config["input"]["supported_formats"]
    }

    # Retrieve recursive setting
    if recursive is None:
        recursive = config["input"]["recursive"]

    spatial_files = []

    # Choose the appropriate search method
    if recursive:
        files_to_check = input_directory.rglob("*")
    else:
        files_to_check = input_directory.iterdir()

    # Examine each item and collect supported spatial files
    for file_path in files_to_check:
        if file_path.is_file() and file_path.suffix.lower() in supported_formats:
            spatial_files.append(file_path)

    logger.info(
        f"Discovered {len(spatial_files)} supported spatial dataset(s)."
    )

    return spatial_files
def test_non_recursive_discovery(tmp_path):
    input_directory = tmp_path / "input"
    input_directory.mkdir()

    # Create a spatial file in the main directory
    (input_directory / "roads.gpkg").touch()

    # Create a subdirectory
    transport_directory = input_directory / "transport"
    transport_directory.mkdir()

    # Create a spatial file inside the subdirectory
    (transport_directory / "highways.gpkg").touch()

    # Search without recursion
    discovered_files = discover_spatial_files(
        input_directory,
        recursive=False
    )

    assert len(discovered_files) == 1
    assert discovered_files[0].name == "roads.gpkg"

def load_all_spatial_data(input_directory=None, recursive=None):
    """
    Discover and load all supported spatial datasets.
    """

    spatial_files = discover_spatial_files(
        input_directory=input_directory,
        recursive=recursive
    )
    if not spatial_files:
        logger.warning("No supported spatial datasets found.")

    loaded_datasets = {}
    failed_datasets = {}

    for file_path in spatial_files:
        try:
            dataset = load_spatial_data(file_path)
            loaded_datasets[file_path.name] = dataset

        except Exception as error:
            failed_datasets[file_path.name] = str(error)
            logger.exception(
                f"Failed to load {file_path.name}: {error}"
            )

    return {
 
    "total_discovered": len(spatial_files),
    "total_loaded": len(loaded_datasets),
    "total_failed": len(failed_datasets),
    "loaded": loaded_datasets,
    "failed": failed_datasets
}
    