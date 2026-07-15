import json
from pathlib import Path


def test_criterion_1_report_file_exists_and_valid():
    """Criterion 1: /app/report.json exists, is valid JSON, and contains the
    three required keys (total_requests, unique_ips, top_path)."""
    path = Path("/app/report.json")
    assert path.exists(), "no report.json found"
    data = json.loads(path.read_text())
    assert isinstance(data, dict), "report.json must contain a JSON object"
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in data, f"missing key: {key}"


def test_criterion_2_total_requests():
    """Criterion 2: total_requests is 6 (one per non-blank log line)."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["total_requests"] == 6, (
        f"expected 6 requests, got {data['total_requests']}"
    )


def test_criterion_3_unique_ips():
    """Criterion 3: unique_ips is 3 (the distinct client addresses are
    192.168.0.1, 192.168.0.2, and 10.0.0.5)."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["unique_ips"] == 3, (
        f"expected 3 unique IPs, got {data['unique_ips']}"
    )


def test_criterion_4_top_path():
    """Criterion 4: top_path is "/index.html" (3 occurrences; the next most
    frequent path, /about.html, appears twice)."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["top_path"] == "/index.html", (
        f"expected /index.html, got {data['top_path']}"
    )
