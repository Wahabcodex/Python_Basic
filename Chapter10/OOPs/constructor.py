class Employee:
    language = "Python"
    salary = 1200000 # This is a class attribute

    def getinfo(self): #Self parameter.
        print(f"The Language is: {self.language} and the salary is: {self.salary}") #Method

    def __init__(self, name, salary, language): #dunder init method is a constructor method which id called automatically.
        self.name = name
        self.salary = salary
        self.language = language
        print("This is a constructor method")

    @staticmethod
    def greet(): # greet is a static method
        print("Hello, Welcome to the class")

harry = Employee("Harry",1000000,"JavaScript") # This is an instance attribute
# harry.name = "Harry" # This is an instance attribute
print(harry.name, harry.salary,harry.language)