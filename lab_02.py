# въвежда се низ със положителни и отрицателни цели числа, разделят се с интервал,
# принтираме списък с противоположната стойност на всяко число в низа
# numbers_str = input("Въведете числа разделени с интервал: ")
# numbers = numbers_str.split()
# opposite_numbers = [-int(num) for num in numbers]
# print(opposite_numbers)

# програма която получава 2 цели числа,множител и брой, създава се списък с 
# дължина получения вход брой,който съдържа само цели числа които са кратни на дадения множител
# multiplier = int(input("Въведете множител: "))
# count = int(input("Въведете брой числа: "))
# multiples = [multiplier * (i+1) for i in range(count)]
# print(f"Списък с първите {count} числа, кратни на {multiplier}: {multiples}")

# програма която получава списък от цели числа и число n, което премахва толкова на брой числа от списъка (най-малките),
# после се принтират останалите числа, но вече в низ.
# numbers_str = input("Въведете списък от цели числа, разделени с интервал: ")
# nums = [int(x) for x in numbers_str.split()]
# n = int(input("Въведете колко най-малки числа да се премахнат (n): "))
# if n >= len(nums):
#     print("Error: n трябва да бъде по-малко от броя на числата в списъка.")
# else:
# 	smallest = sorted(nums)[:n]
# 	remaining = nums.copy()
# 	for v in smallest:
# 		remaining.remove(v)

# print(','.join(str(x) for x in remaining))

# програма в която се въвежда текс и на негова база се създава речник, за ключове на речника служат символите от текста, стойноста е колко пъти се среща в текста
# text = input("Въведете текст: ")
# char_count = {}
# for char in text:
#     if char in char_count:
#         char_count[char] += 1
#     else:
#         char_count[char] = 1
# print(char_count)

# програма с вход текст
# извежда криптирания текс с ASCII
text = input("Въведете текст за криптиране: ")
encrypted_text = ' '.join(str(ord(char)) for char in text)
print("Криптиран текст:", encrypted_text)

# програма с вход текст
# извежда криптирания текс с цезарово криптиране
text= input("Въведете текст за криптиране: ")
shift = 3
encrypted_text = ''
for char in text:
    if char.isalpha():
        base = ord('A') if char.isupper() else ord('a')
        encrypted_char = chr((ord(char) - base + shift) % 26 + base)
        encrypted_text += encrypted_char
    else:
        encrypted_text += char
print("Криптиран текст:", encrypted_text)

# програма която взима списък от числа и проверява дали всяко число е по-голямо от сумата на всички предходни числа
