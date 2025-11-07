class Human:
    eyes="blue"
    ears="red"
    nose="small"

    def eyes_functions(self,color):
        print("Function for seeing and color is - {}".format(color))

    def ears_functions(self,color):
        print("Function for hearing and color is - {}".format(color))

    def nose_functions(self, size):
        print("Function for smelling and size is - {}".format(size))


h1 = Human()
print("Human H1 Object")
h1.eyes_functions("blue")
h1.ears_functions("black")
h1.nose_functions("large")

print()
print("Human H2 Object")
h2 = Human()
h1.eyes_functions("black")
h1.ears_functions("brown")
h1.nose_functions("small")
