 # Q1. Check whether a student has passed based on their marks.

marks = 75

if marks >= 40:
    print("Congratulations! You passed.")

    # Q2. Observe what happens when the condition is False.

marks = 25

if marks >= 40:
    print("Congratulations! You passed.")

# Q3. Check whether a person is eligible to vote based on age.

age = 24

if age >= 18:
    print("You are eligible to vote.")

# Q4. Display multiple messages when a student meets the scholarship CGPA requirement.

cgpa = 3.85

if cgpa >= 3.50:
    print("Scholarship requirement satisfied.")
    print("You meet the minimum CGPA requirement.")
    print("You can proceed with the application.")
# Q5. Demonstrate different comparison conditions using an if statement.

number = 100

if number == 100:
    print("The number is exactly 100.")

if number > 50:
    print("The number is greater than 50.")

if number >= 100:
    print("The number is greater than or equal to 100.")

if number != 0:
    print("The number is not zero.")

# Q7. Check whether a number is divisible by either 3 or 5.

number = 25

if number % 3 == 0 or number % 5 == 0:
    print("The number is divisible by 3 or 5.")
# Q8. Check whether a programming language exists in the preferred language list.

languages = ["Python", "Java", "JavaScript", "C++"]

preferred_language = "Python"

if preferred_language in languages:
    print("Language found.")

# Q10. Check whether a number is positive or not.

number = 15

if number > 0:
    print("Positive number.")

else:
    print("Zero or negative number.")

# Q11. Determine whether a number is even or odd.

number = 27

if number % 2 == 0:
    print("Even number.")

else:
    print("Odd number.")

# Q24. Create a login system that checks the username first and the password second.

correct_username = "admin"
correct_password = "python123"

username = input("Enter username: ")

if username == correct_username:

    password = input("Enter password: ")

    if password == correct_password:
        print("Login successful.")

    else:
        print("Incorrect password.")

else:
    print("Username not found.")


# Q25. Check student admission eligibility based on marks and an interview result.

marks = 85
interview_passed = True

if marks >= 70:

    print("Minimum academic requirement satisfied.")

    if interview_passed:
        print("Admission approved.")

    else:
        print("Admission rejected: interview requirement not satisfied.")

else:
    print("Admission rejected: insufficient academic marks.")


 # Q26. Check whether a product is available and whether the requested quantity can be fulfilled.

available_stock = 50
requested_quantity = 20

if available_stock > 0:

    print("Product is available.")

    if requested_quantity <= available_stock:
        print("Order can be processed.")

    else:
        print("Insufficient stock.")

else:
    print("Product is out of stock.")

