
import geopandas as gpd
from shapely.geometry import Point

from src.validation.crs_schema import validate_crs, validate_schema


def sample_data():
    return gpd.GeoDataFrame(
        {
            "name": ["A", "B"],
            "population": [100, 200]
        },
        geometry=[Point(7.5, 6.5), Point(7.6, 6.6)],
        crs="EPSG:4326"
    )


def test_valid_crs():
    result = validate_crs(sample_data())
    assert result["status"] == "PASSED"


def test_missing_crs():
    gdf = sample_data()
    gdf = gdf.set_crs(None, allow_override=True)

    result = validate_crs(gdf)
    assert result["status"] == "WARNING"
    assert result["issues_found"] == 1


def test_matching_expected_crs():
    result = validate_crs(sample_data(), expected_crs="EPSG:4326")
    assert result["status"] == "PASSED"


def test_mismatching_expected_crs():
    result = validate_crs(sample_data(), expected_crs="EPSG:32632")
    assert result["status"] == "WARNING"


def test_schema_without_required_fields():
    result = validate_schema(sample_data())
    assert result["status"] == "PASSED"
    assert "name" in result["details"]["available_fields"]


def test_schema_with_existing_required_fields():
    result = validate_schema(
        sample_data(),
        required_fields=["name", "population"]
    )
    assert result["status"] == "PASSED"


def test_schema_with_missing_required_fields():
    result = validate_schema(
        sample_data(),
        required_fields=["name", "address"]
    )
    assert result["status"] == "WARNING"
    assert result["details"]["missing_fields"] == ["address"]


def test_original_data_is_not_modified():
    gdf = sample_data()
    original_crs = gdf.crs
    original_columns = list(gdf.columns)

    validate_crs(gdf, expected_crs="EPSG:32632")
    validate_schema(gdf, required_fields=["address"])

    assert gdf.crs == original_crs
    assert list(gdf.columns) == original_columns
