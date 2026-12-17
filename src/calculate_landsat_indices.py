from pathlib import Path

import numpy as np
import rasterio

# Project parameters
PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_DIR = PROJECT_DIR / "data" / "raw" / "landsat_20240904"
OUTPUT_DIR = PROJECT_DIR / "data" / "processed"

# Landsat Collection 2 Level-2 reflectance parameters
SCALE_FACTOR = 0.0000275
OFFSET = -0.2
NODATA = -9999.0

# QA_PIXEL bits: fill, dilated cloud, cirrus, cloud, shadow, snow
BAD_BITS = sum(1 << bit for bit in range(6))


def read_band(name):
    """Read a Landsat band and its metadata."""
    with rasterio.open(INPUT_DIR / f"{name}.tif") as src:
        return src.read(1), src.profile.copy()


def calculate_index(nir_name, other_name, output_name):
    """Calculate a spectral index using valid Landsat pixels."""

    nir, profile = read_band(nir_name)
    other, other_profile = read_band(other_name)
    qa, qa_profile = read_band("QA_PIXEL")

    # Verify raster alignment before calculations
    for current_profile in (other_profile, qa_profile):
        if (
            current_profile["width"] != profile["width"]
            or current_profile["height"] != profile["height"]
            or current_profile["transform"] != profile["transform"]
            or current_profile["crs"] != profile["crs"]
        ):
            raise ValueError("Landsat rasters are not aligned.")

    # Identify valid pixels
    valid = (
        (nir != 0)
        & (other != 0)
        & (qa != 0)
        & ((qa & BAD_BITS) == 0)
    )

    # Convert digital numbers to surface reflectance
    nir_reflectance = nir.astype(np.float32) * SCALE_FACTOR + OFFSET
    other_reflectance = other.astype(np.float32) * SCALE_FACTOR + OFFSET

    denominator = nir_reflectance + other_reflectance

    valid &= np.isfinite(denominator) & (np.abs(denominator) > 1e-6)

    # Calculate index
    result = np.full(nir.shape, NODATA, dtype=np.float32)

    result[valid] = (
        (nir_reflectance[valid] - other_reflectance[valid])
        / denominator[valid]
    )

    # Remove values outside the expected index range
    result[(result < -1) | (result > 1)] = NODATA

    profile.update(
        driver="GTiff",
        dtype="float32",
        count=1,
        nodata=NODATA,
        compress="deflate"
    )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / output_name

    with rasterio.open(output_file, "w", **profile) as dst:
        dst.write(result, 1)

    values = result[result != NODATA]

    if values.size == 0:
        raise ValueError(f"No valid pixels for {output_name}")

    print(f"\n{output_name}")
    print("Valid pixels:", values.size)
    print("Minimum:", round(float(values.min()), 4))
    print("Maximum:", round(float(values.max()), 4))
    print("Mean:", round(float(values.mean()), 4))


if __name__ == "__main__":
    calculate_index("B05", "B04", "LANDSAT_NDVI_30m.tif")
    calculate_index("B05", "B06", "LANDSAT_NDMI_30m.tif")

    print("\nLandsat indices calculated successfully.")