class Employee:
    position = "Developer" #This is Class attribute
    salary = 50000
    def __init__(self):
        print("Hello i am a constructor")
    def greet(self):
        print(f"Hello, I am a {self.position} and my salary is {self.salary}")

emp = Employee("John")
emp.position = "manager" # This is object/ instance attribute
emp.salary = 60000 # This is object/ instance attribute
emp.greet()