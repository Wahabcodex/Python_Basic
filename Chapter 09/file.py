# persist = save
# HDD = non Volatile
# RAM = Volatile

f = open("file.txt")  # Open is a build-in fuction
data = f.read()       # .read is a function which is used in read the file.and
print(data)           # print the data 
f.close               # It is a Good Practice.after the read the file you need to close the file.
