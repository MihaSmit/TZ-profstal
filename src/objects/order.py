# Объект заказа
from datetime import datetime

class Order:

    def __init__(self, work_minutes, default_minutes, wanted_ready_at):
        self.work_minutes = work_minutes
        self.default_minutes = default_minutes
        self.wanted_ready_at = wanted_ready_at

    @staticmethod
    def create_order(data):
        wanted = data["wanted_ready_at"]
        if wanted is not None:
            wanted = datetime.fromisoformat(wanted)
        return Order(data["work_minutes"], data["default_minutes"], wanted)
