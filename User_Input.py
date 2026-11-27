variable = input("Enter something: ")
# Q1. Receive a user's name and display it.

name = input("Enter your name: ")

print("Welcome,", name)

# Demonstrate the return type of input().

age = input("Enter your age: ")

print(age)
print(type(age))

# Q2. Receive the user's age.

age = input("Enter your age: ")

print("Your age is:", age)

# Q4. Receive a programming language.

language = input("What is your favorite programming language? ")

print("Your favorite language is", language)

# Q6. Collect three different pieces of information.

name = input("Enter your name: ")
age = input("Enter your age: ")
city = input("Enter your city: ")

print("\n USER INFORMATION ")
print("Name:", name)
print("Age:", age)
print("City:", city)

# Q9. Check whether a password was entered.

password = input("Enter your password: ")

if password:
    print("Password received.")
else:
    print("Password cannot be empty.")

# Q11. Demonstrate that input() returns a string.

number = input("Enter a number: ")

print("Value:", number)
print("Type:", type(number))


# Q13. Demonstrate string concatenation with input().

a = input("Enter first number: ")
b = input("Enter second number: ")

result = a + b

print("Result:", result)


# Q15. Use descriptive input prompts.

name = input("Please enter your full name: ")

print(f"Welcome to the Python learning series, {name}!")


# Q16. Receive repeated user input.

subject1 = input("Enter first subject: ")
subject2 = input("Enter second subject: ")
subject3 = input("Enter third subject: ")

print("Your subjects:", subject1, subject2, subject3)

# Q17. Store multiple user inputs in a list.

languages = []

languages.append(input("Enter first language: "))
languages.append(input("Enter second language: "))
languages.append(input("Enter third language: "))

print("Languages:", languages)


# Q18. Collect five inputs using a loop.

numbers = []

for i in range(5):
    value = input(f"Enter number {i + 1}: ")
    numbers.append(value)

print("Entered values:", numbers)


# Q19. Receive a confirmation response.

answer = input("Do you want to continue? (yes/no): ")

print("Your response:", answer)

# Q20. Create an interactive profile.

name = input("Enter your name: ")
profession = input("Enter your profession: ")
technology = input("Favorite technology: ")

print("\n PROFILE ")
print(f"Name: {name}")
print(f"Profession: {profession}")
print(f"Favorite Technology: {technology}")

# Q21. Use strip() to remove surrounding whitespace.

name = input("Enter your name: ")

name = name.strip()

print("Name:", name)

# Q22. Use upper().

city = input("Enter your city: ")

print(city.upper())


# Q23. Use lower().

email = input("Enter your email: ")

email = email.strip().lower()

print("Email:", email)

# Q35. Collect a variable number of inputs.

names = input("Enter names separated by spaces: ").split()

print("Names:", names)
print("Total names:", len(names))

# Q39. Use split() without a separator.

sentence = input("Enter a sentence: ")

words = sentence.split()

print(words)
print("Word count:", len(words))


# Q41. Validate that the name is not empty.

name = input("Enter your name: ").strip()

if len(name) == 0:
    print("Error: Name is required.")
else:
    print("Welcome,", name)


# Q45. Perform basic email format validation.

email = input("Enter your email: ").strip()

if "@" in email and "." in email.split("@")[-1]:
    print("Basic email format accepted.")
else:
    print("Invalid email format.")
