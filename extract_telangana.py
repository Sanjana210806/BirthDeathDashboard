import json

INPUT_FILE = r"Maps\geoBoundaries-IND-ADM2.geojson"
OUTPUT_FILE = r"Maps\telangana_districts.geojson"

telangana_keywords = [
    "Adilabad",
    "Bhadradri",
    "Hanumakonda",
    "Hydrabad",
    "Jagtial",
    "Jangaon",
    "Jayashankar",
    "Jogulamba",
    "Kamareddy",
    "Karimnagar",
    "Khammam",
    "Komaram",
    "Mahabubabad",
    "Mahabubnagar",
    "Mancherial",
    "Medak",
    "Medchal",
    "Mulugu",
    "Nagarkurnool",
    "Nalgonda",
    "Narayanpet",
    "Nirmal",
    "Nizamabad",
    "Peddapalli",
    "Rajanna",
    "Rangareddy",
    "Sangareddy",
    "Siddipet",
    "Suryapet",
    "Vikarabad",
    "Wanaparthy",
    "Warangal",
    "Yadadri"
]

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

filtered = []

for feature in data["features"]:
    name = feature["properties"]["shapeName"]

    for district in telangana_keywords:
        if district.lower() in name.lower():
            filtered.append(feature)
            break

output = {
    "type": "FeatureCollection",
    "features": filtered
}

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(output, f)

print("--------------------------------")
print("Done!")
print("Districts extracted:", len(filtered))
print("Saved to:", OUTPUT_FILE)
print("--------------------------------")