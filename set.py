# Q1. Create a set of numbers and print it in sorted order.
numbers = {5, 10, 15, 20, 25}
print(sorted(numbers))

# Q2. Remove duplicate values from a list by converting it to a set.
values = [1, 2, 2, 3, 4, 4, 5]
unique_values = set(values)
print(sorted(unique_values))

# Q3. Create an empty set and add two values.
items = set()
items.add("pen")
items.add("book")
print(sorted(items))

# Q4. Add several values to a set at once.
colors = {"red", "blue"}
colors.update(["green", "yellow"])
print(sorted(colors))

# Q5. Remove a value from a set when it is present.
fruits = {"apple", "banana", "orange"}
fruits.discard("banana")
print(sorted(fruits))

# Q6. Check whether a value exists in a set.
subjects = {"Python", "Math", "English"}
print("Python" in subjects)

# Q7. Find the union of two sets.
morning = {"Asha", "Rafi", "Mina"}
afternoon = {"Rafi", "Mina", "Tariq"}
print(sorted(morning | afternoon))

# Q8. Find the values shared by two sets.
class_a = {"Asha", "Rafi", "Mina"}
class_b = {"Rafi", "Mina", "Tariq"}
print(sorted(class_a & class_b))

# Q9. Find the values that are only in the first set.
first_set = {10, 20, 30, 40}
second_set = {30, 40, 50, 60}
print(sorted(first_set - second_set))

# Q10. Find values that appear in only one of two sets.
first_set = {"red", "green", "blue"}
second_set = {"blue", "yellow", "green"}
print(sorted(first_set ^ second_set))

# Q11. Check whether one set is a subset of another.
required_skills = {"Python", "SQL"}
all_skills = {"Python", "SQL", "Excel"}
print(required_skills.issubset(all_skills))

# Q12. Check whether a set is a superset of another.
available_tools = {"Python", "SQL", "Excel"}
project_tools = {"Python", "SQL"}
print(available_tools.issuperset(project_tools))

# Q13. Create a set of squares using a set comprehension.
squares = {number ** 2 for number in range(1, 6)}
print(sorted(squares))

# Q14. Find the number of unique words in a sentence.
sentence = "python makes learning python enjoyable"
unique_words = set(sentence.split())
print(len(unique_words))

# Q15. Find students who attended both days and those who missed one day.
day_one = {"Asha", "Rafi", "Mina", "Tariq"}
day_two = {"Rafi", "Mina", "Nadia", "Tariq"}
print("Both days:", sorted(day_one & day_two))
print("One day only:", sorted(day_one ^ day_two))
