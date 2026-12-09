
# Планировщик
from datetime import datetime

from modules.calendar import Calendar
from modules.duration import DurationCalculator
from objects.platform import Platform
from objects.order import Order


class Scheduler:

    calendar: Calendar
    platforms: list[Platform]
    overlap_factors: list[dict]

    def __init__(self, calendar, platforms, overlap_factors):
        self.calendar = calendar
        self.platforms = platforms
        self.overlap_factors = overlap_factors

    # Выбрать площадку, где заказ будет готов раньше
    def schedule(self, now: datetime, order: Order):
        best_result = None

        for platform in self.platforms:
            result = self.schedule_platform(now, order, platform)
            if best_result is None or result["end"] < best_result["end"]:
                best_result = result

        return best_result

    # Найти время начала заявки
    def find_start_time(self, now, wanted_ready_at, duration):
        if wanted_ready_at is None:
            return self.calendar.get_next_working_time(now)

        start = self.calendar.subtract_working_minutes(wanted_ready_at, duration)
        return self.calendar.get_next_working_time(now) if start < now else start

    # Максимальное количество одновременно выполняемых заявок
    def get_max_concurrent_count(self, platform, start, end):
        booked = platform.booked
        maximum = booked.get_concurrent_count(start) + 1

        for slot in booked.get_overlapping_slots(start, end):
            moment = slot["start"]
            if start <= moment < end:
                maximum = max(maximum, booked.get_concurrent_count(moment) + 1)

        return maximum

    # Рассчитать длительность с учётом параллельных заявок
    def calculate_duration(self, platform, order, start, end):
        concurrent = self.get_max_concurrent_count(platform, start, end)
        factor = DurationCalculator.get_factor(self.overlap_factors, concurrent)
        duration = DurationCalculator.calculate_duration(
            order.work_minutes, order.default_minutes, factor
        )
        return concurrent, duration

    # Рассчитать расписание для одной площадки
    def schedule_platform(self, now, order, platform):
        duration = DurationCalculator.calculate_duration(
            order.work_minutes,
            order.default_minutes,
            DurationCalculator.get_factor(self.overlap_factors, 1)
        )

        while True:
            start = self.find_start_time(now, order.wanted_ready_at, duration)
            end = self.calendar.add_working_minutes(start, duration)
            concurrent, new_duration = self.calculate_duration(platform, order, start, end)

            if new_duration == duration:
                break
            duration = new_duration

        wanted = order.wanted_ready_at
        late = max(0, int((end - wanted).total_seconds() / 60)) if wanted else None

        return {
            "start": start,
            "end": end,
            "concurrent": concurrent,
            "duration_minutes": duration,
            "late_minutes": late
        }
