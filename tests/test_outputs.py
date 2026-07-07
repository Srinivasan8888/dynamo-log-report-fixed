import json
from pathlib import Path


def test_file_exists():
    """1. The file must exist at `/app/report.json`."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_total_requests():
    """2. `total_requests` must be the total number of requests in the log."""
    with open("/app/report.json") as f:
        report = json.load(f)
    assert report.get("total_requests") == 6, "incorrect total_requests"


def test_unique_ips():
    """3. `unique_ips` must be the total number of unique client IP addresses."""
    with open("/app/report.json") as f:
        report = json.load(f)
    assert report.get("unique_ips") == 3, "incorrect unique_ips"


def test_top_path():
    """4. `top_path` must be the path that was requested the most times."""
    with open("/app/report.json") as f:
        report = json.load(f)
    assert report.get("top_path") == "/index.html", "incorrect top_path"
