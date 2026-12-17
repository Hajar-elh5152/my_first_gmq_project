from pathlib import Path

import geopandas as gpd
import planetary_computer as pc
import pystac
import rasterio
from rasterio.mask import mask

# Project parameters
PROJECT_DIR = Path(__file__).resolve().parent.parent
BOUNDARIES_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "arrondissements_sherbrooke.gpkg"
)
OUTPUT_DIR = PROJECT_DIR / "data" / "raw" / "landsat_20240904"


SCENE_ID = "LC09_L2SP_013028_20240904_02_T1"
STAC_URL = (
    "https://planetarycomputer.microsoft.com/api/stac/v1/"
    f"collections/landsat-c2-l2/items/{SCENE_ID}"
)

BANDS = {
    "red": "B04",
    "nir08": "B05",
    "swir16": "B06",
    "qa_pixel": "QA_PIXEL",
}


def download_landsat():
    """Check coverage and download Landsat bands for Sherbrooke."""

    # Read study area
    districts = gpd.read_file(BOUNDARIES_FILE)

    if len(districts) != 4:
        raise ValueError("Expected four districts.")

    if not districts.geometry.is_valid.all():
        raise ValueError("Invalid administrative boundaries.")

    # Read satellite metadata
    item = pystac.Item.from_file(STAC_URL)
    item = pc.sign(item)

    print("Scene:", SCENE_ID)
    print("Date:", item.datetime)
    print("Cloud cover:", item.properties.get("eo:cloud_cover"))

    geometry = districts.geometry.union_all()

    # Verify geographical coverage before downloading
    with rasterio.open(item.assets["red"].href) as src:
        study_area = districts.to_crs(src.crs).geometry.union_all()

        from shapely.geometry import box

        image_extent = box(*src.bounds)

        if not image_extent.covers(study_area):
            raise ValueError(
                "Landsat scene does not cover all Sherbrooke districts."
            )

        print("Geographical coverage: OK")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Download only the selected area
    for asset_name, band_name in BANDS.items():

        output_file = OUTPUT_DIR / f"{band_name}.tif"

        if output_file.exists():
            print(f"{band_name}: already exists, skipped.")
            continue

        with rasterio.open(item.assets[asset_name].href) as src:

            study_area = districts.to_crs(src.crs).geometry.union_all()

            clipped, transform = mask(
                src,
                [study_area],
                crop=True,
                filled=True,
                nodata=0
            )

            profile = src.profile.copy()

            profile.update(
                driver="GTiff",
                height=clipped.shape[1],
                width=clipped.shape[2],
                transform=transform,
                nodata=0,
                compress="deflate"
            )

            with rasterio.open(output_file, "w", **profile) as dst:
                dst.write(clipped)

        print(f"{band_name}: downloaded - {clipped.shape}")

    print("\nLandsat download completed.")


if __name__ == "__main__":
    download_landsat()