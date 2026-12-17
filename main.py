"""Main program for the GMQ710 vegetation mapping project."""

import subprocess
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

SCRIPTS = [
    "clip_images.py",
    "check_clipped.py",
    "calculate_indices.py",
    "download_landsat.py",
    "check_landsat.py",
    "calculate_landsat_indices.py",
    "compare_indices.py",
    "create_figures.py",
]


def main():
    """Run the processing steps in order."""
        # Check required input files before processing
    sentinel_dir = PROJECT_DIR / "data" / "raw" / "sentinel2_20240829"
    boundaries_file = (
        PROJECT_DIR / "data" / "processed"
        / "arrondissements_sherbrooke.gpkg"
    )

    required_files = [
        sentinel_dir / "MTD_TL.xml",
        sentinel_dir / "MTD_MSIL2A.xml",
        boundaries_file,
    ]
        # Check the five Sentinel-2 bands
    bands = {
        "B04": 10,
        "B08": 10,
        "B8A": 20,
        "B11": 20,
        "SCL": 20,
    }

    for band, resolution in bands.items():
        files = list(sentinel_dir.glob(f"*_{band}_{resolution}m.jp2"))

        if len(files) != 1:
            print(f"Missing or ambiguous band: {band}")
            required_files.append(
                sentinel_dir / f"EXPECTED_{band}_{resolution}m.jp2"
            )

    missing_files = [
        str(path) for path in required_files if not path.exists()
    ]

    if missing_files:
        print("\nMissing input files:")
        for path in missing_files:
            print("-", path)

        print(
            "\nPrepare the Sentinel-2 images and Sherbrooke "
            "boundaries before running the program."
        )
        raise FileNotFoundError("Required input files are missing.")

    for script in SCRIPTS:
        script_path = PROJECT_DIR / "src" / script

        if not script_path.exists():
            raise FileNotFoundError(f"Missing script: {script_path}")

        print(f"\nRunning {script}...", flush=True)

        subprocess.run(
            [sys.executable, str(script_path)],
            check=True,
            cwd=PROJECT_DIR
        )

    print("\nProcessing completed successfully.")


if __name__ == "__main__":
    main()
