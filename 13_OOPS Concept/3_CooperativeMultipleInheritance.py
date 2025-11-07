class Father:
    def skills(self):
        print("Father: Gardening, Cooking")
        super().skills()

class Mother:
    def skills(self):
        print("Mother: Painting, Singing")
        super().skills()

class GrandParent:
    def skills(self):
        print("GrandParent: Storytelling, Wisdom")

class Child(Father, Mother, GrandParent):
    def skills(self):
        print("Child: Gaming, Dancing")
        super().skills()

child = Child()
child.skills()


"""
Output:
--------
Child: Gaming, Dancing
Father: Gardening, Cooking
Mother: Painting, Singing
GrandParent: Storytelling, Wisdom

 Why?
 ----
- Every class in the chain calls super().skills().
- Python uses Method Resolution Order (MRO) to determine the next class.
- The chain flows: Child → Father → Mother → GrandParent → object
- Each class contributes its behavior.

"""