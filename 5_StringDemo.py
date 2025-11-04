a="Hello I am new to python"
print(a)

b='I like python programming'
print(b)

print (a+" and " + b)

print(a[0:5])
print(a[0:11:2])
print(a[::2])
"""
reversing a string in python
print(a[::-1])
"""
print()
print("Reversing value of a")
print(a[::-1])
print()

print("Hello, My name is 'bhagya' and I like 'java and python' programming")
a="Hello "\
   "My name is bhagya "\
   "I like \"python\" programming"
print(a)

b="""
Hi,
I am learning "python"
I know "java"
"""
print(b)

'''
commented
print(comment:fgfgfgf)
'''

print()
print("length of the string a")
print(a)
print(len(a))

abc="     Hello Madam How are you                "
print(abc.strip())

print(abc.strip().lower())
print(abc.strip().upper())

b=abc.strip().split(" ")
print(b)
print(b[1])

print("10"+"10") #1010
print("10"*4)    #10101010 - repeates 10 4 times

print("ba"+"na"*2)
print("ca"+"b"*2+"age")

city="hyderabad"
print("Hey, I live in",city)
print("Hey, I am from:"+city)
print("Hey, I am from: "+city)

#Using f-Strings
age=35
id=54.34
print(f"Hey, I live in {city}. My age is {age} and id is {id}")

#format() method
print("Hey, I live in {},My age is {} and id is {}".format(city,age,id))

#Using % formatter
print("Hey, I live in %s,My age is %d and id is %f"%(city,age,id))