t1=(1,"Rahul",3,23.56,False)

#t1.append(4) -append not possible - AttributeError: 'tuple' object has no attribute 'append'

#t1[2] = 4 - TypeError: 'tuple' object does not support item assignment

#del t1[1] - TypeError: 'tuple' object doesn't support item deletion

print("Iteration")
for num in t1:
    print(num)

print("Repetition")
print(t1*2) #(1, 'Rahul', 3, 23.56, False, 1, 'Rahul', 3, 23.56, False)

print("Concatenation")
t2 = (4,7,8)
print(t1+t2)

print("Membership")
print('Rahul' in t2)
print('Rahul' not in t2)

print("length",len(t1))

print("slicing")
print(t1[0:])
print(t1[:])
print(t1[1:4])
print(t1[:2])