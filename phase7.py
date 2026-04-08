import geopandas as gpd
import libpysal
from esda import G_Local


grids = gpd.read_file("output/grid_level_lst_stats.geojson")

# Ensure projected CRS
if grids.crs.is_geographic:
    raise ValueError("CRS must be projected in meters for spatial analysis")


weights = libpysal.weights.Queen.from_dataframe(grids, use_index=False)

weights.transform = "R"

gi_star = G_Local(grids["mean_lst"], weights)


grids["gi_zscore"] = gi_star.Zs
grids["gi_pvalue"] = gi_star.p_sim


def classify_hotspot(z, p):
    if p <= 0.01 and z > 0:
        return "Very Hot Spot"
    elif p <= 0.05 and z > 0:
        return "Hot Spot"
    elif p <= 0.01 and z < 0:
        return "Very Cold Spot"
    elif p <= 0.05 and z < 0:
        return "Cold Spot"
    else:
        return "Not Significant"

grids["gi_class"] = [
    classify_hotspot(z, p)
    for z, p in zip(grids["gi_zscore"], grids["gi_pvalue"])
]

grids.to_file("output/grid_hotspotClass_gistar.geojson", driver="GeoJSON")
grids.drop(columns="geometry").to_csv(
    "output/grid_hotspotClass_gistar.csv", index=False
)

print("✅ Phase 7 complete: Getis–Ord Gi* hotspot analysis done")
