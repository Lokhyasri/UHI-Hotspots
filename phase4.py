import geopandas as gpd
import numpy as np
import rasterio
from rasterstats import zonal_stats
from pathlib import Path


DATA = Path("data")
OUT = Path("output")
OUT.mkdir(exist_ok=True)

ST_B10 = DATA / "Band10.tif"
BUILDINGS = DATA / "vizag_buildings_merged.geojson"


with rasterio.open(ST_B10) as src:
    st_dn = src.read(1).astype("float32")
    transform = src.transform
    crs = src.crs
    nodata = src.nodata


if nodata is not None:
    st_dn[st_dn == nodata] = np.nan

# --------------------
# APPLY OFFICIAL L2 SCALING
# --------------------
SCALE_FACTOR = 0.00341802
ADD_OFFSET = 149.0

lst_k = st_dn * SCALE_FACTOR + ADD_OFFSET
lst_c = lst_k - 273.15

print("Surface Temperature (Celsius)")
print("Min:", np.nanmin(lst_c))
print("Max:", np.nanmax(lst_c))
print("Mean:", np.nanmean(lst_c))

# --------------------
# BUILDING-LEVEL ZONAL STATS
# --------------------
buildings = gpd.read_file(BUILDINGS).to_crs(crs)

stats = zonal_stats(
    buildings,
    lst_c,
    affine=transform,
    stats=["mean", "max", "min"],
    all_touched=True
)

buildings["lst_mean"] = [s["mean"] for s in stats]
buildings["lst_max"] = [s["max"] for s in stats]
buildings["lst_min"] = [s["min"] for s in stats]

buildings.to_file(OUT / "building_lst_stats.geojson", driver="GeoJSON")
buildings.drop(columns="geometry").to_csv(
    OUT / "building_lst_stats.csv", index=False
)

print("✅ Building-level UHI analysis complete (L2SP Correct Version)")