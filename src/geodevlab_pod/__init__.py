
"""Main entry point for the Spatial Data QA Tool."""

from pathlib import Path

from src.config_loader import load_config
from src.pipeline import run_quality_checks
from src.reporting.report_generator import generate_reports


def main() -> None:
    """Run spatial data quality checks and generate reports."""

    print("Starting Spatial Data QA Tool...")

    config = load_config(Path("config/config.yaml"))

    results = run_quality_checks()

    print("\nQuality Assessment Summary")
    print("--------------------------")
    print(f"Overall Status: {results['status']}")
    print(f"Datasets Discovered: {results['total_datasets_discovered']}")
    print(f"Datasets Loaded: {results['total_datasets_loaded']}")
    print(f"Datasets Failed: {results['total_datasets_failed']}")
    print(f"Total Features: {results['total_features']}")
    print(f"Issues Found: {results['issues_found']}")

    output_directory = config.get("output", {}).get(
        "directory", "outputs"
    )

    reports = generate_reports(
        results,
        output_directory=output_directory
    )

    print("\nReports Generated")
    print("-----------------")
    print(f"Detailed JSON: {reports['json_report']}")
    print(f"Summary CSV: {reports['csv_report']}")

    print("\nQuality assessment completed.")


if __name__ == "__main__":
    main()
