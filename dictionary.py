# Q1. Create a dictionary containing student information.
student = {"name": "Asha", "age": 21, "department": "CSE"}
print(student)

# Q2. Access a value using its key.
student = {"name": "Rafi", "age": 22, "department": "CSE"}
print(student["name"])
print(student["department"])

# Q3. Use get() to read a key that may not exist.
product = {"name": "Notebook", "price": 120}
print(product.get("price"))
print(product.get("stock", 0))

# Q4. Add a new key and update an existing value.
student = {"name": "Mina", "cgpa": 3.5}
student["department"] = "CSE"
student["cgpa"] = 3.8
print(student)

# Q5. Remove a key and keep its value.
inventory = {"pens": 20, "books": 15, "bags": 5}
removed_quantity = inventory.pop("books")
print(removed_quantity)
print(inventory)

# Q6. Print all keys, values, and key-value pairs.
prices = {"apple": 30, "banana": 15, "orange": 25}
print(list(prices.keys()))
print(list(prices.values()))
print(list(prices.items()))

# Q7. Loop through a dictionary and print each item.
scores = {"Asha": 88, "Rafi": 92, "Mina": 79}
for name, score in scores.items():
    print(name, score)

# Q8. Check whether a key exists in a dictionary.
employee = {"name": "Tariq", "role": "Developer"}
print("role" in employee)
print("salary" in employee)

# Q9. Add all values in a dictionary.
sales = {"Monday": 1200, "Tuesday": 950, "Wednesday": 1500}
total_sales = sum(sales.values())
print(total_sales)

# Q10. Create a dictionary of number squares.
squares = {number: number ** 2 for number in range(1, 6)}
print(squares)

# Q11. Count how many times each character appears in a word.
word = "banana"
character_counts = {}
for character in word:
    character_counts[character] = character_counts.get(character, 0) + 1
print(character_counts)

# Q12. Update a dictionary with another dictionary.
profile = {"name": "Nadia", "department": "CSE"}
new_details = {"age": 20, "city": "Dhaka"}
profile.update(new_details)
print(profile)

# Q13. Read values from a nested dictionary.
students = {
    "S101": {"name": "Asha", "marks": 88},
    "S102": {"name": "Rafi", "marks": 92}
}
print(students["S102"]["name"])
print(students["S102"]["marks"])

# Q14. Find the key with the highest value.
temperatures = {"Monday": 28, "Tuesday": 31, "Wednesday": 29}
hottest_day = max(temperatures, key=temperatures.get)
print(hottest_day)
print(temperatures[hottest_day])

# Q15. Create a dictionary from two lists.
names = ["Asha", "Rafi", "Mina"]
marks = [88, 92, 79]
student_marks = dict(zip(names, marks))
print(student_marks)

# Q16. Group words by their first letter.
words = ["apple", "apricot", "banana", "blueberry", "cherry"]
grouped_words = {}
for word in words:
    first_letter = word[0]
    grouped_words.setdefault(first_letter, []).append(word)
print(grouped_words)
