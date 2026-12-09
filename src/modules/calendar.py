
# Работа с рабочим расписанием площадки
from datetime import date, datetime, time, timedelta


class Calendar:
    def __init__(self, week, lunch):
        self.week = week
        self.lunch = lunch

    # Рабочий ли день
    def is_working_day(self, date: date):
        return self.week[date.strftime("%a").lower()] is not None

    # Время начала и окончания смены
    def get_working_hours(self, date: date):
        return self.week[date.strftime("%a").lower()]

    # Попадает ли время на обед
    def is_lunch_time(self, moment: datetime):
        return self.lunch[0] <= moment.time() < self.lunch[1]

    # Найти ближайшее рабочее время
    def get_next_working_time(self, moment: datetime):
        while True:
            if not self.is_working_day(moment.date()):
                moment = datetime.combine(moment.date() + timedelta(days=1), time())
                continue

            hours = self.get_working_hours(moment.date())
            start, end = map(time.fromisoformat, hours)

            if moment.time() < start:
                return datetime.combine(moment.date(), start)

            if moment.time() >= end:
                moment = datetime.combine(moment.date() + timedelta(days=1), time())
                continue

            if self.is_lunch_time(moment):
                return datetime.combine(moment.date(), self.lunch[1])

            return moment

    # Отнять рабочие минуты
    def subtract_working_minutes(self, moment: datetime, minutes: int):
        remaining = minutes

        while remaining > 0:
            if not self.is_working_day(moment.date()):
                moment = datetime.combine(moment.date() - timedelta(days=1), time(23, 59))
                continue

            start, end = (
                datetime.combine(moment.date(), time.fromisoformat(value))
                for value in self.get_working_hours(moment.date())
            )
            lunch_start, lunch_end = (
                datetime.combine(moment.date(), value) for value in self.lunch
            )

            moment = min(moment, end)

            if moment <= start:
                moment = datetime.combine(moment.date() - timedelta(days=1), time(23, 59))
                continue

            if moment > lunch_end:
                segment_start = max(start, lunch_end)
            elif moment > lunch_start:
                moment = lunch_start
                continue
            else:
                segment_start = start

            available = int((moment - segment_start).total_seconds() / 60)

            if remaining <= available:
                return moment - timedelta(minutes=remaining)

            remaining -= available
            moment = segment_start

        return moment

    # Прибавить рабочие минуты
    def add_working_minutes(self, moment: datetime, minutes: int):
        remaining = minutes

        while remaining > 0:
            moment = self.get_next_working_time(moment)
            end = datetime.combine(
                moment.date(),
                time.fromisoformat(self.get_working_hours(moment.date())[1])
            )
            lunch_start, lunch_end = (datetime.combine(moment.date(), value) for value in self.lunch)

            segment_end = min(end, lunch_start) if moment < lunch_start else end
            available = int((segment_end - moment).total_seconds() / 60)

            if remaining <= available:
                return moment + timedelta(minutes=remaining)

            remaining -= available
            moment = lunch_end if segment_end == lunch_start else segment_end

        return moment
