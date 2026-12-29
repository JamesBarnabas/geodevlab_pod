"""Main entry point for the Spatial Data QA Tool."""

from src.pipeline import run_quality_checks
from src.reporting.report_generator import generate_reports


def main() -> None:
    """Run spatial data quality checks and generate reports."""

    print("Starting Spatial Data QA Tool...")

    results = run_quality_checks()

    print("\nQuality Assessment Summary")
    print("--------------------------")
    print(f"Overall Status: {results['status']}")
    print(f"Datasets Discovered: {results['total_datasets_discovered']}")
    print(f"Datasets Loaded: {results['total_datasets_loaded']}")
    print(f"Datasets Failed: {results['total_datasets_failed']}")
    print(f"Total Features: {results['total_features']}")
    print(f"Issues Found: {results['issues_found']}")

    reports = generate_reports(results)

    print("\nReports Generated")
    print("-----------------")
    print(f"Detailed JSON: {reports['json_report']}")
    print(f"Summary CSV: {reports['csv_report']}")

    print("\nQuality assessment completed.")


if __name__ == "__main__":
    main()