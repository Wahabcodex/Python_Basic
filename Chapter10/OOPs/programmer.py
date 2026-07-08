class programmer:
    company = "Microsoft"
    def __init__(self, name, Salary,Language,pincode):
        self.name = name
        self.Salary = Salary
        self.Language = Language
        self.pincode = pincode
p =programmer("Abdulwahab",200000, "Python", 123456)
print(p.name, p.Salary,p.Language,p.pincode)
s =programmer("Saifali",200000, "Python", 123456)
print(s.name, s.Salary,s.Language,s.pincode)