from pathlib import Path
import rasterio
import numpy as np

# Project parameters
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "processed"

BANDS = {
    "B04": 10,
    "B08": 10,
    "B8A": 20,
    "B11": 20,
    "SCL": 20,
}

# Check each clipped image
for band, resolution in BANDS.items():
    file_path = DATA_DIR / f"{band}_decoupee.tif"

    with rasterio.open(file_path) as src:
        print(f"\n{band}")
        print("Dimensions:", src.width, "x", src.height)
        print("Resolution:", src.res)
        print("CRS:", src.crs)
        print("NoData:", src.nodata)

        if src.crs is None or src.crs.to_epsg() != 32618:
            raise ValueError(f"Incorrect CRS for {band}")

        if src.res != (resolution, resolution):
            raise ValueError(f"Incorrect resolution for {band}")

        if band == "B04":
            reference_10m = (src.width, src.height, src.transform)

        if band == "B08":
            if (src.width, src.height, src.transform) != reference_10m:
                raise ValueError("B04 and B08 are not aligned")

        if band == "B8A":
            reference_20m = (src.width, src.height, src.transform)

        if band in ("B11", "SCL"):
            if (src.width, src.height, src.transform) != reference_20m:
                raise ValueError(f"{band} is not aligned with B8A")

        if band == "SCL":
            data = src.read(1)
            classes, counts = np.unique(data, return_counts=True)
            print("SCL classes:", dict(zip(classes.tolist(), counts.tolist())))

print("\nValidation completed successfully.")