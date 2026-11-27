# Q1. Write a program to print numbers from 1 to 10 using a for loop.

for number in range(1, 11):
    print(number)

# Q2. Write a program to print numbers from 10 down to 1.

for number in range(10, 0, -1):
    print(number)

# Q5. Write a program to calculate the sum of numbers from 1 to 100.

total = 0

for number in range(1, 101):
    total += number

print("Sum:", total)


# Q6. Take a number from the user and print its multiplication table from 1 to 10.

number = int(input("Enter a number: "))

for multiplier in range(1, 11):
    print(number, "x", multiplier, "=", number * multiplier)

# Q7. Take a positive integer from the user and calculate its factorial.

number = int(input("Enter a number: "))

factorial = 1

if number < 0:
    print("Factorial is not defined for negative integers.")
else:
    for value in range(1, number + 1):
        factorial *= value

    print("Factorial:", factorial)

# Q8. Write a program to print numbers from 1 to 10 using a while loop.

number = 1

while number <= 10:
    print(number)
    number += 1

# Q9. Take an integer and calculate the sum of its digits using a while loop.

number = abs(int(input("Enter a number: ")))

total = 0

while number > 0:
    digit = number % 10
    total += digit
    number //= 10

print("Sum of digits:", total)


# Q10. Write a program to count the number of digits in an integer.

number = abs(int(input("Enter a number: ")))

count = 0

if number == 0:
    count = 1
else:
    while number > 0:
        count += 1
        number //= 10

print("Digit count:", count)


# Q11. Write a program to reverse an integer using a while loop.

number = int(input("Enter a number: "))

sign = -1 if number < 0 else 1
number = abs(number)

reversed_number = 0

while number > 0:
    digit = number % 10
    reversed_number = reversed_number * 10 + digit
    number //= 10

print("Reversed number:", sign * reversed_number)


# Q12. Write a program to check whether an integer is a palindrome.

number = int(input("Enter a number: "))

original = number
reversed_number = 0

if number >= 0:
    while number > 0:
        digit = number % 10
        reversed_number = reversed_number * 10 + digit
        number //= 10

    if original == reversed_number:
        print("Palindrome")
    else:
        print("Not a palindrome")
else:
    print("Not a palindrome")


# Q12. Write a program to check whether an integer is a palindrome.

number = int(input("Enter a number: "))

original = number
reversed_number = 0

if number >= 0:
    while number > 0:
        digit = number % 10
        reversed_number = reversed_number * 10 + digit
        number //= 10

    if original == reversed_number:
        print("Palindrome")
    else:
        print("Not a palindrome")
else:
    print("Not a palindrome")



# Q13. Write a program that repeatedly asks for a password until it matches the correct password.

correct_password = "python123"

while True:
    password = input("Enter password: ")

    if password == correct_password:
        print("Access granted!")
        break

    print("Incorrect password. Try again.")



# Q15. Find the largest number in a list without using the max() function.

numbers = [10, 50, 25, 90, 35, 70]

largest = numbers[0]

for number in numbers:
    if number > largest:
        largest = number

print("Largest:", largest)


# Q18. Find the common elements between two lists without using set intersection.

list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

common = []

for number in list1:
    if number in list2 and number not in common:
        common.append(number)

print("Common elements:", common)


# Q22. Generate multiplication tables from 1 to 10 using nested loops.

for number in range(1, 11):
    print(f"\nTable of {number}")

    for multiplier in range(1, 11):
        print(f"{number} x {multiplier} = {number * multiplier}")

# Q24. Write a program to determine whether a number is prime.

number = int(input("Enter a number: "))

is_prime = number >= 2

for divisor in range(2, int(number ** 0.5) + 1):
    if number % divisor == 0:
        is_prime = False
        break

if is_prime:
    print("Prime number")
else:
    print("Not a prime number")


# Q26. Analyze daily sales and calculate total revenue, average sales, highest sales and number of days above 1000 BDT.

sales = [500, 1200, 850, 1500, 2000, 750, 1800]

total_revenue = 0
high_sales_days = 0
highest_sale = sales[0]

for sale in sales:
    total_revenue += sale

    if sale > 1000:
        high_sales_days += 1

    if sale > highest_sale:
        highest_sale = sale

average_sales = total_revenue / len(sales)

print("Total revenue:", total_revenue)
print("Average sales:", average_sales)
print("Highest sale:", highest_sale)
print("Days above 1000 BDT:", high_sales_days)

# Real world problem solve using Python loops
# Q29. Identify available and booked appointment slots in a hospital appointment system.

slots = [
    {"time": "09:00", "status": "available"},
    {"time": "10:00", "status": "booked"},
    {"time": "11:00", "status": "available"},
    {"time": "12:00", "status": "booked"},
    {"time": "13:00", "status": "available"}
]

available_count = 0
booked_count = 0

for slot in slots:
    if slot["status"] == "available":
        available_count += 1
        print("Available:", slot["time"])

    elif slot["status"] == "booked":
        booked_count += 1

print("Total available:", available_count)
print("Total booked:", booked_count)


# Q30. Find the second-largest unique number in a list without using sorted() or max().

numbers = [10, 50, 30, 50, 40, 10, 60]

largest = None
second_largest = None

for number in numbers:
    if largest is None or number > largest:
        if number != largest:
            second_largest = largest

        largest = number

    elif number != largest and (
        second_largest is None or number > second_largest
    ):
        second_largest = number

if second_largest is not None:
    print("Second largest:", second_largest)
else:
    print("No second-largest unique value exists.")

# Q30. Find the second-largest unique number in a list without using sorted() or max().

numbers = [10, 50, 30, 50, 40, 10, 60]

largest = None
second_largest = None

for number in numbers:
    if largest is None or number > largest:
        if number != largest:
            second_largest = largest

        largest = number

    elif number != largest and (
        second_largest is None or number > second_largest
    ):
        second_largest = number

if second_largest is not None:
    print("Second largest:", second_largest)
else:
    print("No second-largest unique value exists.")

