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
