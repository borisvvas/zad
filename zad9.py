n = int(input("Въведи 6-цифрено число: "))

r = 0
while n > 0:
    r = r * 10 + n % 10
    n //= 10

print(r)
