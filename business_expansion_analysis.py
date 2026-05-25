import pandas as pd
import matplotlib.pyplot as plt
import folium

# Load dataset
df = pd.read_csv("data/city_business_data.csv")

print("===== DATASET =====")
print(df)

# Calculate expansion score
df["Expansion_Score"] = df["Customers"] / df["Existing_Branches"]

# Sort high potential cities
top_cities = df.sort_values(by="Expansion_Score", ascending=False)

print("\n===== TOP EXPANSION CITIES =====")
print(top_cities[["City", "Expansion_Score"]])

# Revenue visualization
plt.figure(figsize=(10, 6))
plt.plot(df["City"], df["Revenue"], marker='o')

plt.xticks(rotation=45)
plt.xlabel("City")
plt.ylabel("Revenue")
plt.title("Revenue by City")

plt.tight_layout()
plt.savefig("output/revenue_analysis.png")
plt.show()

# Create India map
business_map = folium.Map(location=[20.5937, 78.9629], zoom_start=5)

# Add circle markers
for _, row in df.iterrows():
    folium.CircleMarker(
        location=[row["Latitude"], row["Longitude"]],
        radius=6,
        popup=f"{row['City']} | Revenue: {row['Revenue']}",
        color="blue",
        fill=True,
        fill_color="blue"
    ).add_to(business_map)

# Save map
business_map.save("output/expansion_map.html")

print("\nExpansion map saved in output folder")