class AnimalParent:
    def ap(self):
        print("I am an ap parent class")

class Animal(AnimalParent):
    name="Monkey"
    def a(self):
        print("I am a Animal parent class")

class Mammal(Animal,AnimalParent):
    def b(self):
        print("I am a Mammal child class")

mammal=Mammal()
print("Multiple Inheritance")
mammal.b()
mammal.a()
mammal.ap()