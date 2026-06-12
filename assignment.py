# 1.  Create a tuple: 
# my_tuple = (10, 20, 30, 40, 50) 
# Print: 
# ● First element  
# ● Last element  
# ● Length of the tuple  
# ● Elements from index 1 to 3 

# solution=
my_tuple = (10, 20, 30, 40, 50)

print("First Element =", my_tuple[0])
print("Last Element =", my_tuple[-1])
print("Length =", len(my_tuple))
print("Elements from index 1 to 3 =", my_tuple[1:4])


# 2.   Create a tuple: 
# fruits = ("apple", "banana", "mango", "orange") 
# Print: 
# ● Second fruit  
# ● Last two fruits  
# ● Total number of fruits 

# solution=
fruits = ("apple", "banana", "mango", "orange")

print("Second Fruit =", fruits[1])
print("Last Two Fruits =", fruits[2:])
print("Total Fruits =", len(fruits))


# 3.  Create a set: 
# numbers = {10, 20, 30, 40, 50} 
# Print: 
# ● Complete set  
# ● Length of the set  
# ● Check whether 30 is present in the set  

# solution=
numbers = {10, 20, 30, 40, 50}

print("Complete Set =", numbers)
print("Length =", len(numbers))

if 30 in numbers:
    print("30 is present")
else:
    print("30 is not present")

#     4.  Create two sets: 
# set1 = {1, 2, 3, 4} 
# set2 = {3, 4, 5, 6} 
# Find: 
# ● Union  
# # ● Intersection 
# solution=
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print("Union =", set1 | set2)
print("Intersection =", set1 & set2)

# 5. Create a dictionary: 
# student = {"name":"Kriti", "age":20, "course":"Python"} 
# Print: 
# ● Complete dictionary  
# ● Student name  
# ● Student age  
# ● Student course Create a list: 
# numbers = [12, 45, 7, 23, 56, 89, 34] 
# Write a program to find: 
# o Largest element 
# o Second largest element 
# o Smallest element

# solution=
student = {
    "name": "Kriti",
    "age": 20,
    "course": "Python"
}

print("Dictionary =", student)
print("Name =", student["name"])
print("Age =", student["age"])
print("Course =", student["course"])

# 6 .Create a list: 
# arr = [10, 20, 30, 40, 50, 60] 
# Write a function that takes the list as input and returns the list in 
# reverse order without using the reverse() method.

numbers = [12, 45, 7, 23, 56, 89, 34]

numbers.sort()

print("Smallest =", numbers[0])
print("Second Largest =", numbers[-2])
print("Largest =", numbers[-1])

arr = [10, 20, 30, 40, 50, 60]

def reverse_list(lst):
    return lst[::-1]

print("Original List =", arr)
print("Reversed List =", reverse_list(arr))


# 7. Create a tuple: 
# data = (5, 10, 15, 20, 25, 30, 35) 
# Write a program to: 
# ○ Count how many elements are divisible by 5 
# ○ Find the sum of all elements 
# ○ Find the average of the tuple

# solution=
data = (5, 10, 15, 20, 25, 30, 35)

count = 0
sum1 = 0

for i in data:
    if i % 5 == 0:
        count += 1

    sum1 += i

average = sum1 / len(data)

print("Divisible by 5 =", count)
print("Sum =", sum1)
print("Average =", average)


# 8. Create a dictionary: 
# students = { 
# "Aman": 78, 
# "Riya": 92, 
# "Kriti": 88, 
# "Rahul": 95 
# } 
# Write a program to: 
# ○ Find the student with the highest marks 
# ○ Find the student with the lowest marks 
# ○ Print only the students who scored more than 85 marks

students = {
    "Aman": 78,
    "Riya": 92,
    "Kriti": 88,
    "Rahul": 95
}

highest = max(students, key=students.get)
lowest = min(students, key=students.get)

print("Highest Marks Student =", highest)
print("Lowest Marks Student =", lowest)

print("Students with marks more than 85:")

for name, marks in students.items():
    if marks > 85:
        print(name, marks)

#         9. Write a function: 
# count_frequency(arr) 
# that takes a list as input and prints the frequency of each element. 
# Example: 
# arr = [1, 2, 2, 3, 1, 4, 2] 
#  Output: 
 
#  1 -> 2 times 
# 2 -> 3 times 
# 3 -> 1 time 
# 4 -> 1 time

def count_frequency(arr):

    for i in set(arr):
        print(i, "->", arr.count(i), "times")

arr = [1, 2, 2, 3, 1, 4, 2]

count_frequency(arr)


# 10. Write a function: 
# find_duplicates(arr) 
# that takes a list as input and prints all duplicate elements present in 
# the list. 
#            Example: 
# arr = [10, 20, 30, 20, 40, 10, 50, 30] 
#             Output: 
#            Duplicate elements are: 
# 10 
# 20 
# 30

def find_duplicates(arr):

    duplicates = []

    for i in arr:
        if arr.count(i) > 1 and i not in duplicates:
            duplicates.append(i)

    print("Duplicate Elements are:")

    for i in duplicates:
        print(i)

arr = [10, 20, 30, 20, 40, 10, 50, 30]

find_duplicates(arr)