
"""Attribute Validation and Duplicate Detection.

Identifies missing or blank attribute values and duplicate records
without modifying the original GeoDataFrame.
"""


def validate_attributes(gdf, required_fields=None):
    """Identify null and blank values in attribute fields.

    Required fields are checked only when supplied.
    """
    try:
        attribute_fields = [
            field for field in gdf.columns
            if field != gdf.geometry.name
        ]

        null_counts = {}
        blank_counts = {}

        for field in attribute_fields:
            null_count = int(gdf[field].isna().sum())

            blank_count = int(
                gdf[field].map(
                    lambda value: isinstance(value, str) and value.strip() == ""
                 ).sum()
        )

            if null_count:
                null_counts[field] = null_count

            if blank_count:
                blank_counts[field] = blank_count

        missing_fields = []

        if required_fields is not None:
            missing_fields = [
                field for field in required_fields
                if field not in attribute_fields
            ]

        issues_found = (
            sum(null_counts.values())
            + sum(blank_counts.values())
            + len(missing_fields)
        )

        return {
            "module": "attribute_validation",
            "status": "WARNING" if issues_found else "PASSED",
            "total_features": len(gdf),
            "issues_found": issues_found,
            "details": {
                "null_counts": null_counts,
                "blank_counts": blank_counts,
                "missing_required_fields": missing_fields
            }
        }

    except Exception as error:
        return {
            "module": "attribute_validation",
            "status": "FAILED",
            "total_features": len(gdf),
            "issues_found": 1,
            "details": {"error": str(error)}
        }


def detect_duplicates(gdf, fields=None):
    """Identify exact duplicate records or duplicates based on selected fields.

    The original records are never deleted or modified.
    """
    try:
        if fields is not None:
            missing_fields = [
                field for field in fields
                if field not in gdf.columns
            ]

            if missing_fields:
                return {
                    "module": "duplicate_detection",
                    "status": "FAILED",
                    "total_features": len(gdf),
                    "issues_found": 1,
                    "details": {
                        "error": "Selected duplicate-check fields do not exist.",
                        "missing_fields": missing_fields
                    }
                }

            duplicate_mask = gdf.duplicated(subset=fields, keep=False)
        else:
            duplicate_mask = gdf.duplicated(keep=False)

        duplicate_indices = [
            int(index) if isinstance(index, int) else str(index)
            for index in gdf.index[duplicate_mask]
        ]

        duplicate_count = int(duplicate_mask.sum())

        return {
            "module": "duplicate_detection",
            "status": "WARNING" if duplicate_count else "PASSED",
            "total_features": len(gdf),
            "issues_found": duplicate_count,
            "details": {
                "checked_fields": fields if fields is not None else "all attributes",
                "duplicate_indices": duplicate_indices,
                "duplicate_count": duplicate_count
            }
        }

    except Exception as error:
        return {
            "module": "duplicate_detection",
            "status": "FAILED",
            "total_features": len(gdf),
            "issues_found": 1,
            "details": {"error": str(error)}
        }
