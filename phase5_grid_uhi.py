import geopandas as gpd
from shapely.geometry import box
import numpy as np


buildings = gpd.read_file("output/building_lst_stats.geojson")


if buildings.crs.is_geographic:
    buildings = buildings.to_crs(epsg=32644)  # UTM zone for Vizag region


GRID_SIZE = 500  # meters

minx, miny, maxx, maxy = buildings.total_bounds

grid_cells = []
grid_id = 0

x = minx
while x < maxx:
    y = miny
    while y < maxy:
        grid_cells.append({
            "grid_id": grid_id,
            "geometry": box(x, y, x + GRID_SIZE, y + GRID_SIZE)
        })
        grid_id += 1
        y += GRID_SIZE
    x += GRID_SIZE

grids = gpd.GeoDataFrame(grid_cells, crs=buildings.crs)

# --------------------
# SPATIAL JOIN (Buildings → Grids)
# --------------------
building_grid = gpd.sjoin(
    buildings,
    grids,
    how="inner",
    predicate="within"
)

# --------------------
# AGGREGATE LST PER GRID
# --------------------
grid_stats = (
    building_grid
    .groupby("grid_id")
    .agg(
        mean_lst=("lst_mean", "mean"),
        max_lst=("lst_max", "max"),
        building_count=("lst_mean", "count")
    )
    .reset_index()
)

# --------------------
# MERGE BACK TO GRID GEOMETRY
# --------------------
grids = grids.merge(grid_stats, on="grid_id", how="left")
grids = grids.dropna(subset=["mean_lst"])


grids.to_file("output/grid_level_lst_stats.geojson", driver="GeoJSON")
grids.drop(columns="geometry").to_csv(
    "output/grid_level_lst_stats.csv", index=False
)

print("✅ Phase 5 complete: Grid-level UHI metrics generated")
