# friends = ["Alice", "Bob", "Charlie", 34, "David", "Eve"]
# print(friends[0])  # Output: Alice
# print(friends[3])  # Output: 34
# friends[3] = "Frank"  # Modifying the list  Replacing the integer 34 with the string "Frank"
# print(friends)  # Output: ['Alice', 'Bob', 'Charlie', 'Frank', 'David', 'Eve']
# print(friends[1:4])  # Output: ['Bob', 'Charlie', 'Frank'] 

list = [1, 2, 5, 4, 3, 7 , 6]
list.reverse()  # Reversing the order of the list
print(list)  # Output: [7, 6, 5, 4, 3, 2, 1]

#sorting the list in ascending order
list.sort()  # Sorting the list in ascending order
print(list)  # Output: [1, 2, 3, 4, 5, 6, 7]

# Inserting the value 3.1 at index 3
list.insert(3,3.1)  # Inserting the value 3.1 at index 3
print(list)  # Output: [7, 6, 5, 3.1, 4, 3, 2, 1]

#Popping the last element from the list
list.pop(3)  # Removing the element at index 3
print(list)  # Output: [7, 6, 5, 4, 3, 2, 1]

#removing the first occurrence of the value 3 from the list
list.remove(3)  # Removing the first occurrence of the value 3
print(list)  # Output: [7, 6, 5, 4, 2, 1]       