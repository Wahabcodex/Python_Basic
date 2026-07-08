class Employee:
    company = "Microsoft"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")

class programmer:
    company = "google"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary} ")

    def showLanguage(self):
        print(f"The name is {self.name} and the salary is {self.salary} and the language is {self.language}")



a = Employee()
b = programmer()
a