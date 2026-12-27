
"""
Geometry Validation and Area of Interest (AOI Analysis)

This module identifies geometry-related issues in spatial datasets
and optionally evaluates their spatial relationship with an AOI.

It reports issues without modifying or deleting the original data.
"""

import geopandas as gpd


def analyze_aoi(
    gdf: gpd.GeoDataFrame,
    aoi: gpd.GeoDataFrame
) -> dict:
    """
    Analyse the spatial relationship between dataset features
    and a supplied Area of Interest (AOI).
    """

    if gdf.crs is None or aoi.crs is None:
        return {
            "module": "aoi_analysis",
            "status": "FAILED",
            "total_features": len(gdf),
            "issues_found": 0,
            "details": {
                "error": "Both dataset and AOI must have a defined CRS"
            }
        }

    if gdf.crs != aoi.crs:
        aoi = aoi.to_crs(gdf.crs)

    aoi_geometry = aoi.geometry.dropna()

    if aoi_geometry.empty or aoi_geometry.is_empty.all():
        return {
            "module": "aoi_analysis",
            "status": "FAILED",
            "total_features": len(gdf),
            "issues_found": 0,
            "details": {
                "error": "AOI contains no usable geometry"
            }
        }

    invalid_aoi = ~aoi_geometry.is_valid

    if invalid_aoi.any():
        return {
            "module": "aoi_analysis",
            "status": "FAILED",
            "total_features": len(gdf),
            "issues_found": 0,
            "details": {
                "error": "AOI contains invalid geometry"
            }
        }

    allowed_types = ["Polygon", "MultiPolygon"]

    if not aoi_geometry.geom_type.isin(allowed_types).all():
        return {
            "module": "aoi_analysis",
            "status": "FAILED",
            "total_features": len(gdf),
            "issues_found": 0,
            "details": {
                "error": "AOI must contain Polygon or MultiPolygon geometries"
            }
        }

    aoi_boundary = aoi_geometry.union_all()

    geometry = gdf.geometry

    usable = (
        ~geometry.is_empty
        & ~geometry.isna()
        & geometry.is_valid
    )

    usable_geometry = geometry[usable]

    within_aoi = usable_geometry.within(aoi_boundary)
    intersecting_aoi = (
        usable_geometry.intersects(aoi_boundary) & ~within_aoi
    )
    outside_aoi = ~usable_geometry.intersects(aoi_boundary)

    within_count = int(within_aoi.sum())
    intersecting_count = int(intersecting_aoi.sum())
    outside_count = int(outside_aoi.sum())

    total_analyzed = len(usable_geometry)

    within_indices = usable_geometry.index[within_aoi].tolist()
    intersecting_indices = usable_geometry.index[intersecting_aoi].tolist()
    outside_indices = usable_geometry.index[outside_aoi].tolist()

    excluded_count = len(gdf) - total_analyzed

    status = "WARNING" if excluded_count > 0 else "PASSED"

    return {
        "module": "aoi_analysis",
        "status": status,
        "total_features": len(gdf),
        "issues_found": excluded_count,
        "details": {
            "within_aoi": {
                "count": within_count,
                "feature_indices": within_indices
            },
            "intersecting_aoi": {
                "count": intersecting_count,
                "feature_indices": intersecting_indices
            },
            "outside_aoi": {
                "count": outside_count,
                "feature_indices": outside_indices
            },
            "excluded_features": {
                "count": excluded_count
            }
        }
    }


def validate_geometries(
    gdf: gpd.GeoDataFrame,
    aoi: gpd.GeoDataFrame = None
) -> dict:
    """
    Check a GeoDataFrame for missing, empty and invalid geometries.

    Optionally analyse the spatial relationship between the dataset
    and a supplied Area of Interest (AOI).
    """

    try:
        geometry = gdf.geometry

    except (AttributeError, ValueError):
        return {
            "module": "geometry_validation",
            "status": "FAILED",
            "total_features": len(gdf),
            "issues_found": 0,
            "details": {
                "error": "Geometry column is missing or unavailable"
            }
        }

    missing = geometry.isna()
    empty = geometry.is_empty
    invalid = (
        ~geometry.isna()
        & ~geometry.is_empty
        & ~geometry.is_valid
    )

    issues_found = int(
        missing.sum() + empty.sum() + invalid.sum()
    )

    invalid_indices = gdf.index[invalid].tolist()
    missing_indices = gdf.index[missing].tolist()
    empty_indices = gdf.index[empty].tolist()

    geometry_types = (
        geometry.dropna().geom_type.value_counts().to_dict()
    )

    if issues_found == 0:
        status = "PASSED"
    else:
        status = "WARNING"

    result = {
        "module": "geometry_validation",
        "status": status,
        "total_features": len(gdf),
        "issues_found": issues_found,
        "details": {
            "missing_geometries": {
                "count": int(missing.sum()),
                "feature_indices": missing_indices
            },
            "empty_geometries": {
                "count": int(empty.sum()),
                "feature_indices": empty_indices
            },
            "invalid_geometries": {
                "count": int(invalid.sum()),
                "feature_indices": invalid_indices
            },
            "geometry_types": geometry_types
        }
    }

    if aoi is not None and result["status"] != "FAILED":
        result["details"]["aoi_analysis"] = analyze_aoi(gdf, aoi)

    return result
