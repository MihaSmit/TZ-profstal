#хранилище занятых временных слотов
from datetime import datetime

class Booked:

    slots: list

    def __init__(self, booked):
        self.slots = booked

    def get_overlapping_slots(self, start: datetime, end: datetime):
        pass

    def get_concurrent_count(self, moment: datetime):
        pass

    def get_time_boundaries(self, start: datetime, end: datetime):
        pass