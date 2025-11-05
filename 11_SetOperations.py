s1={1,2,1,4}
print(s1)

print()
print("Iterate")
for x in s1:
    print(x)

#del s1[0]#TypeError: 'set' object doesn't support item deletion
#s1[0]="hello"# TypeError: 'set' object does not support item assignment

s1.add(67)
print("s1",s1)

s1.discard(34)
#print(s1*2)#TypeError: unsupported operand type(s) for *: 'set' and 'int'

s2={"Hello"}
#print(s1+s2) TypeError: unsupported operand type(s) for +: 'set' and 'set'

s2=s1.copy()
print("s2",s2)
s2.clear()
print("s2",s2)