import pytest
from src.ingestion.loader import discover_spatial_files

def test_discover_spatial_files(tmp_path):
    input_directory = tmp_path / "input"
    input_directory.mkdir()

    # Create sample spatial files
    (input_directory / "roads.gpkg").touch()
    (input_directory / "buildings.shp").touch()
    (input_directory / "rivers.geojson").touch()

    # Create an unsupported file
    (input_directory / "notes.txt").touch()

    discovered_files = discover_spatial_files(input_directory)
    discovered_names = {
        file_path.name for file_path in discovered_files
    }

    assert len(discovered_files) == 3
    assert "roads.gpkg" in discovered_names
    assert "buildings.shp" in discovered_names
    assert "rivers.geojson" in discovered_names
    assert "notes.txt" not in discovered_names

def test_missing_input_directory_raises_error(tmp_path):
    missing_directory = tmp_path / "missing_input"

    with pytest.raises(FileNotFoundError):
        discover_spatial_files(missing_directory)

def test_input_path_is_not_a_directory(tmp_path):
    file_path = tmp_path / "not_a_directory.txt"
    file_path.touch()

    with pytest.raises(NotADirectoryError):
        discover_spatial_files(file_path)
def test_recursive_discovery(tmp_path):
    input_directory = tmp_path / "input"
    input_directory.mkdir()

    # Create a spatial file in the main input directory
    (input_directory / "roads.gpkg").touch()

    # Create a subdirectory
    transport_directory = input_directory / "transport"
    transport_directory.mkdir()

    # Create spatial files inside the subdirectory
    (transport_directory / "highways.gpkg").touch()
    (transport_directory / "bridges.geojson").touch()

    # Search recursively
    discovered_files = discover_spatial_files(
        input_directory,
        recursive=True
    )

    assert len(discovered_files) == 3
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