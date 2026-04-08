import geopandas as gpd
import numpy as np


grids = gpd.read_file("output/grid_level_lst_stats.geojson")

mean_lst = grids["mean_lst"].mean()
std_lst = grids["mean_lst"].std()
threshold = mean_lst + 1 * std_lst


grids["is_hotspot"] = grids["mean_lst"] > threshold

grids.to_file("output/grid_uhi_hotspots_std.geojson", driver="GeoJSON")
grids.drop(columns="geometry").to_csv("output/grid_uhi_hotspots_std.csv", index=False)

print("✅ Phase 6 complete: UHI hotspots identified")
print(f"Threshold used: {threshold:.2f} °C")
print(f"Number of hotspot grids: {grids['is_hotspot'].sum()}")
