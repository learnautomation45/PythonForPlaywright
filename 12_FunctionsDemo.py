def print_my_name(name):
    print("My name is:",name)
print_my_name("bhagya")
print()

def employement_details(name,salary,organization,isMarried):
    print("Name:",name)
    print("Salary:",salary)
    print("Organization:",organization)
    print("Is Married:",isMarried)
print("With Required Arguments")
employement_details("bhagya",34000,"epam",True)
print()
print("With Keyword Arguments")
employement_details(salary=34000,organization="epam",isMarried=False,name="bhagya")

print()

def student_details(name,school="cambridge"):
    print("Name:{}".format(name))
    print("School:{}".format(school))

print("With Default Arguments")
student_details("mahin")
print()
student_details("jaasritha","kairos")

print()
def variable_arguments(school,*names):
    for name in names:
        print("Name-{}".format(name))
    print("School:{}".format(school))
print("With Variable Length Arguments")
variable_arguments("oxford","jones","priyanka")