
import json
import sys
from datetime import datetime, time

from modules.validation import Validator
from modules.calendar import Calendar
from modules.scheduler import Scheduler
from objects.order import Order
from objects.platform import Platform


def main():
    try:
        # Чтение JSON
        if sys.stdin.isatty():
            with open("examples/ex1.input.json", encoding="utf-8") as file:
                data = json.load(file)
        else:
            data = json.load(sys.stdin)

        # Валидация
        Validator.validate(data, "input")
        for section in ("calendar", "order"):
            Validator.validate(data[section], section)

        Validator.validate_order(data["order"])
        Validator.validate_dates(data)
        Validator.validate_booked(data["booked"])
        Validator.validate_overlap_factors(data["overlap_factors"])
        Validator.validate_calendar(data["calendar"])

        # Создание объектов
        order = Order.create_order(data["order"])
        calendar_data = data["calendar"]
        lunch = tuple(time.fromisoformat(v) for v in calendar_data["lunch"])
        calendar = Calendar(calendar_data["week"], lunch)
        platforms = [Platform.create_platform(data["booked"])]

        # Расчёт расписания
        scheduler = Scheduler(calendar, platforms, data["overlap_factors"])
        result = scheduler.schedule(datetime.fromisoformat(data["now"]), order)

        # Вывод JSON
        result["start"] = result["start"].isoformat(timespec="minutes")
        result["end"] = result["end"].isoformat(timespec="minutes")
        print(json.dumps(result, ensure_ascii=False))

    except (ValueError, KeyError, TypeError, OSError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
