import geopandas as gpd
from shapely.geometry import Point, Polygon
from src.validation.geometry_aoi import validate_geometries, analyze_aoi
def test_valid_geometries():
    gdf = gpd.GeoDataFrame (
        {"id": [1,2]},
        geometry=[
            Point(3,4),
            Point(5,6)
        ]
    )
    result = validate_geometries(gdf)
    assert result["status"] == "PASSED"
    assert result["total_features"] == 2
    assert result["issues_found"] == 0

def test_missing_geometries():
    gdf = gpd.GeoDataFrame(
        {"id": [1, 2]},
        geometry=[Point(3, 4), None]
    )
    result = validate_geometries(gdf)
    assert result["status"] == "WARNING"
    assert result["total_features"] == 2
    assert result["issues_found"] == 1
    assert result["details"]["missing_geometries"]["count"] == 1

def test_empty_geometries():
    gdf = gpd.GeoDataFrame(
        {"id": [1,2]},
        geometry = [Point(3,4), Point()]
    )
    result = validate_geometries(gdf)
    assert result["status"] == "WARNING"
    assert result["total_features"] == 2
    assert result["issues_found"] == 1
    assert result["details"]["empty_geometries"]["count"] == 1
    print("Empty mask:", gdf.geometry.is_empty.tolist())
    print("Feature indices:", gdf.index.tolist())
    print("Reported indices:", result["details"]["empty_geometries"]["feature_indices"])
    assert result["details"]["empty_geometries"]["feature_indices"] == [1]
    

def test_invalid_geometries():
    invalid_polygon = Polygon([
        (0,0),
        (2, 2),
        (0, 2),
        (2, 0),
        (0, 0)
    ])
    assert invalid_polygon.is_valid is False
    gdf = gpd.GeoDataFrame(
    {"id": [1]},
    geometry=[invalid_polygon]
)
    result = validate_geometries(gdf)
    assert result["status"] == "WARNING"
    assert result["total_features"] == 1
    assert result["issues_found"] == 1
    assert result["details"]["invalid_geometries"]["count"] == 1
    assert result["details"]["invalid_geometries"]["feature_indices"] == [0]



def test_missing_geometry_column():
    gdf = gpd.GeoDataFrame({
        "id": [1, 2],
        "name": ["James", "Mary"]
    })
    result = validate_geometries(gdf)
    assert result["status"] == "FAILED"
    assert result["total_features"] == 2
    assert result["issues_found"] == 0
    assert "error" in result["details"]

def test_empty_dataset():
    gdf = gpd.GeoDataFrame(
        {"id": []},
        geometry=[],
        crs="EPSG:4326"
    )
    result = validate_geometries(gdf)
    assert result["status"] == "PASSED"
    assert result["total_features"] == 0
    assert result["issues_found"] == 0
def test_aoi_classification():
    aoi = gpd.GeoDataFrame(
        geometry=[
            Polygon([
                (0, 0),
                (10, 0),
                (10, 10),
                (0, 10),
                (0, 0)
            ])
        ],
        crs="EPSG:4326"
    )

    gdf = gpd.GeoDataFrame(
        geometry=[
            Point(5, 5),
            Point(10, 5),
            Point(15, 15)
        ],
        crs="EPSG:4326"
    )

    result = validate_geometries(gdf, aoi)

    assert result["status"] == "PASSED"
    assert result["total_features"] == 3
    assert result["issues_found"] == 0

    assert result["details"]["aoi_analysis"]["details"]["within_aoi"]["count"] == 1
    assert result["details"]["aoi_analysis"]["details"]["intersecting_aoi"]["count"] == 1
    assert result["details"]["aoi_analysis"]["details"]["outside_aoi"]["count"] == 1
def test_aoi_missing_crs():
    aoi = gpd.GeoDataFrame(
        geometry=[
            Polygon([
                (0, 0),
                (10, 0),
                (10, 10),
                (0, 10),
                (0, 0)
            ])
        ]
    )

    gdf = gpd.GeoDataFrame(
        geometry=[Point(5, 5)],
        crs="EPSG:4326"
    )

    result = analyze_aoi(gdf, aoi)

    assert result["status"] == "FAILED"
    assert "error" in result["details"]
def test_aoi_different_crs():
    aoi = gpd.GeoDataFrame(
        geometry=[
            Polygon([
                (0, 0),
                (10, 0),
                (10, 10),
                (0, 10),
                (0, 0)
            ])
        ],
        crs="EPSG:4326"
    )

    gdf = gpd.GeoDataFrame(
        geometry=[Point(5, 5)],
        crs="EPSG:4326"
    ).to_crs("EPSG:3857")

    result = analyze_aoi(gdf, aoi)

    assert result["status"] == "PASSED"
    assert result["details"]["within_aoi"]["count"] == 1
def test_empty_aoi():
    aoi = gpd.GeoDataFrame(
        geometry=[],
        crs="EPSG:4326"
    )

    gdf = gpd.GeoDataFrame(
        geometry=[Point(5, 5)],
        crs="EPSG:4326"
    )

    result = analyze_aoi(gdf, aoi)

    assert result["status"] == "FAILED"
    assert "error" in result["details"]
def test_invalid_aoi():
    invalid_polygon = Polygon([
        (0, 0),
        (2, 2),
        (0, 2),
        (2, 0),
        (0, 0)
    ])

    aoi = gpd.GeoDataFrame(
        geometry=[invalid_polygon],
        crs="EPSG:4326"
    )

    gdf = gpd.GeoDataFrame(
        geometry=[Point(1, 1)],
        crs="EPSG:4326"
    )

    result = validate_geometries(gdf, aoi)

    assert result["status"] == "PASSED"
    assert result["details"]["aoi_analysis"]["status"] == "FAILED"
    assert "error" in result["details"]["aoi_analysis"]["details"]
def test_aoi_wrong_geometry_type():
    aoi = gpd.GeoDataFrame(
        geometry=[Point(5, 5)],
        crs="EPSG:4326"
    )

    gdf = gpd.GeoDataFrame(
        geometry=[Point(5, 5)],
        crs="EPSG:4326"
    )

    result = analyze_aoi(gdf, aoi)

    assert result["status"] == "FAILED"
    assert "error" in result["details"]
def test_aoi_excludes_missing_geometries():
    aoi = gpd.GeoDataFrame(
        geometry=[
            Polygon([
                (0, 0),
                (10, 0),
                (10, 10),
                (0, 10),
                (0, 0)
            ])
        ],
        crs="EPSG:4326"
    )

    gdf = gpd.GeoDataFrame(
        geometry=[Point(5, 5), None],
        crs="EPSG:4326"
    )

    result = analyze_aoi(gdf, aoi)

    assert result["status"] == "WARNING"
    assert result["total_features"] == 2
    assert result["issues_found"] == 1
    assert result["details"]["within_aoi"]["count"] == 1
    assert result["details"]["excluded_features"]["count"] == 1
def test_aoi_excludes_empty_geometries():
    aoi = gpd.GeoDataFrame(
        geometry=[
            Polygon([
                (0, 0),
                (10, 0),
                (10, 10),
                (0, 10),
                (0, 0)
            ])
        ],
        crs="EPSG:4326"
    )

    gdf = gpd.GeoDataFrame(
        geometry=[Point(5, 5), Point()],
        crs="EPSG:4326"
    )

    result = analyze_aoi(gdf, aoi)

    assert result["status"] == "WARNING"
    assert result["issues_found"] == 1
    assert result["details"]["within_aoi"]["count"] == 1
    assert result["details"]["excluded_features"]["count"] == 1
def test_aoi_excludes_invalid_geometries():
    aoi = gpd.GeoDataFrame(
        geometry=[
            Polygon([
                (0, 0),
                (10, 0),
                (10, 10),
                (0, 10),
                (0, 0)
            ])
        ],
        crs="EPSG:4326"
    )

    invalid_polygon = Polygon([
        (1, 1),
        (5, 5),
        (1, 5),
        (5, 1),
        (1, 1)
    ])

    gdf = gpd.GeoDataFrame(
        geometry=[Point(5, 5), invalid_polygon],
        crs="EPSG:4326"
    )

    result = analyze_aoi(gdf, aoi)

    assert result["status"] == "WARNING"
    assert result["issues_found"] == 1
    assert result["details"]["within_aoi"]["count"] == 1
    assert result["details"]["excluded_features"]["count"] == 1