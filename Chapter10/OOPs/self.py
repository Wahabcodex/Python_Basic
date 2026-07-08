class Employee:
    language = "Python"
    salary = 1200000 # This is a class attribute

    def getinfo(self): #Self parameter.
        print(f"The Language is: {self.language} and the salary is: {self.salary}") #Method
    @staticmethod
    def greet(): # greet is a static method
        print("Hello, Welcome to the class")


harry = Employee()
harry.language = "JavaScript" # This is an instance attribute
# harry.getinfo()
harry.greet()
Employee.getinfo(harry)