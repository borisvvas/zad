num = int(input("Въведете цяло положително число (5 < num < 15): "))

while not (5 < num < 15):
    num = int(input("Грешка! Въведете отново (5 < num < 15): "))

sum_pos = 0
sum_neg = 0
count_pos = 0
count_neg = 0
count_pos_rem3 = 0
div_3_and_5 = ""

for i in range(num):
    x = int(input(f"Въведете число {i+1}: "))

   
    if x > 0:
        sum_pos += x
        count_pos += 1
        if x % 6 == 3:
            count_pos_rem3 += 1
    elif x < 0:
        sum_neg += x
        count_neg += 1

   
    if x % 15 == 0 and x != 0:
        div_3_and_5 += str(x) + " "


avg_pos = sum_pos / count_pos if count_pos > 0 else 0
avg_neg = sum_neg / count_neg if count_neg > 0 else 0

print("\n--- Резултати ---")
print(f"Средна стойност на положителните: {avg_pos:.2f}")
print(f"Средна стойност на отрицателните: {avg_neg:.2f}")
print(f"Брой положителни: {count_pos}")
print(f"Брой отрицателни: {count_neg}")
print(f"Кратни едновременно на 3 и 5: {div_3_and_5}")
print(f"Брой положителни с остатък 3 при деление на 6: {count_pos_rem3}")
