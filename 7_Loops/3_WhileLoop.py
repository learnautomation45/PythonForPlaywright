"""
Loops are iterative statements
1.For Loop
2.While Loop
"""

print("---While Loop--")
name=input("Enter your name: ")
i=1
while i<=5:
    print("Printing {} for {} time(s)".format(name,i))
    i+=1



n=int(input("Enter n: "))
print(f"Sum of first {n} numbers")
sum=0
while(n>0):
    sum+=n;
    n=n-1
print("Sum is %d"%sum)