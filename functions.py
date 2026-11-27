# Q1. Define and call a function that prints a greeting.
def greet():
    print("Hello, Python learner!")


greet()

# Q2. Define a function that accepts a name and prints a greeting.
def greet_person(name):
    print(f"Hello, {name}!")


greet_person("Asha")

# Q3. Return the sum of two numbers from a function.
def add_numbers(first, second):
    return first + second


result = add_numbers(12, 8)
print(result)

# Q4. Give a function parameter a default value.
def welcome(name="Guest"):
    print(f"Welcome, {name}!")


welcome()
welcome("Rafi")

# Q5. Call a function using keyword arguments.
def describe_student(name, department):
    print(f"{name} studies {department}.")


describe_student(department="CSE", name="Mina")

# Q6. Return the larger of two numbers.
def find_larger(first, second):
    if first > second:
        return first
    return second


print(find_larger(25, 40))

# Q7. Return both the total and average of a list of numbers.
def calculate_stats(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    return total, average


total, average = calculate_stats([70, 80, 90])
print("Total:", total)
print("Average:", average)

# Q8. Accept any number of values using *args.
def calculate_total(*numbers):
    return sum(numbers)


print(calculate_total(5, 10, 15, 20))

# Q9. Accept named details using **kwargs.
def show_profile(**details):
    for key, value in details.items():
        print(f"{key}: {value}")


show_profile(name="Asha", department="CSE", year=2)

# Q10. Use a lambda function to find a number's square.
square = lambda number: number ** 2
print(square(6))

# Q11. Use a function to check whether a number is even.
def is_even(number):
    return number % 2 == 0


print(is_even(14))
print(is_even(9))

# Q12. Use a recursive function to calculate a factorial.
def factorial(number):
    if number <= 1:
        return 1
    return number * factorial(number - 1)


print(factorial(5))

# Q13. Use a function to return only words longer than five characters.
def long_words(words):
    return [word for word in words if len(word) > 5]


print(long_words(["Python", "is", "useful", "for", "beginners"]))

# Q14. Sort student records by their marks using a function as the sort key.
students = [
    {"name": "Asha", "marks": 88},
    {"name": "Rafi", "marks": 92},
    {"name": "Mina", "marks": 79}
]
sorted_students = sorted(students, key=lambda student: student["marks"])
print(sorted_students)

# Q15. Return a formatted full name from a function.
def make_full_name(first_name, last_name):
    return f"{first_name} {last_name}"


full_name = make_full_name("Prohlad", "Das")
print(full_name)
