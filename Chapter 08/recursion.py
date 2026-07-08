# def sum(n):
#     if(n==1):
#         return 1
#     return sum(n-1) + n
# print(sum(50))
'''
sum(5) = 5 + 4 + 3 + 2 + 1
sum(4) = 4 + 3 + 2 + 1
sum(3) = 3 + 2 + 1
sum(2) = 2 + 1
sum(1) = 1

sum(n) = 1 + 2 + 3 + 4 + ... + (n-1) + n
sum(n) = sum(n-1) + n
'''

def sum(n):
    if(n==1):
        return 1
    return sum(n-1) * n

print(sum(5))

'''
factorial(5) = 5 X 4 X 3 X 2 X 1
factorial(4) = 4 X 3 X 2 X 1
factorial(3) = 3 X 2 X 1
factorial(2) = 2 X 1
factorial(1) = 1
'''
