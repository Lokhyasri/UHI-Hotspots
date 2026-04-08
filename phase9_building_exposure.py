import geopandas as gpd


buildings = gpd.read_file("output/building_lst_stats.geojson")
hotspot_grids = gpd.read_file("output/hotspot_grids.geojson")

buildings = buildings.to_crs(hotspot_grids.crs)


buildings_hot = gpd.sjoin(
    buildings,
    hotspot_grids[["gi_class", "geometry"]],
    how="inner",
    predicate="within"
)


buildings_hot.to_file(
    "output/buildings_in_uhi_hotspots.geojson",
    driver="GeoJSON"
)

buildings_hot.drop(columns="geometry").to_csv(
    "output/buildings_in_uhi_hotspots.csv",
    index=False
)

print("✅ Phase 9 complete: Buildings within UHI hotspots extracted")
print(f"Total hotspot buildings: {len(buildings_hot)}")
