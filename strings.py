# Q1. Take a string and print each character on a separate line.

text = input("Enter text: ")

for character in text:
    print(character)
# Q2. Count the total number of characters in a string, including spaces.

text = input("Enter text: ")

print("Total characters:", len(text))

# Q4. Take a sentence and convert it into lowercase.

text = input("Enter a sentence: ")

print(text.lower())

# Q5. Reverse a string using slicing.

text = input("Enter text: ")
reversed_text = text[::-1]
print("Reversed:", reversed_text)

# Q6. Extract and display the first and last characters of a non-empty string.

text = input("Enter text: ")

if len(text) > 0:
    print("First character:", text[0])
    print("Last character:", text[-1])
else:
    print("The string is empty.")

# Q7. Remove leading and trailing spaces from a string.

text = input("Enter text: ")

print(text.strip())

# Q8. Replace every space in a sentence with a hyphen.

text = input("Enter a sentence: ")

result = text.replace(" ", "-")

print(result)

# Q9. Count the total number of vowels in a string.

text = input("Enter text: ").lower()

vowels = "aeiou"

count = 0

for character in text:
    if character in vowels:
        count += 1

print("Total vowels:", count)


# Q10. Count consonants in a string, ignoring digits, spaces and punctuation.

text = input("Enter text: ").lower()

vowels = "aeiou"

count = 0

for character in text:
    if character.isalpha() and character not in vowels:
        count += 1

print("Total consonants:", count)


# Q11. Count uppercase and lowercase letters separately.

text = input("Enter text: ")

uppercase = 0
lowercase = 0

for character in text:
    if character.isupper():
        uppercase += 1
    elif character.islower():
        lowercase += 1

print("Uppercase:", uppercase)
print("Lowercase:", lowercase)

# Q12. Count digits, alphabetic characters and special characters in a string.

text = input("Enter text: ")

digits = 0
letters = 0
special = 0

for character in text:
    if character.isdigit():
        digits += 1
    elif character.isalpha():
        letters += 1
    elif not character.isspace():
        special += 1

print("Letters:", letters)
print("Digits:", digits)
print("Special characters:", special)


# Q13. Check whether a string is a palindrome, ignoring spaces and letter case.

text = input("Enter text: ")

cleaned = text.replace(" ", "").casefold()

if cleaned == cleaned[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")

# Q16. Take a string and a character from the user, then count its occurrences.

text = input("Enter text: ")
target = input("Enter a character: ")

count = 0

if len(target) == 1:
    for character in text:
        if character == target:
            count += 1

    print("Occurrences:", count)
else:
    print("Please enter exactly one character.")

# Q18. Remove duplicate characters while preserving their first occurrence order.

text = input("Enter text: ")

result = ""

for character in text:
    if character not in result:
        result += character

print("Without duplicates:", result)


# Q18. Remove duplicate characters while preserving their first occurrence order.

text = input("Enter text: ")

result = ""

for character in text:
    if character not in result:
        result += character

print("Without duplicates:", result)


# Q19. Find the first index of a given character without using find() or index().

text = input("Enter text: ")
target = input("Enter character: ")

position = -1

if len(target) == 1:
    for index, character in enumerate(text):
        if character == target:
            position = index
            break

    print("Position:", position)
else:
    print("Enter exactly one character.")


# Q24. Find the most frequent character in a string, ignoring spaces and case.

text = input("Enter text: ").casefold()

frequency = {}

for character in text:
    if not character.isspace():
        frequency[character] = frequency.get(character, 0) + 1

if frequency:
    most_frequent = None
    highest_count = 0

    for character, count in frequency.items():
        if count > highest_count:
            most_frequent = character
            highest_count = count

    print("Most frequent:", most_frequent)
    print("Frequency:", highest_count)
else:
    print("No characters available.")


# Q25. Reverse every word in a sentence while keeping the word order unchanged.

sentence = input("Enter a sentence: ")

words = sentence.split()

reversed_words = []

for word in words:
    reversed_words.append(word[::-1])

result = " ".join(reversed_words)

print(result)


# Q26. Validate a password with at least 8 characters, one uppercase letter,
# one lowercase letter, one digit and one special character.

password = input("Enter password: ")

has_upper = False
has_lower = False
has_digit = False
has_special = False

for character in password:
    if character.isupper():
        has_upper = True
    elif character.islower():
        has_lower = True
    elif character.isdigit():
        has_digit = True
    elif not character.isspace():
        has_special = True

if (
    len(password) >= 8
    and has_upper
    and has_lower
    and has_digit
    and has_special
):
    print("Password meets the basic requirements.")
else:
    print("Password does not meet the requirements.")

# Q27. Extract all integer sequences from a sentence using regular expressions.

import re

text = input("Enter text: ")

numbers = re.findall(r"\d+", text)

print("Extracted numbers:", numbers)




