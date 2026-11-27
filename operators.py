# Q1. Add two numbers using the addition operator.

a = 10
b = 20
result = a + b
print(result)

# Q2. Add two integers and display the result.
a = 50
b = 30
result = a + b
print("Addition:", result)

# Q2. Add two integers and display the result.

a = 50
b = 30
result = a + b
print("Addition:", result)

# Q3. Add five numbers and calculate their total.
a = 10
b = 20
c = 30
d = 40
e = 50
total = a + b + c + d + e
print("Total:", total)

# Q3. Add five numbers and calculate their total.
a = 10
b = 20
c = 30
d = 40
e = 50
total = a + b + c + d + e
print("Total:", total)


# Q4. Join two strings using the addition operator.
first_name = "Prohlad"
last_name = "Das"
full_name = first_name + " " + last_name
print(full_name)

# Q5. Combine two lists using the addition operator.

list1 = [10, 20, 30]
list2 = [40, 50, 60]
result = list1 + list2
print(result)

# Q6. Observe what happens when adding an integer and a string.

number = 10
text = "Python"
print(number + text)

# Q7. Subtract two numbers.

a = 100
b = 35
result = a - b
print("Difference:", result)

# Q8. Calculate remaining inventory after selling products.

initial_stock = 500
sold_quantity = 125
remaining_stock = initial_stock - sold_quantity
print("Remaining stock:", remaining_stock)

# Q9. Multiply two numbers.

a = 12
b = 8
result = a * b
print("Multiplication:", result)

# Q10. Repeat a string and a list using the multiplication operator.

word = "Python "
numbers = [1, 2, 3]
print(word * 3)
print(numbers * 2)

# Q11. Divide two numbers.

a = 20
b = 4

result = a / b

print(result)
print(type(result))

# Q12. Compare division results for integer operands.

print(10 / 2)
print(9 / 2)
print(7 / 4)

# Q13. Perform floor division using positive integers.

a = 17
b = 5
result = a // b
print(result)

# Q14. Observe floor division with positive and negative numbers.

print(17 // 5)
print(-17 // 5)
print(17 // -5)
print(-17 // -5)


# Q15. Calculate the remainder using the modulus operator.

a = 17
b = 5
result = a % b
print(result)

# Q17. Check whether a number is divisible by both 3 and 5.

number = 45
if number % 3 == 0 and number % 5 == 0:
    print("Divisible by both 3 and 5")
else:
    print("Not divisible by both")

# Q20. Calculate the square, cube, and fourth power of a number.

number = 5

square = number ** 2
cube = number ** 3
fourth_power = number ** 4

print("Square:", square)
print("Cube:", cube)
print("Fourth power:", fourth_power)


# Q23. Compare expressions with and without parentheses.

a = 10 + 5 * 2
b = (10 + 5) * 2

print(a)
print(b)

# Q28. Update a number using multiplication assignment.

number = 10
number *= 3
print(number)

# Q33. Demonstrate all common arithmetic assignment operators.

number = 20

number += 5
print("After +=:", number)

number -= 3
print("After -=:", number)

number *= 2
print("After *=:", number)

number /= 4
print("After /=:", number)
number //= 2
print("After //=:", number)
number %= 3
print("After %=:", number)
number **= 2
print("After **=:", number)


# Q38. Check whether two values are different.

a = 100
b = 200

print(a != b)

# Q39. Check whether one number is greater than another.

a = 50
b = 30

print(a > b)

# Q45. Validate whether a CGPA falls within the accepted range.

cgpa = 3.75

if 0.00 <= cgpa <= 4.00:
    print("Valid CGPA")
else:
    print("Invalid CGPA")

# Q81. Demonstrate all six bitwise operators.

a = 5
b = 3

print("AND:", a & b)
print("OR:", a | b)
print("XOR:", a ^ b)
print("NOT:", ~a)
print("Left shift:", a << 1)
print("Right shift:", a >> 1)