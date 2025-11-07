class Practice:
    def __init__(self):
        print("Inside non parameterized constructor")
    def add(self):
        print("Addition of numbers")

a=Practice()
a.add()

print()

class Employee:
    def __init__(self,empid,name,salary):
        self.empid=empid
        self.name=name
        self.salary=salary
    def display(self):
        print("Employee id:",self.empid)
        print("Employee name:",self.name)
        print("Employee salary:",self.salary)
e1=Employee(101,"bhagya",1000)
e1.display()
print()
e2=Employee(102,"Sahitya",2000)
e2.display()