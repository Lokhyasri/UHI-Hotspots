import geopandas as gpd
import pandas as pd
import glob

# Get all .geojson files in the folder
files = glob.glob("data/*.geojson")

gdfs = [gpd.read_file(f) for f in files]

buildings_all = gpd.GeoDataFrame(
    pd.concat(gdfs, ignore_index=True),
    crs=gdfs[0].crs
)

buildings_all.to_file("data/vizag_buildings_merged.geojson", driver="GeoJSON")