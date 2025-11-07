class Mother:
    def skills(self):
        print("Mother: Painting,Singing")

class Father:
    def skills(self):
        print("Father: Gardening,Cooking")

class Child(Father,Mother):
   def skills(self):
        print("Child: Gaming,Dancing")
        super().skills()

child=Child()
print("Multiple Inheritance")
child.skills()

"""
Output:
-------
Child: Gaming, Dancing
Father: Gardening, Cooking

Why?
-----
- Child inherits from Father and Mother.
- super().skills() in Child calls the next class in MRO(Method Resolution Order), which is Father.
- Father.skills() does not call super(), so the chain stops there.
- Mother.skills() is never called.
"""