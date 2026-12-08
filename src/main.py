import json
import sys

from modules.validation import Validator
from objects.order import Order
from objects.platform import Platform

if sys.stdin.isatty():
    with open("examples/ex1.input.json", encoding="utf-8") as file:
        data = json.load(file)
else:
    data = json.load(sys.stdin)


Validator.validate(data, "input")
Validator.validate(data["calendar"], "calendar")
Validator.validate(data["order"], "order")

order = Order.create_order(data["order"])
platform = Platform.create_platform(data["calendar"])

print(order.work_minutes)
print(order.wanted_ready_at)

print(platform.week)
print(platform.lunch)