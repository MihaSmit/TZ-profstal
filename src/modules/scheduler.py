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

class ScheduleResult:

    def __init__(self, start, end, concurrent, duration_minutes, late_minutes):
        self.start = start
        self.end = end
        self.concurrent = concurrent
        self.duration_minutes = duration_minutes
        self.late_minutes = late_minutes

    def to_dict(self):
        pass

    def to_json(self):
        pass