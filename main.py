import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from shapely.geometry import Point
import contextily as ctx

# Synthetic data (replace with actual data loading)
# Competitor locations (latitude, longitude, density score)
competitors_data = {
    'latitude': [30.2672, 30.2747, 30.2812, 30.2622, 30.2788],
    'longitude': [-97.7431, -97.7404, -97.7355, -97.7300, -97.7250],
    'density_score': [5, 7, 3, 8, 6]
}
competitors_df = pd.DataFrame(competitors_data)

# Demographic data (latitude, longitude, income, population)
demographics_data = {
    'latitude': [30.2650, 30.2725, 30.2790, 30.2600, 30.2765],
    'longitude': [-97.7450, -97.7425, -97.7375, -97.7325, -97.7275],
    'income': [60000, 75000, 50000, 80000, 70000],
    'population': [1000, 1200, 800, 1500, 1100]
}
demographics_df = pd.DataFrame(demographics_data)

# Points of Interest (latitude, longitude, attraction score)
poi_data = {
    'latitude': [30.2680, 30.2755, 30.2820, 30.2630, 30.2795],
    'longitude': [-97.7420, -97.7395, -97.7345, -97.7290, -97.7240],
    'attraction_score': [9, 4, 7, 2, 5]
}
poi_df = pd.DataFrame(poi_data)

# Traffic data (latitude, longitude, traffic volume)
traffic_data = {
    'latitude': [30.2690, 30.2765, 30.2830, 30.2640, 30.2805],
    'longitude': [-97.7410, -97.7385, -97.7335, -97.7280, -97.7230],
    'traffic_volume': [500, 600, 400, 700, 550]
}
traffic_df = pd.DataFrame(traffic_data)

# Create GeoDataFrames
competitors_gdf = gpd.GeoDataFrame(competitors_df, geometry=[Point(xy) for xy in zip(competitors_df.longitude, competitors_df.latitude)], crs="EPSG:4326")
demographics_gdf = gpd.GeoDataFrame(demographics_df, geometry=[Point(xy) for xy in zip(demographics_df.longitude, demographics_df.latitude)], crs="EPSG:4326")
poi_gdf = gpd.GeoDataFrame(poi_df, geometry=[Point(xy) for xy in zip(poi_df.longitude, poi_df.latitude)], crs="EPSG:4326")
traffic_gdf = gpd.GeoDataFrame(traffic_df, geometry=[Point(xy) for xy in zip(traffic_df.longitude, traffic_df.latitude)], crs="EPSG:4326")

# Combine data (simplified scoring - replace with more sophisticated model)
# This example just adds the scores together. In a real application, you'd
# want to weight the scores and use a more sophisticated model.
competitors_gdf['profitability_score'] = demographics_gdf['income'] + demographics_gdf['population'] + poi_gdf['attraction_score'] + traffic_gdf['traffic_volume'] - competitors_gdf['density_score'] * 1000

# Find the location with the highest profitability score
best_location = competitors_gdf.loc[competitors_gdf['profitability_score'].idxmax()]

# Plotting (basic example)
fig, ax = plt.subplots(figsize=(12, 12))

# Add a basemap
ctx.add_basemap(ax, crs=competitors_gdf.crs, source=ctx.providers.OpenStreetMap.Mapnik)

# Plot the data
competitors_gdf.plot(ax=ax, markersize=competitors_gdf['density_score'] * 10, color='red', label='Competitors')
demographics_gdf.plot(ax=ax, markersize=demographics_gdf['population'] * 0.01, color='blue', label='Demographics')
poi_gdf.plot(ax=ax, markersize=poi_gdf['attraction_score'] * 10, color='green', label='Points of Interest')
traffic_gdf.plot(ax=ax, markersize=traffic_gdf['traffic_volume'] * 0.01, color='orange', label='Traffic')

# Highlight the best location
ax.plot(best_location.geometry.x, best_location.geometry.y, marker='*', color='gold', markersize=15, label='Optimal Location')

ax.set_xlabel('Longitude')
ax.set_ylabel('Latitude')
ax.set_title('Optimal Restaurant Location in Austin, TX')
ax.legend()
ax.set_axis_off() # Remove axis ticks and labels for cleaner visualization

plt.tight_layout() # Adjust layout to prevent labels from overlapping
plt.show()

print(f"Optimal Location: Latitude={best_location.latitude}, Longitude={best_location.longitude}, Profitability Score={best_location.profitability_score}")