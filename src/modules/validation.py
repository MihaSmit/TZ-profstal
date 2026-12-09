
from datetime import datetime


class Validator:

    SCHEMA = {
        "input": ("now", "calendar", "overlap_factors", "booked", "order"),
        "calendar": ("week", "lunch"),
        "order": ("work_minutes", "default_minutes", "wanted_ready_at")
    }

    @staticmethod
    def validate(data, schema_name):
        if not isinstance(data, dict):
            raise ValueError("Ожидается JSON-объект")

        fields = Validator.SCHEMA.get(schema_name)
        if fields is None:
            raise ValueError(f"Неизвестная схема: {schema_name}")

        for field in fields:
            if field not in data:
                raise ValueError(f"Отсутствует поле {field}")

    @staticmethod
    def validate_order(order):
        if type(order["work_minutes"]) is not int or order["work_minutes"] <= 0:
            raise ValueError("Некорректный work_minutes")
        if type(order["default_minutes"]) is not int or order["default_minutes"] < 0:
            raise ValueError("Некорректный default_minutes")

    @staticmethod
    def validate_dates(data):
        dates = [("now", data["now"]), ("wanted_ready_at", data["order"]["wanted_ready_at"])]
        for i, slot in enumerate(data["booked"]):
            dates.extend([(f"booked[{i}].start", slot["start"]), (f"booked[{i}].end", slot["end"])])

        for name, value in dates:
            if value is not None:
                try:
                    datetime.fromisoformat(value)
                except (ValueError, TypeError):
                    raise ValueError(f"Некорректная дата: {name}")

    @staticmethod
    def validate_booked(booked):
        for i, slot in enumerate(booked):
            start = datetime.fromisoformat(slot["start"])
            end = datetime.fromisoformat(slot["end"])
            if end <= start:
                raise ValueError(f"Некорректный занятый слот №{i + 1}")

    @staticmethod
    def validate_overlap_factors(data):
        for item in data:
            count, factor = item["count"], item["factor"]
            if type(count) is not int or count <= 0:
                raise ValueError("Некорректный count")
            if isinstance(factor, bool) or not isinstance(factor, (int, float)) or factor <= 0:
                raise ValueError("Некорректный factor")

    @staticmethod
    def validate_calendar(calendar):
        if not any(day is not None for day in calendar["week"].values()):
            raise ValueError("В календаре нет рабочих дней")