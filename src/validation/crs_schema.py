
"""CRS and Schema Validation.

Checks coordinate reference systems and attribute schemas
without modifying the original GeoDataFrame.
"""

import geopandas as gpd
from pyproj import CRS


def validate_crs(gdf: gpd.GeoDataFrame, expected_crs=None) -> dict:
    """Check whether a dataset has a CRS and optionally compare it
    with an expected CRS.
    """
    try:
        actual_crs = gdf.crs
        issues = []

        if actual_crs is None:
            issues.append("Dataset has no defined CRS.")

        elif expected_crs is not None:
            if CRS.from_user_input(actual_crs) != CRS.from_user_input(expected_crs):
                issues.append("Dataset CRS does not match the expected CRS.")

        return {
            "module": "crs_validation",
            "status": "WARNING" if issues else "PASSED",
            "total_features": len(gdf),
            "issues_found": len(issues),
            "details": {
                "actual_crs": str(actual_crs) if actual_crs else None,
                "expected_crs": str(expected_crs) if expected_crs is not None else None,
                "issues": issues
            }
        }

    except Exception as error:
        return {
            "module": "crs_validation",
            "status": "FAILED",
            "total_features": len(gdf),
            "issues_found": 1,
            "details": {"error": str(error)}
        }


def validate_schema(gdf: gpd.GeoDataFrame, required_fields=None) -> dict:
    """Report available attribute fields and their data types.
    Optionally check whether specified required fields exist.
    """
    try:
        attribute_fields = [
            field for field in gdf.columns
            if field != gdf.geometry.name
        ]

        field_types = {
            field: str(gdf[field].dtype)
            for field in attribute_fields
        }

        missing_fields = []

        if required_fields is not None:
            missing_fields = [
                field for field in required_fields
                if field not in attribute_fields
            ]

        return {
            "module": "schema_validation",
            "status": "WARNING" if missing_fields else "PASSED",
            "total_features": len(gdf),
            "issues_found": len(missing_fields),
            "details": {
                "available_fields": attribute_fields,
                "field_types": field_types,
                "required_fields": required_fields,
                "missing_fields": missing_fields
            }
        }

    except Exception as error:
        return {
            "module": "schema_validation",
            "status": "FAILED",
            "total_features": len(gdf),
            "issues_found": 1,
            "details": {"error": str(error)}
        }
