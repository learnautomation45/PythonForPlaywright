print("---------Nested If Statement--------")
marks=int(input("Enter marks: "))
section=input("Enter section: ")
grade=""

if marks == 100:
    grade="A+"
    if section == "A":
        print("Brilliant Student")
    elif section == "B":
        print("Improving Student")
    elif section == "C":
        print("Highly Improving Student")
elif 100 > marks >= 70:
    grade="A"
    if section == "A":
        print("Average Student")
    elif section == "B":
        print("Need Improvement Student")
    elif section == "C":
        print("Improving Student")
elif 70 > marks >= 60:
    grade="B"
elif 60 > marks >= 50:
    grade="C"
else:
    grade="Failed"

print("Grade is:",grade)