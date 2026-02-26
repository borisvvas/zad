number= int(input("Enter a 5 digit number: "))
sum=0
mult=1
while len(str(number))!=5:
    print("The number is not 5 digit, please enter again.")
    number= int(input("Enter a 5 digit number: "))

for i in range(len(str(number))):
    digit= number%10
    sum+=digit
    mult*=digit
    number//=10
    if number==0:
        break
print(f"The sum of the digits is: {sum}")
print(f"The multiplication of the digits is: {mult}")