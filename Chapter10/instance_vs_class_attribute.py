class Employee:
    position = "Developer" #This is Class attribute
    salary = 50000

emp = Employee()
emp.position = "manager" # This is object/ instance attribute
print(emp.position, emp.salary)
