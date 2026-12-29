import geopandas as gpd
from shapely.geometry import Point

import src.pipeline as pipeline


def sample_data():
    return gpd.GeoDataFrame(
        {"name": ["A", "B"]},
        geometry=[Point(3, 4), Point(5, 6)],
        crs="EPSG:4326"
    )


def mock_validation_result(module):
    return {
        "module": module,
        "status": "PASSED",
        "total_features": 2,
        "issues_found": 0,
        "details": {}
    }


def test_pipeline_runs_all_validation_modules(monkeypatch):
    gdf = sample_data()

    monkeypatch.setattr(
        pipeline,
        "load_all_spatial_data",
        lambda **kwargs: {
            "total_discovered": 1,
            "total_loaded": 1,
            "total_failed": 0,
            "loaded": {"sample.gpkg": gdf},
            "failed": {}
        }
    )

    monkeypatch.setattr(
        pipeline, "validate_crs",
        lambda *args, **kwargs: mock_validation_result("crs")
    )
    monkeypatch.setattr(
        pipeline, "validate_schema",
        lambda *args, **kwargs: mock_validation_result("schema")
    )
    monkeypatch.setattr(
        pipeline, "validate_attributes",
        lambda *args, **kwargs: mock_validation_result("attributes")
    )
    monkeypatch.setattr(
        pipeline, "detect_duplicates",
        lambda *args, **kwargs: mock_validation_result("duplicates")
    )
    monkeypatch.setattr(
        pipeline, "validate_geometries",
        lambda *args, **kwargs: mock_validation_result("geometry")
    )

    result = pipeline.run_quality_checks()

    assert result["status"] == "PASSED"
    assert result["total_datasets_loaded"] == 1
    assert result["total_features"] == 2
    assert result["issues_found"] == 0

    checks = result["datasets"]["sample.gpkg"]["validation_results"]

    assert set(checks.keys()) == {
        "crs", "schema", "attributes", "duplicates", "geometry"
    }


def test_pipeline_reports_validation_issues(monkeypatch):
    gdf = sample_data()

    monkeypatch.setattr(
        pipeline,
        "load_all_spatial_data",
        lambda **kwargs: {
            "total_discovered": 1,
            "total_loaded": 1,
            "total_failed": 0,
            "loaded": {"sample.gpkg": gdf},
            "failed": {}
        }
    )

    monkeypatch.setattr(
        pipeline, "validate_crs",
        lambda *args, **kwargs: {
            **mock_validation_result("crs"),
            "status": "WARNING",
            "issues_found": 1
        }
    )

    for name in (
        "validate_schema",
        "validate_attributes",
        "detect_duplicates",
        "validate_geometries"
    ):
        monkeypatch.setattr(
            pipeline,
            name,
            lambda *args, **kwargs: mock_validation_result(name)
        )

    result = pipeline.run_quality_checks()

    assert result["status"] == "WARNING"
    assert result["issues_found"] == 1


def test_pipeline_handles_failed_dataset_loading(monkeypatch):
    monkeypatch.setattr(
        pipeline,
        "load_all_spatial_data",
        lambda **kwargs: {
            "total_discovered": 1,
            "total_loaded": 0,
            "total_failed": 1,
            "loaded": {},
            "failed": {"broken.gpkg": "Unable to read file"}
        }
    )

    result = pipeline.run_quality_checks()

    assert result["status"] == "FAILED"
    assert result["total_datasets_failed"] == 1
    assert "broken.gpkg" in result["failed_datasets"]