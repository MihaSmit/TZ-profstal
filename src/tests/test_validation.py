
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_data():
    path = ROOT / "examples" / "ex1.input.json"
    return json.loads(path.read_text(encoding="utf-8"))


def run_main(data):
    return subprocess.run(
        [sys.executable, str(ROOT / "main.py")],
        input=json.dumps(data),
        text=True,
        capture_output=True,
        cwd=ROOT
    )


def assert_error(data):
    result = run_main(data)
    assert result.returncode == 2
    assert result.stdout == ""
    assert result.stderr


def test_invalid_work_minutes():
    data = load_data()
    data["order"]["work_minutes"] = 0
    assert_error(data)


def test_negative_default_minutes():
    data = load_data()
    data["order"]["default_minutes"] = -1
    assert_error(data)


def test_invalid_booked_slot():
    data = load_data()
    data["booked"][0]["end"] = data["booked"][0]["start"]
    assert_error(data)


def test_invalid_date():
    data = load_data()
    data["now"] = "invalid-date"
    assert_error(data)


def test_invalid_factor():
    data = load_data()
    data["overlap_factors"][0]["factor"] = 0
    assert_error(data)


def test_empty_calendar():
    data = load_data()
    for day in data["calendar"]["week"]:
        data["calendar"]["week"][day] = None
    assert_error(data)


def test_invalid_json():
    result = subprocess.run(
        [sys.executable, str(ROOT / "main.py")],
        input="{invalid json",
        text=True,
        capture_output=True,
        cwd=ROOT
    )
    assert result.returncode == 2
    assert result.stdout == ""
    assert result.stderr
