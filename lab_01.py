# number = int(input())
# if number < 1000:
#     print(f"The number: {number} is less than 1000")
# elif number==1000:
#     print(f"The number: {number} is equal to 1000")
# else: number > 1000
# print(f"The number: {number} is greater than 1000")

#for 
# for letter in range(ord('a'),ord('z')+1):
#     print(letter)

# #while
# num=1
# while num < 11:
#     print(num)
#     num+=1
# n = int(input("Enter how many numbers you want to input "))
# max=0
# if n > 5 and n < 20:
#     for i in range(n-1):
#           numbers=int(input({i+1}))
#           if  numbers>max:
#                max=numbers


# print(f"Max number is: {max}")
    
# n = int(input("Enter how many numbers you want to input "))
# sum=0
# if n > 5 and n < 20:
#     for i in range(n-1):
#           numbers=int(input({i+1}))
#           sum+=numbers


# print(f"The sum is: {sum}")

# n = int(input("Enter how many rows you want "))
# for i in range(1,n + 1):
#     print(i*'*')

# for i in range(n - 1, 0,-1):
#     print(i*'*')

n = int(input("Enter a number "))
if n < 2:
    print("You are simple")
else:
    for i in range(2, n):
     if n % i ==0:
        print("The number is not simple")
        break
    else:
        print("The number is  simple")
