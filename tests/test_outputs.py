"""Verifier for dynamo/log-report.

Each test corresponds to exactly one numbered success criterion in
instruction.md and checks an actual output value (not merely file existence).

Expected values are derived from the fixed fixture at /app/access.log:
  * 6 non-blank request lines               -> total_requests = 6
  * 3 distinct client IPs                    -> unique_ips = 3
      (192.168.0.1, 192.168.0.2, 10.0.0.5)
  * /index.html is requested 3 times, more   -> top_path = "/index.html"
    than /about.html (2) or /api/login (1)
"""

import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
REQUIRED_KEYS = {"total_requests", "unique_ips", "top_path"}

EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    """Load and JSON-parse /app/report.json, failing loudly if it is missing
    or not valid JSON."""
    assert REPORT_PATH.exists(), f"{REPORT_PATH} does not exist"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_is_json_object_with_required_keys():
    """Success criterion 1: /app/report.json is a single valid JSON object
    containing exactly the keys total_requests, unique_ips, and top_path."""
    data = _load_report()
    assert isinstance(data, dict), "report.json must contain a JSON object"
    assert set(data.keys()) == REQUIRED_KEYS, (
        f"expected exactly the keys {sorted(REQUIRED_KEYS)}, "
        f"got {sorted(data.keys())}"
    )


def test_total_requests_value():
    """Success criterion 2: total_requests equals the number of non-blank
    request lines in the access log (6)."""
    data = _load_report()
    assert data["total_requests"] == EXPECTED_TOTAL_REQUESTS, (
        f"expected total_requests={EXPECTED_TOTAL_REQUESTS}, "
        f"got {data.get('total_requests')!r}"
    )


def test_unique_ips_value():
    """Success criterion 3: unique_ips equals the number of distinct client
    IP addresses in the access log (3)."""
    data = _load_report()
    assert data["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"expected unique_ips={EXPECTED_UNIQUE_IPS}, "
        f"got {data.get('unique_ips')!r}"
    )


def test_top_path_value():
    """Success criterion 4: top_path equals the request path that occurs in the
    greatest number of requests (/index.html)."""
    data = _load_report()
    assert data["top_path"] == EXPECTED_TOP_PATH, (
        f"expected top_path={EXPECTED_TOP_PATH!r}, "
        f"got {data.get('top_path')!r}"
    )
