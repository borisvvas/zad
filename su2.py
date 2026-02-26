# n = int(input("Въведете брой елементи в списъка: "))
# numbers = []

# for i in range(n):
#     num = int(input(f"Въведете елемент {i + 1}: "))
#     numbers.append(num)

# print("Въведеният списък е:", numbers)

# tripple_numbers = [num * 3 for num in numbers]
# print("Списък с умножени по 3 елементи:", tripple_numbers)

# print("Всеки елемент по отделно:")
# for element in  numbers:
#     print(element)

# search= int(input("Въведете число за търсене в списъка:"))
# if search in numbers:
#     print(f"Числото {search} е намерено в списъка.")
# else:
#     print(f"Числото {search} не е намерено в списъка.")

# numbers.sort()
# print("Сортиран спицък: ", numbers)

# max_element=max(numbers)
# print("Най-голямото число в списъка е:", max_element)

# index_delete=int(input("Въведете индекс на елемент за изтриване: "))
# if 0 <= index_delete < len(numbers):
#     deleted_element = numbers.pop(index_delete)
#     print(f"Елементът {deleted_element} на индекс {index_delete} е изтрит.")
# else:
#     print("Невалиден индекс.")

# print("Актуализиран списък:", numbers)

# index_change=int(input("Въведете индекс на елемент за промяна: "))
# new_value=int(input("Въведете новата стойност:"))
# if 0 <index_change <len(numbers):
#     old_value=numbers[index_change]
#     numbers[index_change]=new_value
#     print(f"Елементът {old_value} е променен на {new_value}.")
# else:
#     print("Невалиден индекс.")

# print("Краен списък:", numbers)

# 2

# n = int(input("Въведете брой елементи в списъка: "))
# strings = []

# for i in range(n):
#     string=str(input(f"Въведете низ{i+1}: "))
#     strings.append(string)

# print("Въведеният списък от низове е:", strings)

# longest_string = max(strings, key=len)
# print("Най-дългият низ е:", longest_string)

# search_word=str(input("Въведете низа който търсите: "))
# if search_word in strings:
#     new_word=str(input("Въведете новият низ: " ))
#     index=strings.index(search_word)
#     strings[index]=new_word

# print(f"{search_word} беше заменен с {new_word}")

# delete_word=str(input("Въведете низа който искате да изтриете: "))
# if delete_word in strings:
#     strings.remove(delete_word)
#     print(f"{delete_word} беше изтрит от списъка.")
# else:
#     print(f"{delete_word} не е намерен в списъка.")

# print("Актуализиран списък от низове:", strings)

# insert_word=str(input("Въведете низа който искате да вмъкнете: "))
# insert_index=int(input("Въведете индекс където искате да вмъкнете низа: "))
# if 0 <= insert_index <= len(strings):
#     strings.insert(insert_index, insert_word)
#     print(f"{insert_word} беше вмъкнат на индекс {insert_index}.")
# else:
#     print("Невалиден индекс.")
# print("Актуализиран списък от низове след вмъкване:", strings)

# 3

# m={}

# n=int(input("Въведете броя елементи: "))

# for i in range(n):
#     key=input(f"Въведете ключ {i+1}: ")
#     value=input(f"Въведете стойност за ключ {key}: ")
#     m[key]=value

# print("Въведеният речник е:")
# for k in m:
#     print(f"{k}: {m[k]}")

# search_key=input("Въведете ключ за търсене: ")
# if search_key in m:
#     print(f"Стойността за ключ {search_key} е: {m[search_key]}")
# else:
#     print(f"Ключът {search_key} не е намерен в речника.")

# change_key= input("Въведете ключ, чиято стойност да бъде променета: ")
# if change_key in m:
#     new_value=int(input("Въведете новата стойност: "))
#     old_value=m[change_key]
#     m[change_key]=new_value
#     print(f"Стойността за ключ {change_key} беше променена от {old_value} на {new_value}.")
# else:
#     print(f"Ключът {change_key} не е намерен в речника.")
    
# print("Актуализиран речник:")
# for k in m:
#     print(f"{k}: {m[k]}")

# delete_key=input("Въведете ключ за изтриване: ")
# if delete_key in m:
#     del m[delete_key]
#     print(f"Ключът {delete_key} беше изтрит от речника.")
# else:
#     print(f"Ключът {delete_key} не е намерен в речника.")

# print("Краен речник:")
# for k in m: 
#     print(f"{k}: {m[k]}")

# sorted_keys=sorted(m.keys())

# print("Речник със сортирани ключове:")
# for k in sorted_keys:
#     print(f"{k}: {m[k]}")

# print("Краен речник:")
# for k in m:
#     print(f"{k}: {m[k]}")

# 4

m1=int(input("Въведете първият брой множители: "))
set1=set()
for i in range(m1):
    num=int(input(f"Въведете число за първитя множител {i+1}: "))
    set1.add(num)

m2=int(input("Въведете вторият брой множители: "))
set2=set()
for i in range(m2):
    num=int(input(f"Въведете число за втория множител {i+1}: "))
    set2.add(num)

print("Първи множител:", set1)
print("Първи множител:", set2)

print("Размер на първият множител:", len(set1))
print("Размер на втория множител:", len(set2))

union_Set=set1.union(set2)
print("Обединение на двата множителя:",union_Set)

difference_Set=set1.difference(set2)
print("Разлика на първия множител спрямо втория:", difference_Set)

intersection_Set=set1.intersection(set2)
print("Пресечна точка на двата множителя:", intersection_Set)

remove_element=int(input("Въведете елемент за премахване от първия множител: "))
if remove_element in set1:
    set1.remove(remove_element)
    print(f"Елементът {remove_element} беше премахнат от първия множител.")
else:
    print(f"Елементът {remove_element} не е намерен в първия множител.")

clear_choice=input("Искате ли да изчистите множителите ? (да/не): ")
if clear_choice.lower() == 'да':
    set1.clear()
    set2.clear()
    print("Множителите бяха изчистени.")
print("Краен първи множител:", set1)
print("Краен втори множител:", set2)