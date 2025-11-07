print("---------if elif else Statement--------")
marks=int(input("Enter marks: "))
grade=""

if marks == 100:
    grade="A+"
elif 100 > marks >= 70:
    grade="A"
elif 70 > marks >= 60:
    grade="B"
elif 60 > marks >= 50:
    grade="C"
else:
    grade="Failed"

print(grade)