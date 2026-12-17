from pathlib import Path

import geopandas as gpd
import numpy as np
import rasterio
import matplotlib.pyplot as plt
from rasterio.plot import plotting_extent

# 1. Project parameters
PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_DIR / "data" / "processed"
FIGURES_DIR = PROJECT_DIR / "figures"

BOUNDARIES_FILE = DATA_DIR / "arrondissements_sherbrooke.gpkg"

NODATA = -9999.0

FIGURES_DIR.mkdir(parents=True, exist_ok=True)

# 2. Read administrative boundaries
districts = gpd.read_file(BOUNDARIES_FILE)

if districts.crs is None or not districts.geometry.is_valid.all():
    raise ValueError("Invalid administrative boundaries.")


def draw_raster(ax, filename, title, colormap, minimum, maximum):
    """Display a raster with Sherbrooke boundaries."""

    file_path = DATA_DIR / filename

    with rasterio.open(file_path) as src:
        data = src.read(1).astype(np.float32)

        invalid = ~np.isfinite(data)

        if src.nodata is not None:
            invalid |= data == src.nodata

        data = np.ma.masked_where(invalid, data)

        extent = plotting_extent(src)
        crs = src.crs

    colors = plt.get_cmap(colormap).copy()
    colors.set_bad(color="lightgray")

    image = ax.imshow(
        data,
        cmap=colors,
        vmin=minimum,
        vmax=maximum,
        extent=extent
    )

    # Display study area boundaries in the raster CRS
    districts.to_crs(crs).boundary.plot(
        ax=ax,
        color="black",
        linewidth=0.6
    )

    ax.set_title(title, fontsize=11)
    ax.set_xlabel("Easting (m)")
    ax.set_ylabel("Northing (m)")
    ax.set_aspect("equal")

    return image


def create_comparison(index_name, sentinel_file, landsat_file):
    """Create a comparison figure for two satellites."""

    fig, axes = plt.subplots(
        1, 2,
        figsize=(14, 7),
        constrained_layout=True
    )

    image = draw_raster(
        axes[0],
        sentinel_file,
        f"Sentinel-2 | 29 August 2024 | {index_name}",
        "RdYlGn",
        -1,
        1
    )

    draw_raster(
        axes[1],
        landsat_file,
        f"Landsat 9 | 4 September 2024 | {index_name}",
        "RdYlGn",
        -1,
        1
    )

    fig.suptitle(
        f"{index_name} comparison - Sherbrooke",
        fontsize=15,
        fontweight="bold"
    )

    fig.colorbar(
        image,
        ax=axes,
        label=f"{index_name} (unitless)",
        shrink=0.7
    )

    output_file = FIGURES_DIR / f"comparison_{index_name.lower()}.png"

    fig.savefig(output_file, dpi=160, bbox_inches="tight")
    plt.close(fig)

    print("Created:", output_file.name)


def create_difference(index_name, filename):
    """Create a difference map between Sentinel-2 and Landsat."""

    fig, ax = plt.subplots(figsize=(9, 8))

    image = draw_raster(
        ax,
        filename,
        f"{index_name} difference - Sentinel-2 minus Landsat 9",
        "RdBu_r",
        -0.3,
        0.3
    )

    fig.colorbar(
        image,
        ax=ax,
        label=f"{index_name} difference (unitless)"
    )

    fig.suptitle(
        f"{index_name} spatial differences - Sherbrooke",
        fontsize=14,
        fontweight="bold"
    )

    fig.text(
        0.5,
        0.02,
        "Sources: Copernicus Sentinel-2 (2024), USGS Landsat 9 (2024), "
        "Ville de Sherbrooke.",
        ha="center",
        fontsize=8
    )

    output_file = FIGURES_DIR / f"difference_{index_name.lower()}.png"

    fig.savefig(output_file, dpi=160, bbox_inches="tight")
    plt.close(fig)

    print("Created:", output_file.name)


# 3. Generate all figures
if __name__ == "__main__":

    create_comparison(
        "NDVI",
        "NDVI_10m.tif",
        "LANDSAT_NDVI_30m.tif"
    )

    create_comparison(
        "NDMI",
        "NDMI_20m.tif",
        "LANDSAT_NDMI_30m.tif"
    )

    create_difference(
        "NDVI",
        "DIFFERENCE_NDVI_30m.tif"
    )

    create_difference(
        "NDMI",
        "DIFFERENCE_NDMI_30m.tif"
    )

    print("\nAll figures created successfully.")