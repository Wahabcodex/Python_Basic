class Employee:
    position = "Developer" #This is Class attribute
    salary = 50000

emp = Employee()
emp.name = "John" # This is object/ instance attribute
print(emp.name,emp.position, emp.salary)

Wahab = Employee()
Wahab.name = "Wahab"
Wahab.position = "Manager"
Wahab.salary = 60000
print(Wahab.name,Wahab.position, Wahab.salary)

# Here name is Object/instance attribute and position and salary are Class attributes. they belong to the class
# instance attribute > class attribute