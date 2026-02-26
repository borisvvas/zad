import math
average_speed = float(input())
liters_per_100km = float(input())

distance= 384400 * 2
time_stay= 3

travel_time=distance / average_speed
total_time = math.ceil(travel_time + time_stay)
total_fuel= (distance * liters_per_100km) / 100

print(total_time)
print(f"{total_fuel:.0f}")