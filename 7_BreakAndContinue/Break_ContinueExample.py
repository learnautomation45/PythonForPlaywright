print("Break Example")
for i in range(10):
    if i==7:
        print("Executing break statement at:",i)
        break
    print(f"Value is {i}")
print("Out of for loop")

print("Continue Example 1 - Printing Odd Numbers")
for i in range(10):
   if i%2==0:
       continue
   print(f"{i} is an odd number")
print("Out of for loop")

print("Continue Example 2")
for i in range(10):
    if i==7:
        print("Executing break statement at:",i)
        break
    elif i==5:
        continue
    print(f"Value is {i}")
print("Out of for loop")
