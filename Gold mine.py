locations_count = int(input())

for _ in range(locations_count):
    expected_avg_gold = float(input())
    days_at_locations = int(input())

    total_gold = 0

    for _ in range(days_at_locations):
        daily_yeld = float(input())
        total_gold += daily_yeld

    actual_avg_gold = total_gold / days_at_locations

    if actual_avg_gold >= expected_avg_gold:
         print(f"Good job! Average gold per day: {actual_avg_gold:.2f}.")
    else:
         diff = expected_avg_gold - actual_avg_gold
         print(f"You need {diff:.2f} gold.")