"""
The else block after a for loop runs only if the loop completes normally
— that is, without encountering a break statement.

The else block is useful when:
1.You want to confirm that no break occurs.
2.You're searching for something and want to report if it wasn't found

"""

cart=[20,10,40,50,550]
print("Scenario 1.You want to confirm that no break occurs.")
for item in cart:
    if item > 500:
        print("This item is not allowed")
        break
    print(item)
else:
 print("All items are successfully processed..")

print()

cart=[20,10,600,40,50,550]
print("Scenario 2.You're searching for something and want to report if it wasn't found")
for item in cart:
    if item == 999:
        print("This item is found")
        break
else:
 print("Item is not found.")