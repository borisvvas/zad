sweet_type = input()
count = int(input())
day = int(input())

price = 0.0

if day <= 15:
    if sweet_type == "Cake":
        price = 24
    elif sweet_type == "Souffle":
        price = 6.66
    elif sweet_type == "Baklava":
        price = 12.60
    
else:
    if sweet_type == "Cake":
        price = 28.70
    elif sweet_type == "Souffle":
        price = 9.80
    elif sweet_type == "Baklava":
        price = 16.98

total_sum = price * count

if day <= 22:
    if 100 <= total_sum <= 200:
        total_sum *= 0.85
    elif total_sum > 200:
        total_sum *= 0.75

if day <= 15:
    total_sum *= 0.90

print(f"{total_sum:.2f}")