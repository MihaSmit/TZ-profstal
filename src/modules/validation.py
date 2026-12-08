class Validator:

    SCHEMA = {
        "input": ("now", "calendar", "overlap_factors", "booked", "order"),
        "calendar": ("week", "lunch"),
        "order": ("work_minutes", "default_minutes", "wanted_ready_at")
    }

    @staticmethod
    def validate(data, schema_name):
        if not isinstance(data, dict):
            raise ValueError("Входные данные должны быть JSON-объектом")

        fields = Validator.SCHEMA.get(schema_name)

        if fields is None:
            raise ValueError(f"Неизвестная схема: {schema_name}")

        for field in fields:
            if field not in data:
                raise ValueError(
                    f"В разделе {schema_name} отсутствует поле {field}"
                )