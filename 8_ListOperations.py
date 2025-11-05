"""
1.Repetition
2.Concatenation
3.Iteration
4.length
5.membership
"""

l1=[1,2,3]

#Repetition
l1=l1*2
print("Repetition:",l1)
l2=[4,5,6]

#Concatenation
l3=l1+l2
print("Concatenation:",l3)

#Membership
print("Membership:4 - ",4 in l1)
print("Membership:3 - ",3 in l1)
print("Membership:4 - ",4 not in l1)

#Iteration
print("Iteration")
for x in l2:
    print(x)

#length
print("Length of l3 list is: ",len(l3))

#Max value
print("Max Value:",max(l3))

#Min value
print("Min Value:",min(l3))

str="hello world"
print("Converting string to list",list(str))