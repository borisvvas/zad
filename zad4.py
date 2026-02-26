a = int(input("Въведете първото число: "))
b = int(input("Въведете второто число: "))

sum=0
count=0
start=(min(a,b))
end=(max(a,b))

for i in range (start,end+1):
    sum+=i
    count+=1

print(f"Сумата на числата от {start} до {end} е: {sum}")
print(f"Броят на числата от {start} до {end} е: {count}")   