import math

planned_processors = int(input())
employees = int(input())
working_days = int(input())

total_hours = employees * working_days * 8
made_processors = math.floor(total_hours /3)

diff_processors = abs(made_processors - planned_processors)
money = diff_processors * 110.10

if made_processors >= planned_processors:
    print(f"Profit: -> {money:.2f} BGN")
else:
    print(f"Losses: -> {money:.2f} BGN")