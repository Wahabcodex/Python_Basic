#Average of 3 numbers without Function
a = int(input("Enter a Number: "))
b = int(input("Enter a Number: "))
c = int(input("Enter a Number: "))

Average = ( a + b + c) / 3

print("Average :", Average)

# Average of 3 numbers with the Functions
# Definition of the Function
def avg():
    a = int(input("Enter a Number: "))
    b = int(input("Enter a Number: "))
    c = int(input("Enter a Number: "))

    Average = (a + b + c) / 3

    print("Average :",Average)
# Function call
avg()