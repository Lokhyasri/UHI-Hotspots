

import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt

grid_uhi = gpd.read_file("output/grid_level_lst_stats.geojson")
grid_hotspots = gpd.read_file("output/grid_uhi_hotspots_std.geojson")
grid_gistar = gpd.read_file("output/grid_hotspotClass_gistar.geojson")
uhi_hotspot_grids = gpd.read_file("output/hotspot_grids.geojson")

building_uhi = gpd.read_file("output/building_lst_stats.geojson")
buildings_in_hotspots = gpd.read_file("output/buildings_in_uhi_hotspots.geojson")

building_uhi_csv = pd.read_csv("output/building_lst_stats.csv")
buildings_hot_csv = pd.read_csv("output/buildings_in_uhi_hotspots.csv")

fig, ax = plt.subplots(figsize=(10, 10))
grid_uhi.plot(
    column="mean_lst",
    cmap="hot",
    legend=True,
    legend_kwds={
        "label": "Mean LST (°C)",
        "shrink": 0.7
    },
    ax=ax
)
ax.set_title("Grid-Level Mean Land Surface Temperature")
ax.axis("off")
plt.subplots_adjust(right=0.85)
plt.show()

fig, ax = plt.subplots(figsize=(10,10))
grid_hotspots.plot(
    column="is_hotspot",
    categorical=True,
    legend=True,
    legend_kwds={
        "title": "Hotspot",
        "loc": "center left",
        "bbox_to_anchor": (1,0.5)
    },
    ax=ax
)
ax.set_title("Preliminary UHI Hotspots (Mean + Std Threshold)")
ax.axis("off")
plt.show()

fig, ax = plt.subplots(figsize=(10, 10))
grid_gistar.plot(
    column="gi_class",
    categorical=True,
    legend=True,
    legend_kwds={
        "title": "Gi* Class",
        "loc": "center left",
        "bbox_to_anchor": (1, 0.5)
    },
    ax=ax
)
ax.set_title("Urban Heat Island Hotspots (Getis–Ord Gi*)")
ax.axis("off")
plt.show()

fig, ax = plt.subplots(figsize=(10, 10))
building_uhi.plot(
    column="lst_mean",
    cmap="hot",
    legend=True,
    markersize=1,
    legend_kwds={
        "label": "Mean LST(°C)",
        "shrink": 0.7
    },
    ax=ax
)
ax.set_title("Building-Level Mean Land Surface Temperature")
ax.axis("off")
plt.subplots_adjust(right=0.85)
plt.show()

fig, ax = plt.subplots(figsize=(10, 10))

uhi_hotspot_grids.plot(
    facecolor="none",
    edgecolor="red",
    linewidth=1.5,
    ax=ax,
    label="UHI Hotspot Grids"
)

buildings_in_hotspots.plot(
    color="black",
    markersize=1,
    ax=ax,
    label="Buildings in Hotspots"
)

ax.legend(loc="center left", bbox_to_anchor=(1, 0.5))
ax.set_title("Buildings Exposed to Urban Heat Island Hotspots")
ax.axis("off")
plt.show()

fig, ax = plt.subplots(figsize=(10, 10))
grid_gistar.plot(
    column="gi_zscore",
    cmap="RdBu_r",
    legend=True,
    legend_kwds={
        "label": "Gi* Z-score",
        "shrink": 0.7
    },
    edgecolor="black",
    linewidth=0.3,
    ax=ax
)

ax.set_title("Gi* Z-score Map (UHI Hot & Cold Spots)")
ax.axis("off")
plt.subplots_adjust(right=0.85)
plt.show()

