import geopandas as gpd
import pytest
from shapely.geometry import Point
from src.ingestion.loader import (
    load_spatial_data,
    load_all_spatial_data
)

def test_load_spatial_data (tmp_path):
    # Creatw a temporary GeoPackage file

    dataset_path = tmp_path/"sample.gpkg"

    #create a small spatial dataset with a point
    sample_data = gpd.GeoDataFrame(
        {"name": ["test location"]},
        geometry = [Point (7.5, 9.0)],
        crs = "EPSG:4326"
    )
    # save the sample dataset
    sample_data.to_file(dataset_path, driver="GPKG")

    #Load the dataset using our loader function
    loaded_data = load_spatial_data(dataset_path)

    #check that the dataset loaded correctly
    assert len(loaded_data) == 1
    assert loaded_data.iloc[0]["name"] == "test location"
    assert loaded_data.crs.to_epsg() == 4326

def test_missing_file_raises_error(tmp_path):
    missing_file = tmp_path/"missing_file.gpkg"
    with pytest.raises(FileNotFoundError):
        load_spatial_data(missing_file)

def test_unsupported_file_format_raises_error(tmp_path):
    unsupported_file = tmp_path/"unsupported_file.txt"
    unsupported_file.touch()
    with pytest.raises(ValueError):
        load_spatial_data(unsupported_file)

def test_unreadable_file_raises_error(tmp_path):
    invalid_file = tmp_path/"invalid_file.gpkg"

    #create an empty file to simulate an unreadable dataset
    invalid_file.write_text("This is not a valid spatial dataset")
    with pytest.raises(RuntimeError, match="Could not read spatial dataset"):
        load_spatial_data(invalid_file)

def test_load_all_spatial_data(tmp_path):

    # Create a temporary input directory
    input_directory = tmp_path / "input"
    input_directory.mkdir()

    # Create a valid spatial dataset
    valid_file = input_directory / "roads.gpkg"

    sample_data = gpd.GeoDataFrame(
        {"name": ["test road"]},
        geometry=[Point(7.5, 9.0)],
        crs="EPSG:4326"
    )

    sample_data.to_file(valid_file, driver="GPKG")

    # Create an invalid spatial dataset
    invalid_file = input_directory / "buildings.gpkg"
    invalid_file.write_text(
        "This is not a valid spatial dataset",
        encoding="utf-8"
    )

    # Run the batch loader
    results = load_all_spatial_data(
        input_directory=input_directory,
        recursive=False
    )

    # Check the successful dataset
    assert "roads.gpkg" in results["loaded"]
    assert len(results["loaded"]["roads.gpkg"]) == 1

    # Check the failed dataset
    assert "buildings.gpkg" in results["failed"]
        # Check the processing summary
    assert results["total_discovered"] == 2
    assert results["total_loaded"] == 1
    assert results["total_failed"] == 1
def test_load_all_spatial_data_with_empty_directory(tmp_path):

    # Create an empty input directory
    input_directory = tmp_path / "empty_input"
    input_directory.mkdir()

    # Run the batch loader
    results = load_all_spatial_data(
        input_directory=input_directory,
        recursive=False
    )

    # Confirm that no datasets were loaded or failed
    assert results["loaded"] == {}
    assert results["failed"] == {}
        # Check the processing summary
    assert results["total_discovered"] == 0
    assert results["total_loaded"] == 0
    assert results["total_failed"] == 0
def test_empty_directory_logs_warning(tmp_path, caplog):

    input_directory = tmp_path / "empty_input"
    input_directory.mkdir()

    with caplog.at_level("WARNING"):
        load_all_spatial_data(
            input_directory=input_directory,
            recursive=False
        )

    assert "No supported spatial datasets found." in caplog.text