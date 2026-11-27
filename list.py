
# Q1. Create a list of five numbers and print it.
numbers = [5, 10, 15, 20, 25]
print(numbers)

# Q2. Print the first and last elements of a list.
items = ["pen", "book", "bag", "ruler"]
print(items[0])
print(items[-1])

# Q3. Calculate the total and average of a list of marks.
marks = [80, 75, 90, 85]
total = sum(marks)
average = total / len(marks)
print(total, average)

# Q4. Add a new product to the end of a shopping list.
cart = ["rice", "oil"]
cart.append("sugar")
print(cart)

# Q5. Insert a value at index 2.
values = [10, 20, 40, 50]
values.insert(2, 30)
print(values)

# Q6. Remove the first occurrence of a chosen value.
values = [2, 4, 2, 6]
values.remove(2)
print(values)

# Q7. Create a new list containing only even numbers.
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
evens = [n for n in numbers if n % 2 == 0]
print(evens)

# Q8. Create a list of squares from 1 through 10.
squares = [n ** 2 for n in range(1, 11)]
print(squares)

# Q9. Count how many times a target appears.
numbers = [3, 5, 3, 7, 3, 9]
print(numbers.count(3))

# Q10. Find the second-largest distinct number.
numbers = [10, 40, 20, 40, 30]
unique_sorted = sorted(set(numbers))
print(unique_sorted[-2])

# Q11. Reverse a list without changing the original.
values = [1, 2, 3, 4]
reversed_values = values[::-1]
print(values)
print(reversed_values)


# Q12. Merge two lists and remove duplicates.
a = [1, 2, 3]
b = [3, 4, 5]
merged_unique = list(dict.fromkeys(a + b))
print(merged_unique)



# Q13. Find the common elements of two lists.
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]
common = [x for x in a if x in b] print(common)


# Q14. Flatten a two-dimensional list. matrix = [[1, 2], [3, 4], [5, 6]]
flat = [value for row in matrix for value in row] print(flat)


# Q15. Find the row sums of a matrix. matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
row_sums = [sum(row) for row in matrix] print(row_sums)

# Q16. Create a new list with values above the average. values = [10, 20, 30, 40, 50]
average = sum(values) / len(values)
above_average = [x for x in values if x > average] print(above_average)


# Q17. Sort employee records by salary. employees = [
{"name": "Asha", "salary": 45000},
{"name": "Rafi", "salary": 60000},
{"name": "Mina", "salary": 52000},
]
employees_sorted = sorted(employees, key=lambda e: e["salary"]) print(employees_sorted)

# Q18. Find the index of a target using linear search.
values = [11, 7, 19, 25, 8]
target = 25
position = -1
for i, value in enumerate(values):
 if value == target:
 position = i
 break
print(position)

# Q19. Rotate a list one position to the right.
values = [1, 2, 3, 4, 5]
rotated = values[-1:] + values[:-1]
print(rotated)

# Q20. Split a list into chunks of size three.
values = list(range(1, 11))
chunks = [values[i:i + 3] for i in range(0, len(values), 3)]
print(chunks)



