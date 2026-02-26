n=int(input("Въведете колко числа ще въвеждате: "))
for i in range(n):
    a=int(input(f"Въведете число: "))
    b=int(input(f"Въведете число степен: "))
print(f"{a} на степен {b} е: {a**b}")