# планировщик
class Scheduler:

    def __init__(self, calendar, booked, duration_calculator):
        pass

    def schedule(self, now, order):
        pass

    def find_start_time(self, now, wanted_ready_at, order):
        pass

    def calculate_end_time(self, start, order):
        pass

    def calculate_late_minutes(self, end, wanted_ready_at):
        pass

    def create_result(self, start, end, concurrent, duration_minutes, late_minutes):
        pass
