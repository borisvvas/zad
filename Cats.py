cats_count = int(input())

group1 = 0
group2 = 0
group3 = 0
total_food_grams = 0

for _ in range(cats_count):
    grams = float(input())
    total_food_grams += grams

    if 100 <= grams < 200:
        group1 += 1
    elif 200 <= grams < 300:
        group2 += 1
    elif 300 <= grams < 400:
        group3 += 1

total_price = (total_food_grams / 1000) * 12.45

print(f"Group 1: {group1} cats.")
print(f"Group 2: {group2} cats.")   
print(f"Group 3: {group3} cats.")
print(f"Price for food per day: {total_price:.2f} lv.")

    