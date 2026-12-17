from pystac_client import Client

# Search parameters
STAC_URL = "https://planetarycomputer.microsoft.com/api/stac/v1"

# Approximate location of Sherbrooke
BBOX = [-72.1, 45.3, -71.7, 45.55]

START_DATE = "2024-07-01"
END_DATE = "2024-09-30"

MAX_CLOUD_COVER = 35

# Connect to the satellite catalog
catalog = Client.open(STAC_URL)

search = catalog.search(
    collections=["landsat-c2-l2"],
    bbox=BBOX,
    datetime=f"{START_DATE}/{END_DATE}",
    query={
        "eo:cloud_cover": {"lt": MAX_CLOUD_COVER}
    },
    max_items=100
)

# Display available scenes
items = list(search.items())

items.sort(
    key=lambda item: item.properties.get("eo:cloud_cover", 100)
)

print("\nLANDSAT SCENES - SHERBROOKE\n")

for item in items:
    print(
        item.id,
        "| Date:", item.datetime.date(),
        "| Clouds:", round(item.properties.get("eo:cloud_cover", 0), 2), "%"
    )

print("\nTotal scenes:", len(items))