class Animal:
    name="Monkey"
    def a(self):
        print("I am a Animal parent class")

class Mammal(Animal):
    def b(self):
        print("I am a Mammal child class")

mammal=Mammal()
mammal.a()
mammal.b()
print(mammal.name)




