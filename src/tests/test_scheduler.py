import json
from pathlib import Path
from datetime import datetime, time
from modules.calendar import Calendar
from modules.scheduler import Scheduler
from modules.duration import DurationCalculator
from objects.order import Order
from objects.platform import Platform

WEEK = {
    "mon": ["09:00", "18:00"],
    "tue": ["09:00", "18:00"],
    "wed": ["09:00", "18:00"],
    "thu": ["09:00", "18:00"],
    "fri": ["09:00", "18:00"],
    "sat": ["09:00", "14:00"],
    "sun": None
}

FACTORS = [
    {"count": 1, "factor": 1.0},
    {"count": 2, "factor": 1.1},
    {"count": 3, "factor": 1.25}
]

def create_scheduler(booked, week=WEEK, lunch=(time(13), time(13, 30)), factors=FACTORS):
    return Scheduler(
        Calendar(week, lunch),
        [Platform.create_platform(booked)],
        factors
    )

def run_example(filename):
    path = Path(__file__).parent.parent / "examples" / filename
    data = json.loads(path.read_text(encoding="utf-8"))

    lunch = tuple(time.fromisoformat(v) for v in data["calendar"]["lunch"])
    scheduler = create_scheduler(
        data["booked"], data["calendar"]["week"],
        lunch, data["overlap_factors"]
    )

    return scheduler.schedule(
        datetime.fromisoformat(data["now"]),
        Order.create_order(data["order"])
    )

# Проверка результата
def assert_result(result, start, end, concurrent, duration, late):
    assert result == {
        "start": datetime.fromisoformat(start),
        "end": datetime.fromisoformat(end),
        "concurrent": concurrent,
        "duration_minutes": duration,
        "late_minutes": late
    }

# Примеры из ТЗ
def test_example_1():
    assert_result(
        run_example("ex1.input.json"),
        "2026-12-07T11:52", "2026-12-07T14:00", 2, 98, 0
    )

def test_example_2():
    assert_result(
        run_example("ex2.input.json"),
        "2026-12-07T12:40", "2026-12-07T13:55", 1, 45, None
    )

def test_example_3():
    assert_result(
        run_example("ex3.input.json"),
        "2026-12-08T09:00", "2026-12-08T11:10", 1, 130, 70
    )

# Дополнительные проверки
def test_after_working_hours():
    scheduler = create_scheduler([])
    result = scheduler.schedule(datetime(2026, 12, 7, 18), Order(30, 0, None))
    assert_result(result, "2026-12-08T09:00", "2026-12-08T09:30", 1, 30, None)

def test_existing_active_order():
    booked = [{"start": "2026-12-07T09:30", "end": "2026-12-07T11:00"}]
    scheduler = create_scheduler(booked)
    result = scheduler.schedule(datetime(2026, 12, 7, 10), Order(60, 0, None))
    assert_result(result, "2026-12-07T10:00", "2026-12-07T11:06", 2, 66, None)

def test_separate_booked_slots():
    booked = [
        {"start": "2026-12-07T10:00", "end": "2026-12-07T11:00"},
        {"start": "2026-12-07T12:00", "end": "2026-12-07T13:00"}
    ]
    scheduler = create_scheduler(booked)
    result = scheduler.get_max_concurrent_count(
        scheduler.platforms[0],
        datetime(2026, 12, 7, 9),
        datetime(2026, 12, 7, 14)
    )

    assert result == 2

def test_weekend():
    scheduler = create_scheduler([])
    result = scheduler.schedule(datetime(2026, 12, 13, 10), Order(30, 0, None))
    assert_result(result, "2026-12-14T09:00", "2026-12-14T09:30", 1, 30, None)

def test_round_half_up():
    assert DurationCalculator.calculate_duration(1, 0, 1.5) == 2
