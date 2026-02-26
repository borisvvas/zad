#1 да се създаде програма която взима списък от числа и проверява дали всяко число е по голямо от сумата на всички предходни числа.
# def check_greater_than_sum(numbers):   
#     sum_previous = 0
#     for i, num in enumerate(numbers):
#         if num > sum_previous:
#             print(f"Число {num} (позиция {i}): ДА, е по-голямо от сумата на предходните ({sum_previous})")
#         else:
#             print(f"Число {num} (позиция {i}): НЕ, не е по-голямо от сумата на предходните ({sum_previous})")
#         sum_previous += num


# numbers_str = input("Въведете списък от числа, разделени с интервал: ")
# numbers = [int(x) for x in numbers_str.split()]
# check_greater_than_sum(numbers)

# 2 напишете функция която взема сортиран списък от числа и връща медианата. Ако числото е дроб, то трябва да се закръгли до най близкката десета.
# def calculate_median(sorted_numbers):
#     n = len(sorted_numbers)
#     if n%2 ==1:
#         median= sorted_numbers[n//2]
#     else:
#         median= (sorted_numbers[n//2 -1] + sorted_numbers[n//2])/2
#         return round (median,1)
#     return median
# numbers_str = input("Въведете сортиран списък от числа, разделени с интервал: ")
# numbers = [int(x) for x in numbers_str.split()]
# median = calculate_median(numbers)
# print(f"Медианата е: {median}")

# 3 напишете функция която взема речник с имената на ценни предмети и стойностите им и връща името на най-ценния прдмет.
def find_valuable_item(items):
    if not items:
        return None
    most_valuable = max(items, key=items.get)
    return most_valuable
items = {"картина": 1500, "антикварна ваза": 3000, "скъпоценен камък": 5000}
most_valuable_item = find_valuable_item(items)
if most_valuable_item:
    print(f"Най-ценният предмет е: {most_valuable_item} със стойност {items[most_valuable_item]}")
else:
    print("Речникът е празен.")

# 4 Напишете функция, която приема списък от числа и връща две числа, чиято абсолютна разлика е минимална. Двойката числа трябва да се върне като списък, сортиран  във възходящ ред.
# def find_min_difference_pair(numbers):
   
#     if len(numbers) < 2:
#         return None
    
#     sorted_nums = sorted(numbers)
#     min_diff = float('inf')
#     pair = None
    
#     for i in range(len(sorted_nums) - 1):
#         diff = sorted_nums[i + 1] - sorted_nums[i]
#         if diff < min_diff:
#             min_diff = diff
#             pair = [sorted_nums[i], sorted_nums[i + 1]]
    
#     return pair

# numbers_str = input("Въведете списък от числа, разделени с интервал: ")
# numbers = [int(x) for x in numbers_str.split()]
# result = find_min_difference_pair(numbers)
# if result:
#     print(f"Двойката числа с минимална разлика е: {result} (разлика: {result[1] - result[0]})")
# else:
#     print("Списъкът трябва да съдържа поне две числа.")

# 5 Напишете функция която взема три числа: ширината и виочината на правоъгълника и радиуса на кръга и връща True, ако правоъгълника може да се побере в кръга.

# def rectangle_circle_fit(width, height, radius):
#     diagonal = (width**2 + height**2)**0.5
#     return diagonal <= 2 * radius
# width = float(input("Въведете ширината на правоъгълника: "))
# height = float(input("Въведете височината на правоъгълника: "))
# radius = float(input("Въведете радиуса на кръгчето"))
# if rectangle_circle_fit(width, height, radius):
#     print("The rectangle can fit in the circle")
# else:
#     print("The rectangle cant fit in the circle :(")

# 6 функция която взема списък с  имена на плодове, разделя тези думи на половина и ги сортира по азбучен ред. Извежда се резултата
# def split_and_sort_fruits(fruits):
#     mid = len(fruits) // 2
#     first_half = sorted(fruits[:mid])
#     second_half = sorted(fruits[mid:])
#     return first_half, second_half
# fruits_str = input("Въведете списък от плодове, разделени с интервал: ")
# fruits = fruits_str.split()
# first_half, second_half = split_and_sort_fruits(fruits)
# print("Първа половина сортирана:", first_half)
# print("Втора половина сортирана:", second_half)

#  7 напишете функция, която получава списък на всички естествени делители на цяло число.
# def natural_divisors(n):
#     divisors = [i for i in range(1, n + 1) if n % i == 0]
#     return divisors
# number = int(input("Въведете цяло число:"))
# divisors= natural_divisors(number)
# print(f"Естествени делители на {number} са: {divisors}")

# 8 напишете функция коятовръща всички неуникални елементи от редицата
def find_nonUnique(sequence):
    non_unique = []
    seen = set()
    for item in sequence:
        if item in seen and item not in non_unique:
            non_unique.append(item)
        else:
            seen.add(item)
    return non_unique
seq_str = input("Въведете редица от елементи, разделени с интервал: ")
seq = seq_str.split()
non_unique_elements = find_nonUnique(seq)
print("Неуникални елементи:", non_unique_elements)



# 9 


Student = namedtuple("Student", ["name", "age", "grade", "city"])

students = (
    Student("Иван", 20, 5.50, "София"),
    Student("Мария", 22, 4.80, "Пловдив"),
    Student("Георги", 19, 5.20, "Варна"),
    Student("Деси", 21, 5.60, "Бургас"),
    Student("Петър", 20, 4.50, "София"),
    Student("Анна", 23, 5.90, "Русе"),
    Student("Калоян", 22, 5.00, "Велико Търново")
)

def good_students(students_tuple):
    
    avg_grade = sum(s.grade for s in students_tuple) / len(students_tuple)
       
    good = [s.name for s in students_tuple if s.grade >= avg_grade]

    names_str = ", ".join(good)
    print(f"Студентите ({names_str}) се справят добре този семестър!")
    print(f"Средна оценка: {avg_grade:.2f}")

    return good

good_students(students)