from pathlib import Path

import geopandas as gpd
import numpy as np
import rasterio
from rasterio.features import geometry_mask

# Project parameters
PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_DIR / "data" / "raw" / "landsat_20240904"

BOUNDARIES_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "arrondissements_sherbrooke.gpkg"
)

BANDS = ["B04", "B05", "B06", "QA_PIXEL"]

# 1. Check raster alignment
reference = None

for band in BANDS:
    file_path = DATA_DIR / f"{band}.tif"

    with rasterio.open(file_path) as src:
        print(f"\n{band}")
        print("Dimensions:", src.width, "x", src.height)
        print("Resolution:", src.res)
        print("CRS:", src.crs)
        print("NoData:", src.nodata)

        current = (src.width, src.height, src.transform, src.crs)

        if reference is None:
            reference = current
        elif current != reference:
            raise ValueError(f"{band} is not aligned.")

        if src.crs is None or src.crs.to_epsg() != 32619:
             raise ValueError(f"Unexpected CRS for {band}.")

        if src.res != (30.0, 30.0):
            raise ValueError(f"Unexpected resolution for {band}.")

# 2. Check clouds inside Sherbrooke
districts = gpd.read_file(BOUNDARIES_FILE)

with rasterio.open(DATA_DIR / "QA_PIXEL.tif") as src:
    qa = src.read(1)

    districts = districts.to_crs(src.crs)

    inside = geometry_mask(
        [districts.geometry.union_all()],
        transform=src.transform,
        out_shape=qa.shape,
        invert=True
    )

# QA_PIXEL bits:
# 0 = fill, 1 = dilated cloud, 2 = cirrus,
# 3 = cloud, 4 = cloud shadow, 5 = snow.
BAD_BITS = sum(1 << bit for bit in range(6))

valid = inside & (qa != 0) & ((qa & BAD_BITS) == 0)

total_pixels = np.count_nonzero(inside)
valid_pixels = np.count_nonzero(valid)

if total_pixels == 0:
    raise ValueError("No pixels inside the study area.")

valid_percentage = 100 * valid_pixels / total_pixels

print("\nLANDSAT QUALITY CHECK")
print("Pixels inside Sherbrooke:", total_pixels)
print("Usable pixels:", valid_pixels)
print("Usable percentage:", round(valid_percentage, 2), "%")
print("Excluded percentage:", round(100 - valid_percentage, 2), "%")

print("\nValidation completed.")
print("\nREASONS FOR EXCLUSION")

qa_inside = qa[inside]

print("Fill pixels:", np.count_nonzero((qa_inside & 1) != 0))
print("Dilated clouds:", np.count_nonzero((qa_inside & 2) != 0))
print("Cirrus:", np.count_nonzero((qa_inside & 4) != 0))
print("Clouds:", np.count_nonzero((qa_inside & 8) != 0))
print("Cloud shadows:", np.count_nonzero((qa_inside & 16) != 0))
print("Snow:", np.count_nonzero((qa_inside & 32) != 0))