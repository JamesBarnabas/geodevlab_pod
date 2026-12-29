
import geopandas as gpd
from shapely.geometry import Point

from src.validation.attributes import validate_attributes, detect_duplicates


def sample_data():
    return gpd.GeoDataFrame(
        {
            "property_id": ["P001", "P002", "P002", "P004"],
            "owner": ["James", None, "   ", "Mary"],
            "value": [100, 200, 200, 400]
        },
        geometry=[
            Point(7.5, 6.5),
            Point(7.6, 6.6),
            Point(7.6, 6.6),
            Point(7.8, 6.8)
        ],
        crs="EPSG:4326"
    )


def test_attribute_validation_detects_null_values():
    result = validate_attributes(sample_data())
    assert result["status"] == "WARNING"
    assert result["details"]["null_counts"]["owner"] == 1


def test_attribute_validation_detects_blank_values():
    result = validate_attributes(sample_data())
    assert result["details"]["blank_counts"]["owner"] == 1


def test_attribute_validation_checks_required_fields():
    result = validate_attributes(
        sample_data(),
        required_fields=["property_id", "address"]
    )
    assert result["status"] == "WARNING"
    assert result["details"]["missing_required_fields"] == ["address"]


def test_attribute_validation_passes_clean_data():
    gdf = sample_data().iloc[[0, 3]].copy()
    result = validate_attributes(gdf)
    assert result["status"] == "PASSED"


def test_detect_duplicates_by_selected_field():
    result = detect_duplicates(sample_data(), fields=["property_id"])
    assert result["status"] == "WARNING"
    assert result["details"]["duplicate_count"] == 2


def test_detect_exact_duplicates():
    gdf = sample_data()
    gdf = gdf.iloc[[0, 0, 3]].copy()

    result = detect_duplicates(gdf)
    assert result["status"] == "WARNING"
    assert result["details"]["duplicate_count"] == 2


def test_no_duplicates_found():
    gdf = sample_data().iloc[[0, 1, 3]].copy()
    result = detect_duplicates(gdf, fields=["property_id"])
    assert result["status"] == "PASSED"


def test_missing_duplicate_check_field():
    result = detect_duplicates(sample_data(), fields=["unknown_field"])
    assert result["status"] == "FAILED"


def test_original_data_is_not_modified():
    gdf = sample_data()
    original_length = len(gdf)
    original_columns = list(gdf.columns)

    validate_attributes(gdf, required_fields=["address"])
    detect_duplicates(gdf, fields=["property_id"])

    assert len(gdf) == original_length
    assert list(gdf.columns) == original_columns
