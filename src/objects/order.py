# Объект заказа
from datetime import datetime

class Order:

    work_minutes: int
    default_minutes: int
    wanted_ready_at: datetime | None

    def __init__(self, work_minutes, default_minutes, wanted_ready_at):
        self.work_minutes = work_minutes
        self.default_minutes = default_minutes
        self.wanted_ready_at = wanted_ready_at

    @staticmethod
    def create_order(data):
        wanted_ready_at = data["wanted_ready_at"]

        if wanted_ready_at is not None:
            wanted_ready_at = datetime.fromisoformat(wanted_ready_at)

        return Order(
            data["work_minutes"],
            data["default_minutes"],
            wanted_ready_at
        )