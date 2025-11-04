"""
Ternary Operator
It is a conditional Operator
There is no specific keyword for ternary operators
var = firstvalue If condition is true else secondvalue
"""

print("--------Ternary Operator--------")
a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
min = a if a < b else b
print(min)
