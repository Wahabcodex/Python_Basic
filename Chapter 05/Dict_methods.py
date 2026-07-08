marks = {
    "SAIF" :400,
    "Tauseef": 350,
    "Akmal": 300,
    "Ahmed": 250,   
}
# print(marks)
# Methods in Dictionary
print(marks.items())  #Accessing Value by Key
print(marks.keys())
print(marks.values())
print(marks.get("SAIF")) # if the key is not present in the dictionary then it will return None.
marks.update({"SAIF":450})
print(marks)
print(marks["SAIF"]) # If the key is not present in the dictionary then it will return an error.
