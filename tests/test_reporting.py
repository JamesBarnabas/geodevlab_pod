import csv
import json

from src.reporting.report_generator import generate_reports


def test_generate_reports(tmp_path):
    results = {
        "status": "PASSED",
        "total_features": 2,
        "issues_found": 0,
        "datasets": {
            "sample.gpkg": {
                "status": "PASSED",
                "total_features": 2,
                "issues_found": 0
            }
        }
    }

    reports = generate_reports(results, tmp_path)

    json_file = tmp_path / "detailed_qa_report.json"
    csv_file = tmp_path / "qa_summary_report.csv"

    assert json_file.exists()
    assert csv_file.exists()

    with open(json_file, encoding="utf-8") as file:
        saved_results = json.load(file)

    assert saved_results["status"] == "PASSED"

    with open(csv_file, newline="", encoding="utf-8") as file:
        rows = list(csv.reader(file))

    assert rows[0] == [
        "Dataset", "Status", "Total Features", "Issues Found"
    ]
    assert rows[1] == ["sample.gpkg", "PASSED", "2", "0"]

    assert "json_report" in reports
    assert "csv_report" in reports