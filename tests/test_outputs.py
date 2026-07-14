import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}


def _expected_stats():
    total = 0
    ips = set()
    path_counts = {}
    for raw_line in LOG_PATH.read_text().splitlines():
        line = raw_line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        first_quote = line.find('"')
        second_quote = line.find('"', first_quote + 1)
        request_line = line[first_quote + 1 : second_quote]
        method, path, *_ = request_line.split()
        path_counts[path] = path_counts.get(path, 0) + 1
    top_path = max(path_counts, key=path_counts.get)
    return total, len(ips), top_path


def _load_report_raw():
    return REPORT_PATH.read_text() if REPORT_PATH.exists() else None


def test_criterion_1_report_exists_and_is_valid_json():
    """instruction.md criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT_PATH.exists(), "/app/report.json does not exist"
    json.loads(_load_report_raw())


def test_criterion_2_exact_keys():
    """instruction.md criterion 2: exactly total_requests, unique_ips, top_path."""
    report = json.loads(_load_report_raw())
    assert set(report.keys()) == EXPECTED_KEYS


def test_criterion_3_total_requests_correct():
    """instruction.md criterion 3: total_requests matches access.log line count."""
    report = json.loads(_load_report_raw())
    expected_total, _, _ = _expected_stats()
    assert report["total_requests"] == expected_total


def test_criterion_4_unique_ips_correct():
    """instruction.md criterion 4: unique_ips matches distinct IPs in access.log."""
    report = json.loads(_load_report_raw())
    _, expected_unique_ips, _ = _expected_stats()
    assert report["unique_ips"] == expected_unique_ips


def test_criterion_5_top_path_correct():
    """instruction.md criterion 5: top_path matches most frequent path."""
    report = json.loads(_load_report_raw())
    _, _, expected_top_path = _expected_stats()
    assert report["top_path"] == expected_top_path