# Q1. Create a tuple of five numbers and print it.
numbers = (5, 10, 15, 20, 25)
print(numbers)

# Q2. Print the first and last elements of a tuple.
fruits = ("apple", "banana", "orange", "mango")
print(fruits[0])
print(fruits[-1])

# Q3. Print a slice containing the middle values.
values = (10, 20, 30, 40, 50)
print(values[1:4])

# Q4. Count how many times a value appears in a tuple.
numbers = (2, 4, 2, 6, 2, 8)
print(numbers.count(2))

# Q5. Find the index of a value in a tuple.
colors = ("red", "green", "blue", "yellow")
print(colors.index("blue"))

# Q6. Unpack a tuple into separate variables.
student = ("Asha", 21, "CSE")
name, age, department = student
print(name)
print(age)
print(department)

# Q7. Swap two variables using tuple unpacking.
first = "Python"
second = "Basics"
first, second = second, first
print(first, second)

# Q8. Join two tuples and print the result.
first_group = (1, 2, 3)
second_group = (4, 5, 6)
combined = first_group + second_group
print(combined)

# Q9. Repeat the values in a tuple three times.
pattern = ("A", "B")
print(pattern * 3)

# Q10. Check whether a value exists in a tuple.
subjects = ("Python", "Math", "English")
print("Python" in subjects)

# Q11. Find the smallest, largest, and total values in a tuple.
marks = (75, 88, 92, 81)
print(min(marks))
print(max(marks))
print(sum(marks))

# Q12. Convert a tuple to a list, change one value, and convert it back.
items = ("pen", "book", "bag")
items_list = list(items)
items_list[1] = "notebook"
items = tuple(items_list)
print(items)

# Q13. Read values from a nested tuple.
classroom = (("Asha", 85), ("Rafi", 92), ("Mina", 78))
print(classroom[1][0])
print(classroom[1][1])

# Q14. Create a tuple containing one item.
single_item = ("Python",)
print(single_item)
print(type(single_item))

# Q15. Create a new tuple containing only even numbers.
numbers = (1, 2, 3, 4, 5, 6, 7, 8)
even_numbers = tuple(number for number in numbers if number % 2 == 0)
print(even_numbers)