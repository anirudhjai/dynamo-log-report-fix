from pathlib import Path
import json

def test_write():
    """Criterion 1: Write a JSON file to /app/report.json."""
    assert Path("/app/report.json").exists()
    data = json.loads(Path("/app/report.json").read_text())
    assert isinstance(data, dict)
def test_total_requests():
    """Criterion 2: total_requests is the count of non-blank lines."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["total_requests"] == 6
def test_unique_ips():
    """Criterion 3: unique_ips is the count of distinct IP addresses."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["unique_ips"] == 3
def test_top_path():
    """Criterion 4: top_path is the string of the most frequently requested path."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["top_path"] == "/index.html"