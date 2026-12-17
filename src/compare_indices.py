from pathlib import Path

import numpy as np
import rasterio
from rasterio.warp import reproject, Resampling

# Project parameters
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "processed"

NODATA = -9999.0

INDICES = {
    "NDVI": ("NDVI_10m.tif", "LANDSAT_NDVI_30m.tif"),
    "NDMI": ("NDMI_20m.tif", "LANDSAT_NDMI_30m.tif"),
}


def compare_index(index_name, sentinel_file, landsat_file):
    """Compare Sentinel-2 and Landsat on the Landsat 30 m grid."""

    sentinel_path = DATA_DIR / sentinel_file
    landsat_path = DATA_DIR / landsat_file

    with rasterio.open(landsat_path) as landsat_src:
        landsat = landsat_src.read(1)
        profile = landsat_src.profile.copy()

        # Target grid: Landsat 30 m
        target_shape = landsat.shape
        target_transform = landsat_src.transform
        target_crs = landsat_src.crs

    with rasterio.open(sentinel_path) as sentinel_src:

        sentinel_30m = np.full(
            target_shape, NODATA, dtype=np.float32
        )

        # Aggregate Sentinel-2 to the Landsat grid
        reproject(
            source=rasterio.band(sentinel_src, 1),
            destination=sentinel_30m,
            src_transform=sentinel_src.transform,
            src_crs=sentinel_src.crs,
            src_nodata=sentinel_src.nodata,
            dst_transform=target_transform,
            dst_crs=target_crs,
            dst_nodata=NODATA,
            resampling=Resampling.average
        )

    # Retain only pixels valid in both images
    valid = (
        np.isfinite(landsat)
        & np.isfinite(sentinel_30m)
        & (landsat != NODATA)
        & (sentinel_30m != NODATA)
    )

    if not np.any(valid):
        raise ValueError(f"No common valid pixels for {index_name}")

    # Difference: Sentinel-2 minus Landsat
    difference = np.full(
        target_shape, NODATA, dtype=np.float32
    )

    difference[valid] = sentinel_30m[valid] - landsat[valid]

    # Save difference map
    profile.update(
        dtype="float32",
        nodata=NODATA,
        compress="deflate"
    )

    output_file = DATA_DIR / f"DIFFERENCE_{index_name}_30m.tif"

    with rasterio.open(output_file, "w", **profile) as dst:
        dst.write(difference, 1)

    print(f"\nCOMPARISON: {index_name}")
    print("Common valid pixels:", np.count_nonzero(valid))
    print("Sentinel mean:", round(float(sentinel_30m[valid].mean()), 4))
    print("Landsat mean:", round(float(landsat[valid].mean()), 4))
    print("Mean difference:", round(float(difference[valid].mean()), 4))
    print(
        "Mean absolute difference:",
        round(float(np.abs(difference[valid]).mean()), 4)
    )
    print("Output:", output_file.name)


if __name__ == "__main__":

    for index_name, files in INDICES.items():
        compare_index(index_name, *files)

    print("\nComparison completed successfully.")