"""
# This is a simple practice question in Python

print("Hello, World!")


#Take name from user and print it 

name = input("Enter your name: ")
print("Your name is :", name)


#Take two numbers and print addition 

num1 = int(input("Enter First Number:"))
num2 = int(input("Enter Second Number:"))

sum = num1 + num2
print("Addition of Two Numbers is :", sum)

# Take city name and print a welcome message

city = input("Enter your city name: ")
print("Welcome to ", city , name)


'''
create variable for your:

- Name 
- Age
- City
- College Name

'''

name = "Jatin Thakor"
age = 20
city = "Ahemdabad"
college_name = "Gandhinagar University"

print("Name:", name)
print("Age:", age)
print("City:", city)
print("College Name:", college_name)

"""
#Homework for Students

"""
  Task 1:
  
  Take tow numbers from user and print:
    - Addition  
    - Subtraction
    - Multiplication

    Task 2:
Create a variable for:
    - Name
    - Age       
    -salary
    -isEmployee
print their data types.

    Task 3:
    Make student registraton Form Using input().
    Fileds:
    - Name
    - Age           
    - City
    - Course

"""

# Task 1
'''
Take Two numbers from user and print:
    - Addition  
    - Subtraction
    - Multiplication

'''
num1 =  int(input("Enter First Number:"))
num2 = int(input("Enter Second Number:"))

print("Addition of Two Numbers is :", num1 + num2)
print("Subtraction of Two Numbers is :", num1 - num2)
print("Multiplication of Two Numbers is :", num1 * num2)



'''
Task 2:
Create a variable for:
    - Name
    - Age       
    -salary
    -isEmployee
print their data types.

'''

name = "Bhavna"
age = 25
salary = 25000.50
isemployee = True

print("Name:",  type(name))
print("Age:", type(age))
print("Salary:", type(salary))
print("Is Employee:", type(isemployee))


'''
Task 3:
    Make student registraton Form Using input().
    Fileds:
    - Name
    - Age           
    - City
    - Course
'''
name = input("Enter Your Name:  ")
age = int(input("Enter Your Age: "))
city = input("Enter Your City: ")
course = input("Enter Your Course: ")

print("Student Registration Form")
print("Name:", name)
print("Age:", age)
print("City:", city)    
print("Course:", course)

print("*\n**\n***\n**\n*")
