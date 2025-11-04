"""
and - Returns true when both arguments are true
or - Returns true when atleast 1 argument is true
not - returns reverse of argument state
True > False
False > True
"""

print(True and True)
print(1 and 0)
"""
If value x, evaluates false > result is value x
If value x, evaluates true > result is value y
"""
print("-----------------")
print(0 and 20) # value x=0 is false >> result x(0)
print(10 and 20)# value x=10 is true >> result y(20)

print("------------")
# username=input("Enter username: ")
# password=input("Enter password: ")
# if username == "admin" and password == "test":
#     print("Login successful")
# else:
#     print("Login failed")

a=10
print(not a==10)
print(not a!=10)