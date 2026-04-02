"""Arithmetic operators
Assignment operators
Comparison operators
Logical operators
Identity operators
Membership operators
Bitwise operators"""
from platform import AndroidVer

#ARITHMETIC OPERATORS

x=2
y=4
print(x + y) #Add
print(x - y) #Subtract
print(x * y) #Multiply
print(x / y) #Divide
print(x % y) #reminder
print(x ** y) #exponential
print(x // y) #round the result to the nearest whole number


#Assignment operators
x = 10
print(x)

x += 2
print(x)

x -= 4
print(x)

x *= 5
print(x)

x /= 2
print(x)

x **= 2
print(x)

x //= 2
print(x)

#Comparison operators
x=10
y=20

print(x==y)
print(x!=y)
print(x>y)
print(x<y)
print(x>=y)
print(x<=y)

#Logical operators

x = 10
y = 4
print(x==y and x > y)
print(x==y or x > y)

#Identity operators
x = ["Aleena", "stm"]
y = ["Aleena", "stm"]

print(x is y)
print(x is not y)


#Membership operators
x = ["Aleena", "stm"]
y = ["Aleena", "stm"]
print("stm" in x)
print("stm" not in x)


#Bitwise operators
# & And
# | OR
# ~ NOT
# ^ NOR

""" 0 - 00
1 -- 01
2 -- 10
3 -- 11"""

x = 1
y = 3
print(x & y)
print(x | y)
