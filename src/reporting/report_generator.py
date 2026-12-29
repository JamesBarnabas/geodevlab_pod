"""Generate summary and detailed QA reports."""

import csv
import json
from pathlib import Path


def generate_reports(results, output_directory="outputs"):
    """Generate JSON detailed report and CSV summary report."""

    output_path = Path(output_directory)
    output_path.mkdir(parents=True, exist_ok=True)

    json_file = output_path / "detailed_qa_report.json"
    csv_file = output_path / "qa_summary_report.csv"

    # Save detailed JSON report
    with open(json_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, default=str)

    # Save dataset summary as CSV
    with open(csv_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Dataset",
            "Status",
            "Total Features",
            "Issues Found"
        ])

        for filename, dataset in results.get("datasets", {}).items():
            writer.writerow([
                filename,
                dataset["status"],
                dataset["total_features"],
                dataset["issues_found"]
            ])

    return {
        "json_report": str(json_file),
        "csv_report": str(csv_file)
    }