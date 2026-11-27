# Q1. Print Hello, World! on the screen.

print("Hello, World!")

# Q2. Print three different lines.

print("Name: Prohlad")
print("University: AIUB")
print("Department: CSE")

# Q3. Print different types of numeric values.

print(100)
print(25.75)
print(-50)
print(0)

# Q4. Print text and numeric values together.

print("Age:", 24)
print("CGPA:", 3.75)

# Q5. Print multiple values using one print() function.

print("Prohlad", 24, "CSE", "AIUB")

# Q6. Print an empty line between two messages.

print("Welcome to Python")
print()
print("Let's start learning!")

# Q8. Use \n to create multiple lines.

print("Python\nJava\nC++")

# Q9. Use \t to separate information.

print("Name\tAge\tDepartment")
print("Prohlad\t24\tCSE")

# Q10. Print double quotation marks inside a string.

print("Python says, \"I am easy to learn.\"")

# Q13. Use triple quotes for multiline output.

print("""
Python is a programming language.
It is beginner-friendly.
It is widely used in AI and Data Science.
""")

# Q15. Understand the default sep parameter.

print("Python", "is", "awesome")

# Q17. Use a custom separator.

print("25", "11", "2026", sep="-")

# Q18. Use sep to format an IP address.

print(192, 168, 1, 10, sep=".")

# Q19. Understand the default end parameter.

print("Hello")
print("Python")

# Q20. Use end to prevent a new line.

print("Hello", end=" ")
print("Python")

# Q21. Use a custom end parameter.

print("Start", end=" -> ")
print("Process", end=" -> ")
print("Finish")

# Q24. Create a simple table using print().

print("ID\tName\t\tDepartment")
print("-" * 40)
print("101\tProhlad\t\tCSE")
print("102\tDipto\t\tCSE")
print("103\tRohan\t\tCSE")

# Q27. Use an f-string for formatted output.

name = "Prohlad"
age = 24
cgpa = 3.75

print(f"My name is {name}. I am {age} years old.")
print(f"My CGPA is {cgpa}.")


# Q28. Format floating-point values to two decimal places.

price = 1250.5678

print(f"Price: {price:.2f}")

# Q29. Format a decimal number as a percentage.

success_rate = 0.875

print(f"Success Rate: {success_rate:.2%}")

# Q30. Use string alignment inside f-strings.

name = "Python"

print(f"Left:   |{name:<15}|")
print(f"Right:  |{name:>15}|")
print(f"Center: |{name:^15}|")

# Q31. Use zero-padding.

invoice_id = 125

print(f"INV-{invoice_id:06d}")

# Q32. Use comma formatting.

population = 15000000

print(f"Population: {population:,}")

# Q20. Use end to prevent a new line.

print("Hello", end=" ")
print("Python")

# Q25. Print values stored in variables.

name = "Prohlad"
age = 24

print("Name:", name)
print("Age:", age)

# Q27. Use an f-string for formatted output.

name = "Prohlad"
age = 24
cgpa = 3.75

print(f"My name is {name}. I am {age} years old.")
print(f"My CGPA is {cgpa}.")

# Q44. Print Unicode characters.
# very important for the NLP lession
print("Heart: \u2764")
print("Smile: \U0001F600")
print("Copyright: \u00A9")

# Q45. Use a conditional expression inside print().

marks = 75

print("Pass" if marks >= 40 else "Fail")

# Q51. Create a formatted student information card.

name = "Prohlad Chandra Das"
student_id = "2026-101"
department = "CSE"
university = "AIUB"
cgpa = 3.75

print("=" * 45)
print("          STUDENT INFORMATION")
print("=" * 45)
print(f"Name       : {name}")
print(f"Student ID : {student_id}")
print(f"Department : {department}")
print(f"University : {university}")
print(f"CGPA       : {cgpa:.2f}")
print("=" * 45)

# Q52. Generate a formatted restaurant bill.

item1 = "Burger"
price1 = 250
quantity1 = 2

item2 = "Pizza"
price2 = 500
quantity2 = 1

total = (price1 * quantity1) + (price2 * quantity2)

print("=" * 40)
print("          RESTAURANT BILL")
print("=" * 40)

print(f"{'Item':<15}{'Qty':<8}{'Price':>10}")
print("-" * 40)

print(f"{item1:<15}{quantity1:<8}{price1 * quantity1:>10.2f}")
print(f"{item2:<15}{quantity2:<8}{price2 * quantity2:>10.2f}")

print("-" * 40)
print(f"{'Total':<23}{total:>10.2f}")
print("=" * 40)

# Q55. Display a progress indicator.

import time

for percentage in range(0, 101, 20):
    print(f"\rProgress: {percentage}%", end="", flush=True)
    time.sleep(0.5)

print("\nTask completed!")

# Q56. Generate a formatted product report.

products = [
    ("Laptop", 65000, 5),
    ("Mouse", 800, 20),
    ("Keyboard", 1500, 10)
]

print("=" * 50)
print(f"{'PRODUCT':<15}{'PRICE':>15}{'STOCK':>15}")
print("-" * 50)

for name, price, stock in products:
    print(f"{name:<15}{price:>15,}{stock:>15}")

print("=" * 50)

# Q58. Generate a business sales summary.

revenue = 150000
expenses = 95000
profit = revenue - expenses

profit_margin = (profit / revenue) * 100

print("=" * 45)
print("             SALES SUMMARY")
print("=" * 45)

print(f"Revenue       : BDT {revenue:,.2f}")
print(f"Expenses      : BDT {expenses:,.2f}")
print(f"Net Profit    : BDT {profit:,.2f}")
print(f"Profit Margin : {profit_margin:.2f}%")

print("=" * 45)

# Q59. Create a basic business dashboard.

total_orders = 1200
total_revenue = 845969
total_profit = 291205
total_products = 4058

print("\n" + "=" * 55)
print("               BUSINESS DASHBOARD")
print("=" * 55)

print(f"{'TOTAL ORDERS':<25}: {total_orders:,}")
print(f"{'TOTAL REVENUE':<25}: BDT {total_revenue:,}")
print(f"{'TOTAL PROFIT':<25}: BDT {total_profit:,}")
print(f"{'PRODUCTS SOLD':<25}: {total_products:,}")

print("=" * 55)

# Q60. Generate a professional invoice.

customer = "Prohlad"
product = "Laptop"
quantity = 2
unit_price = 65000

subtotal = quantity * unit_price
vat = subtotal * 0.05
grand_total = subtotal + vat

print("=" * 55)
print("                    INVOICE")
print("=" * 55)

print(f"Customer       : {customer}")
print(f"Product        : {product}")
print(f"Quantity       : {quantity}")
print(f"Unit Price     : BDT {unit_price:,.2f}")

print("-" * 55)

print(f"Subtotal       : BDT {subtotal:,.2f}")
print(f"VAT (5%)       : BDT {vat:,.2f}")
print(f"Grand Total    : BDT {grand_total:,.2f}")

print("=" * 55)
print("              THANK YOU!")
print("=" * 55)

# Q60. Generate a professional invoice.

customer = "Prohlad"
product = "Laptop"
quantity = 2
unit_price = 65000

subtotal = quantity * unit_price
vat = subtotal * 0.05
grand_total = subtotal + vat

print("=" * 55)
print("                    INVOICE")
print("=" * 55)

print(f"Customer       : {customer}")
print(f"Product        : {product}")
print(f"Quantity       : {quantity}")
print(f"Unit Price     : BDT {unit_price:,.2f}")

print("-" * 55)

print(f"Subtotal       : BDT {subtotal:,.2f}")
print(f"VAT (5%)       : BDT {vat:,.2f}")
print(f"Grand Total    : BDT {grand_total:,.2f}")

print("=" * 55)
print("              THANK YOU!")
print("=" * 55)