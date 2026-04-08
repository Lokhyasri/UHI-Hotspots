import geopandas as gpd


grids = gpd.read_file("output/grid_hotspotClass_gistar.geojson")

print("Gi* hotspot class distribution:")
print(grids["gi_class"].value_counts())

hotspots = grids[
    grids["gi_class"].isin(["Hot Spot", "Very Hot Spot"])
]


hotspots.to_file(
    "output/hotspot_grids.geojson",
    driver="GeoJSON"
)

print("✅ Phase 8 complete: Hotspot grids extracted")
