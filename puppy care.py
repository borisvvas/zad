bought_food_kg = int(input())
total_food_grams = bought_food_kg * 1000

eaten_food_grams = 0

while True:
    command = input()
    if command == "Adopted":
        break
    grams_per_meal = int(command)
    eaten_food_grams += grams_per_meal

diff = abs(total_food_grams - eaten_food_grams)

if total_food_grams >= eaten_food_grams:
    print(f"Food is enough! Leftovers: {diff} grams.")
else:
    print(f"Food is not enough. You need {diff} grams more.")