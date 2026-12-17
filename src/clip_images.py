from pathlib import Path
import xml.etree.ElementTree as ET

import geopandas as gpd
import rasterio
from rasterio.mask import mask
from affine import Affine

# 1. Project parameters
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw" / "sentinel2_20240829"
OUTPUT_DIR = PROJECT_DIR / "data" / "processed"

BOUNDARIES_FILE = OUTPUT_DIR / "arrondissements_sherbrooke.gpkg"
METADATA_FILE = RAW_DIR / "MTD_TL.xml"

# Bands and their spatial resolutions
BANDS = {
    "B04": 10,
    "B08": 10,
    "B8A": 20,
    "B11": 20,
    "SCL": 20,
}


def read_metadata():
    """Read the CRS and grid positions from Sentinel-2 metadata."""

    root = ET.parse(METADATA_FILE).getroot()

    crs_element = root.find(".//{*}HORIZONTAL_CS_CODE")
    if crs_element is None:
        raise ValueError("Missing CRS in Sentinel-2 metadata.")

    crs = crs_element.text

    grids = {}

    for element in root.iter():
        if element.tag.split("}")[-1] == "Geoposition":
            resolution = int(element.attrib["resolution"])

            values = {
                child.tag.split("}")[-1]: float(child.text)
                for child in element
            }

            grids[resolution] = Affine(
                values["XDIM"], 0, values["ULX"],
                0, values["YDIM"], values["ULY"]
            )

    return crs, grids


def clip_images():
    """Clip Sentinel-2 bands using Sherbrooke boundaries."""

    # Read and validate administrative boundaries
    districts = gpd.read_file(BOUNDARIES_FILE)

    if len(districts) != 4:
        raise ValueError("Expected four districts.")

    if districts.crs is None or not districts.geometry.is_valid.all():
        raise ValueError("Invalid boundaries or missing CRS.")

    # Read Sentinel-2 spatial metadata
    crs, grids = read_metadata()

    if districts.crs.to_string() != crs:
        districts = districts.to_crs(crs)

    geometry = districts.geometry.union_all()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Process each band automatically
    for band, resolution in BANDS.items():

        files = list(RAW_DIR.glob(f"*_ {band}_{resolution}m.jp2".replace("_ ", "_")))

        if len(files) != 1:
            raise ValueError(
                f"Expected one file for {band}, found {len(files)}."
            )

        input_file = files[0]
        output_file = OUTPUT_DIR / f"{band}_decoupee.tif"

        # Avoid overwriting existing results
        if output_file.exists():
            print(f"{band}: existing output, skipped.")
            continue

        with rasterio.open(input_file) as src:

            # Check resolution and georeferencing
            if src.res != (resolution, resolution):
                raise ValueError(f"Unexpected resolution for {band}.")

            if resolution not in grids:
                raise ValueError(f"Missing grid metadata for {band}.")

            if not src.transform.almost_equals(grids[resolution]):
                raise ValueError(f"Incorrect georeferencing for {band}.")

            if src.crs is not None and src.crs.to_string() != crs:
                raise ValueError(f"Unexpected CRS for {band}.")

            # Clip to Sherbrooke
            clipped, transform = mask(
                src,
                [geometry],
                crop=True,
                nodata=0
            )

            profile = src.profile.copy()

        # Save the clipped image with verified CRS
        profile.update(
            driver="GTiff",
            height=clipped.shape[1],
            width=clipped.shape[2],
            transform=transform,
            crs=crs,
            nodata=0,
            compress="deflate"
        )

        with rasterio.open(output_file, "w", **profile) as dst:
            dst.write(clipped)

        print(f"{band}: completed - {clipped.shape}")

    print("Clipping process finished.")


if __name__ == "__main__":
    clip_images()