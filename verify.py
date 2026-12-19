"""Fail if a platform gate or an unexpected selection hid a test."""

import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

report = Path(sys.argv[1])
expected = int(sys.argv[2])
cases = ET.parse(report).findall(".//testcase")
if len(cases) != expected:
    raise SystemExit(f"Expected {expected} tests, collected {len(cases)}")
for case in cases:
    if any(case.find(tag) is not None for tag in ("failure", "error", "skipped")):
        raise SystemExit(f"Test did not pass: {case.get('name')}")
    print("PASS", case.get("name"))
with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as summary:
    print(
        f"\n{report.stem} on native ARM64, {expected} passed, 0 skipped.", file=summary
    )
