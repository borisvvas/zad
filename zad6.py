s: int = 0
product: int = 1

while True:
        new_num: int = int(input("Enter new number: "))
        if new_num > 0:
            s += new_num
            product *= new_num

        if new_num == -123:
            break
print(f"Sum of numbers: {s}")
print(f"Product of numbers: {product}")