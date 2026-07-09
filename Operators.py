#Operators in Python + Type Casting + Constructor Functions + id() and type()

#Task 1: operators in Python
# num1 = 18
# num2 = 30

# #Arithmetic Operators
# print(num1 + num2) #Addition
# print(num1 - num2) # Subtraction
# print(num1 * num2) #Multiplication
# print(num1 / num2) #Division
# print(num1 % num2) #Modulus
# print(num1 ** num2) #Exponentiation


#Task 2: Assignment Operators
#assignment operators step-by-step kaam karte hain.
# num1 = 4
# num1 += 5
# num1 -= 6
# num1 *= 7
# num1 /= 8
# print(num1)

# #Task 3: Comparison Operators
# print(1 == 2) #Equal to
# print(1 != 1) #Not Equal to
# print(10 > 11) #Greater than
# print(10 < 20) #Less than
# print(10 >= 9) #Greater than or Equal to
# print(10 <= 8) #Less than or Equal to


#Task 4: Logical Operators

# a = 10
# b = 20

# print(a > 15 and b < 10) #Logical AND
# print(a > 11 or b < 20) #Logical OR
# print(not(a > 15 and b < 8)) #Logical NOT


###### Types of Type Casting
#1. Implicit Type Casting
#2. Explicit Type Casting

#### 1. Implicit Type Casting:
     #Python automatically converts datatype.

# a = 10
# b = 20.5
# c = a + b
# print(c)
# print(type(c)) #Output: <class 'float'>

### 2. Explicit Type Casting:
      #Programmer manually converts datatype.

# print(int(10.5)) #Output: 10
# print(float(10)) #Output: 10.0
# print(str(10)) #Output: '10'
# print(bool(0)) #Output: False
# print(bool(1)) #Output: True

# a = "100"

# b = float(a)

# print(b)
# print(type(b))

####  Type Casting
# num = "50"

# converted = int(num)

# print(converted + 10)

###  Check Memory Address
#a = [1, 2, 3]

#print(id(a))

'''
Difficult Python Operator Precedence Questions
'''
#Q=1:
print(10 + 5 * 2 > 18 and not False)
  #True

#Q=2:
print((10 > 5 or 5 > 10) and not(3 == 3))
  #False

#Q=3:
print(2 ** 3 ** 2)
  #512

#Q=4: 
print(not True or False and True)
 #false

 #Q=5:
print(5 + 2 * 3 == 11 and 10 // 3 == 3)
  #True
 
