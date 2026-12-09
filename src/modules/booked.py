# Хранилище занятых временных слотов
from datetime import datetime


class Booked:
    def __init__(self, booked):
        self.slots = booked

    # Найти пересекающиеся слоты
    def get_overlapping_slots(self, start: datetime, end: datetime):
        return [
            slot for slot in self.slots
            if slot["start"] < end and slot["end"] > start
        ]

    # Посчитать активные заявки
    def get_concurrent_count(self, moment: datetime):
        return sum(
            slot["start"] <= moment < slot["end"]
            for slot in self.slots
        )

    @staticmethod
    def create_booked(data):
        slots = [
            {
                "start": datetime.fromisoformat(slot["start"]),
                "end": datetime.fromisoformat(slot["end"])
            }
            for slot in data
        ]
        return Booked(slots)
