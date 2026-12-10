
import geopandas as gpd
from pathlib import Path

# Path to the processed Dehradun boundary
file_path = Path(
    "data/processed/boundaries/Dehradun_District.geojson"
)

# Check whether the file exists
if not file_path.exists():
    raise FileNotFoundError(f"File not found: {file_path}")

# Read GeoJSON
gdf = gpd.read_file(file_path)

print("===== KSHETRAVISION BOUNDARY VALIDATION =====")

print("\n1. Dataset information")
print("Number of features:", len(gdf))
print("Columns:", list(gdf.columns))

print("\n2. Geometry information")
print("Geometry type:", gdf.geom_type.unique())
print("CRS:", gdf.crs)
print("Geometry valid:", gdf.geometry.is_valid.all())

print("\n3. District information")
for column in ["district", "state_name"]:
    if column in gdf.columns:
        print(f"{column}:", gdf[column].iloc[0])

# Reproject to UTM for area calculation
gdf_utm = gdf.to_crs("EPSG:32644")

area_km2 = gdf_utm.geometry.area.sum() / 1_000_000

print("\n4. Area information")
print(f"District area: {area_km2:.2f} sq. km")

print("\n===== VALIDATION COMPLETED =====")
