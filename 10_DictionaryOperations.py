d1={"Name":"Hasini",
    "Age":19,
    "going_To_School":True}
print(d1)
print()
print("Name is :",d1["Name"])
print("Age is :",d1["Age"])
print("Going to School is :",d1["going_To_School"])
print()
print("Get Keys:")
for key in d1:
    print(key)
print("Second way of getting keys:")
for val in d1.keys():
    print(val)
print()

print("Get values:")
for key in d1:
    print(d1[key])

print()
print("Update values:")
d1["Name"]=input("Enter new name: ")
d1["Age"]=int(input("Enter new age: "))
d1["going_To_School"]=bool(int(input("Enter new going_To_School: ")))
print(d1)

print()
print("Second way of getting values:")
for val in d1.values():
    print(val)

print()
print("Print all key value pairs:")
for item in d1.items():
    print(item)

print()
items1={
        "fruits":["Apples","Orange","Mangoes","Banana"],
        "Total Cost" : 900,
        "Size":"Medium"
       }

print("Second Fruit is: ",items1["fruits"][1])

print()
print("Second set of items:")
items2={
    "location":"Shimla",
    "fruit":{"Name":"Apple",
             "Price":90,
             "Quantity":1
             }
}
print("First way to retrive values: ")
print(items2["fruit"]["Name"])
print(items2["fruit"]["Price"])
print(items2["fruit"]["Quantity"])
print(items2["location"])

print("Second way to retrive values: ",items2.get("fruit").get("Name"))

print("length:", len(items2))
