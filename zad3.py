
a = float(input("Въведете първото число: "))
b = float(input("Въведете второто число: "))
c = float(input("Въведете третото число (за проверка): "))

low = a if a <= b else b
high = b if a <= b else a

print(f"Интервал: [{low}, {high}]")
if low <= c <= high:
		print(f"Числото {c} e между {low} и {high} (включително).")
else:
		print(f"Числото {c} НЕ e между {low} и {high}.")