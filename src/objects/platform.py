# Объект погрузочной площадки
from datetime import time

class Platform:

    week: dict
    lunch: tuple[time, time]

    def __init__(self, week, lunch):
        self.week = week
        self.lunch = lunch

    @staticmethod
    def create_platform(data):
        lunch = tuple(
            time.fromisoformat(value)
            for value in data["lunch"]
        )

        return Platform(
            data["week"],
            lunch
        )