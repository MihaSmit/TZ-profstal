# Объект погрузочной площадки
from modules.booked import Booked

class Platform:

    def __init__(self, booked):
        self.booked = booked

    @staticmethod
    def create_platform(data):
        return Platform(Booked.create_booked(data))
