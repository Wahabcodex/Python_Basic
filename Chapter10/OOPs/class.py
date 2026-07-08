class Employee:
    name = "Abdulwahab"
    Salary = 10000 # this is a class attribute
    position = "Software Engineer"

# obj = Employee()
# print(obj.name) #this is an instance attribute
# print(obj.Salary)
# print(obj.position)
# # another way to create an object and assign values to its attributes
# obj1 = Employee()
# obj1.name = "John"
# print(obj1.name)

    def __init__(self):
        self.name = "Abdulwahab"
        self.salary = 10000
        self.position = "Software Engineer"
obj = Employee()
print(obj.name)
print(obj.salary)
print(obj.position)
