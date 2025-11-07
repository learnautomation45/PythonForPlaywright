class AnimalParent:
    def ap(self):
        print("I am an ap class")

class Animal(AnimalParent):
    name="Monkey"
    def a(self):
        print("I am a Animal parent class")

class Mammal(Animal):
    def b(self):
        print("I am a Mammal child class")

mammal=Mammal()
print("Multi-Level Inheritance")
mammal.a()
mammal.b()
print(mammal.name)
mammal.ap()