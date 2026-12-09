# Расчёт длительности заявки
import math

class DurationCalculator:

    @staticmethod
    def get_factor(overlap_factors, concurrent):
        for item in overlap_factors:
            if item["count"] == concurrent:
                return item["factor"]

    @staticmethod
    def calculate_duration(work_minutes, default_minutes, factor):
        return math.floor(work_minutes * factor + default_minutes + 0.5)