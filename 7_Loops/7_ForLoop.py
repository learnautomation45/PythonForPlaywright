"""
Loops are iterative statements
1.For Loop
2.While Loop
"""

print("---For Loop--")
name=input("Enter your name: ")
i=0
for x in name:
    print("The character present at {} index is {}".format(i,x))
    i+=1
print("Out of For Loop")

print("---print a word for 5 times---")
word=input("Enter your word: ")
for i in range(1,6):
    print("Printed word for {} time - {}".format(i,word))
    #i+=1
print("Out of For Loop")


#or range(6) - 0 to 5
for i in range(6):
    print("Printed word for {} time - {}".format(i+1,word))
    #i+=1
print("Out of For Loop")


#print 2,5,8,11...29
for i in range(2,30,3):
    print(i)

#Print table of a number
num = int(input("Enter a number: "))
for i in range(1,11):
    print("{} X {} = {}".format(num,i,num*i))

#calculate sum of numbers present inside list,set,tuple..
list=eval(input("Enter a list: "))
sum=0
for num in list:
    sum+=num
print("Sum is:",sum)


sentence = "My name is bhagya"
for word in sentence.split(" "):
    print(word)