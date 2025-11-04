a=[12,67,89,"hello","ramya",23.56,12,45]
print(a[3])
print(a)

#update
a[2] = "hi"
print(a)

#update using split
print(a[0:4])
a[1:4] = [89,89,"tiger"]
print(a)

del a[1:4]
print(a)

b=[67,12,45,1,67]
b.sort()
print(b)

b.sort(reverse=True)
print(b)

b.append(78)
print(b)