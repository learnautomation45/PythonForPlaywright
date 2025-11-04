"""
Numeric: int, float, complex
Text:str
boolean:bool
sequence - list, tuple,range
map - dict
set - set, frozenset
binary - bytes,bytearray,memoryview
"""
from operator import truediv

x=10.78
print(type(x))
x=True
print(type(x))
x=[23,"bhagya",23.56]
print(type(x))
print(x[2])
print(x)
x=(45,45,"abc",89.23)
print(type(x))
print(x)
x={23,23,45,56}
print(type(x))
x.add(5)
print(x)
x=frozenset({23,23,45,56})
print(type(x))
print(x)
x=False
print(type(x))
print(x)
x="hello"
print(type(x))
print(x)
x={123:"hi",124:"hello",345:"jiiii"}
print(type(x))
print(x.get(345))
print(x.values())
print(x.keys())
print(x.items())
print(2**4)
print(2*3)
print(50/2)
print(50//2)
