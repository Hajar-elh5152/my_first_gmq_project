from pathlib import Path

import numpy as np
import rasterio
from rasterio.warp import reproject, Resampling

# Project parameters
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "processed"

# Sentinel-2 Level-2A reflectance parameters
QUANTIFICATION = 10000
REFLECTANCE_OFFSET = -1000

# SCL classes retained: vegetation, bare soil and water
# Other classes are excluded to limit cloud and shadow contamination.
VALID_SCL_CLASSES = [4, 5, 6]


def read_band(name):
    """Read a clipped Sentinel-2 band and its metadata."""
    file_path = DATA_DIR / f"{name}_decoupee.tif"

    with rasterio.open(file_path) as src:
        data = src.read(1)
        profile = src.profile.copy()
        transform = src.transform
        crs = src.crs
        nodata = src.nodata

    return data, profile, transform, crs, nodata


def calculate_index(nir_name, other_name, output_name):
    """Calculate a spectral index after quality masking."""

    nir, profile, transform, crs, nodata = read_band(nir_name)
    other, _, _, _, other_nodata = read_band(other_name)
    scl, _, scl_transform, scl_crs, _ = read_band("SCL")

    if nir.shape != other.shape:
        raise ValueError("Spectral bands have different dimensions.")

    # Align SCL with the index resolution
    scl_aligned = np.zeros(nir.shape, dtype=np.uint8)

    reproject(
        source=scl,
        destination=scl_aligned,
        src_transform=scl_transform,
        src_crs=scl_crs,
        dst_transform=transform,
        dst_crs=crs,
        src_nodata=0,
        dst_nodata=0,
        resampling=Resampling.nearest
    )

    # Mask invalid pixels, clouds and shadows
    valid = (
        (nir != nodata)
        & (other != other_nodata)
        & np.isin(scl_aligned, VALID_SCL_CLASSES)
    )

    # Convert digital numbers to surface reflectance
    nir_reflectance = (
        nir.astype(np.float32) + REFLECTANCE_OFFSET
    ) / QUANTIFICATION

    other_reflectance = (
        other.astype(np.float32) + REFLECTANCE_OFFSET
    ) / QUANTIFICATION

    denominator = nir_reflectance + other_reflectance

    valid &= np.isfinite(denominator) & (np.abs(denominator) > 1e-6)

    # Calculate index only on valid pixels
    result = np.full(nir.shape, -9999.0, dtype=np.float32)

    result[valid] = (
        (nir_reflectance[valid] - other_reflectance[valid])
        / denominator[valid]
    )

    # Exclude physically invalid index values
    result[(result < -1) | (result > 1)] = -9999.0

    profile.update(
        driver="GTiff",
        dtype="float32",
        count=1,
        nodata=-9999.0,
        compress="deflate"
    )

    output_path = DATA_DIR / output_name

    with rasterio.open(output_path, "w", **profile) as dst:
        dst.write(result, 1)

    valid_result = result[result != -9999.0]

    if valid_result.size == 0:
        raise ValueError(f"No valid pixels for {output_name}.")

    print(f"\n{output_name}")
    print("Valid pixels:", valid_result.size)
    print("Minimum:", round(float(valid_result.min()), 4))
    print("Maximum:", round(float(valid_result.max()), 4))
    print("Mean:", round(float(valid_result.mean()), 4))


if __name__ == "__main__":
    calculate_index("B08", "B04", "NDVI_10m.tif")
    calculate_index("B8A", "B11", "NDMI_20m.tif")
    print("\nSpectral indices calculated successfully.")