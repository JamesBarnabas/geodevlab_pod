
"""Integration pipeline for the Spatial Data QA Tool.

Loads spatial datasets and runs all validation modules.
Original datasets are never modified.
"""

from pathlib import Path

import geopandas as gpd

from src.config_loader import load_config
from src.ingestion.loader import load_all_spatial_data
from src.validation.crs_schema import validate_crs, validate_schema
from src.validation.attributes import validate_attributes, detect_duplicates
from src.validation.geometry_aoi import validate_geometries


def run_quality_checks(
    input_directory=None,
    recursive=None,
    expected_crs=None,
    required_fields=None,
    duplicate_fields=None,
    aoi=None
):
    """Load datasets and execute all validation modules.

    Validation settings can be supplied directly or read from config.yaml.
    """

    config = load_config(Path("config/config.yaml"))
    validation_config = config.get("validation", {})

    # Use configuration values when arguments are not supplied.
    if expected_crs is None:
        expected_crs = validation_config.get("expected_crs")

    if required_fields is None:
        required_fields = validation_config.get("required_fields")

    if duplicate_fields is None:
        duplicate_fields = validation_config.get("duplicate_fields")

    # Load an AOI only when one is configured and not supplied directly.
    aoi_path = validation_config.get("aoi_path")

    if aoi is None and aoi_path:
        aoi_file = Path(aoi_path)

        if not aoi_file.exists():
            raise FileNotFoundError(
                f"AOI file not found: {aoi_file}"
            )

        aoi = gpd.read_file(aoi_file)

    ingestion = load_all_spatial_data(
        input_directory=input_directory,
        recursive=recursive
    )

    dataset_results = {}

    total_features = 0
    total_issues = 0

    for filename, gdf in ingestion["loaded"].items():

        total_features += len(gdf)

        results = {
            "crs": validate_crs(
                gdf,
                expected_crs=expected_crs
            ),
            "schema": validate_schema(
                gdf,
                required_fields=required_fields
            ),
            "attributes": validate_attributes(
                gdf,
                required_fields=required_fields
            ),
            "duplicates": detect_duplicates(
                gdf,
                fields=duplicate_fields
            ),
            "geometry": validate_geometries(
                gdf,
                aoi=aoi
            )
        }

        dataset_issues = sum(
            result["issues_found"]
            for result in results.values()
        )

        dataset_statuses = [
            result["status"]
            for result in results.values()
        ]

        if "FAILED" in dataset_statuses:
            dataset_status = "FAILED"
        elif "WARNING" in dataset_statuses:
            dataset_status = "WARNING"
        else:
            dataset_status = "PASSED"

        dataset_results[filename] = {
            "status": dataset_status,
            "total_features": len(gdf),
            "issues_found": dataset_issues,
            "validation_results": results
        }

        total_issues += dataset_issues

    all_statuses = [
        dataset["status"]
        for dataset in dataset_results.values()
    ]

    if ingestion["total_failed"] > 0 or "FAILED" in all_statuses:
        overall_status = "FAILED"
    elif "WARNING" in all_statuses:
        overall_status = "WARNING"
    else:
        overall_status = "PASSED"

    return {
        "module": "integrated_quality_assurance",
        "status": overall_status,
        "total_datasets_discovered": ingestion["total_discovered"],
        "total_datasets_loaded": ingestion["total_loaded"],
        "total_datasets_failed": ingestion["total_failed"],
        "total_features": total_features,
        "issues_found": total_issues,
        "failed_datasets": ingestion["failed"],
        "datasets": dataset_results
    }
