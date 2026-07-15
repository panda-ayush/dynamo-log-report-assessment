import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    return json.loads(REPORT_PATH.read_text(encoding="utf-8"))


def test_report_contract():
    """Criterion 1: report.json is an object with exactly the required keys and value types."""
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}
    assert type(report["total_requests"]) is int
    assert type(report["unique_ips"]) is int
    assert isinstance(report["top_path"], str)


def test_request_and_client_counts():
    """Criterion 2: the report contains the correct total request and distinct client counts."""
    report = load_report()
    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3


def test_top_path():
    """Criterion 3: top_path is the most frequent request path using the stated tie-break."""
    report = load_report()
    assert report["top_path"] == "/index.html"
