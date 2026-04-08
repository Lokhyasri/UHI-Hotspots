import geopandas as gpd
from scipy.stats import ttest_ind


all_buildings = gpd.read_file("output/building_lst_stats.geojson")
hot_buildings = gpd.read_file("output/buildings_in_uhi_hotspots.geojson")

hot_lst = hot_buildings["lst_mean"].dropna()
all_lst = all_buildings["lst_mean"].dropna()

cool_lst = all_lst.loc[~all_lst.index.isin(hot_lst.index)]

print("Mean LST (Hotspot buildings):", hot_lst.mean())
print("Mean LST (Non-hotspot buildings):", cool_lst.mean())
print("Temperature difference:", hot_lst.mean() - cool_lst.mean())
# print("Temparature values have been updated accordingly.")


t_stat, p_val = ttest_ind(
    hot_lst,
    cool_lst,
    equal_var=False
)

print("\nT-statistic:", t_stat)
# print("P-value:", p_val)
print(f"{p_val:.20e}")


if p_val < 0.05:
    print("✅ Difference is statistically significant")
else:
    print("⚠️ Difference is not statistically significant")
