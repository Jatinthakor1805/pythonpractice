#Loops 
# Create a program to print numbers from 1 to 10 using a loop.
#for i in range (1 , 11):
   # print(i)

#Create a program to print numbers from 10 to 1 in reverse order.
# for i in range(10 , 0 , -1):
#     print(i)

#Create a program to display the multiplication table of a given number.

# num = int(input("Enter a number: "))

# for i in range(1, 11):
#     print(num, "x", i, "=", num * i)

#Create a program to calculate the sum of the first N natural numbers.

# n = int(input("Enter a number: "))
# sum = 0
# for i in range(1, n+1):
#     sum += i
# print("natural number:", sum)

#Create a program to calculate the factorial of a number.
# num = int(input("Enter a number: "))
# factorial = 1
# for i in range(1, num + 1):
#     factorial *= i
# print("Factorial of", num, "is", factorial)

#Create a program to count the number of digits in a given number.
# num = int(input("Enter a number: "))
# count = 0
# while num > 0:
#     num //= 10
#     count += 1  
#     print("Digit count:", count)

#Create a program to find the sum of digits of a number.
# num = input("Enter a number: ")
# sum = 0 
# for digit in num:
#     sum =  sum + int(digit)

#     print("Sum of digits:", sum)

#Create a program to reverse a number using a loop
# num = int(input("Enter a number: "))
# reversed  = 0

# while num > 0:
#     digit = num % 10
#     reversed = reversed * 10 + digit
#     num  //= 10
# print("Reversed number:", reversed)

#Create a program to check whether a number is a palindrome.

# num = int(input("Enter a number: "))
# original = num
# reverse = 0
# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num = num // 10

# if original == reverse:
#         print(original, "is a palindrome. ")
# else: 
#         print(original, "is not a palindrome, ")

#######################Write a program to find the minimum number from the givn three numbers using a nested statement.

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))
 
# if a < b:
#     if a < c:
#         print(a, "is the minimum number:")
#     else:
#         print(c, "is the minimum number:")
# else:
#     if b < c:               
#            print(b, "is the minimum number:")
#     else:
#           print(c, "is the minimum number:")
                  






    





