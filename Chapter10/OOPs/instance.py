class Employee:
    language = "Python"
    salary = 1200000 # This is a class attribute

harry = Employee()
harry.language = "JavaScript" # This is an instance attribute
print(harry.language, harry.salary)