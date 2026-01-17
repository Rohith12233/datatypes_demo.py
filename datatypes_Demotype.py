"""
Task 2: Variables, Data Types & Type Conversion
Author: Rohith Arige
Description:
This script demonstrates Python variables, data types, type conversion,
error handling, string concatenation, and dynamic typing.
"""

# -----------------------------
# 1. Variable Declarations
# -----------------------------

age = 20                # int
price = 99.50            # float
name = "Rohith"          # string
is_student = True        # boolean

# -----------------------------
# 2. Print Types of Variables
# -----------------------------

print("Variable Types:")
print("age:", type(age))
print("price:", type(price))
print("name:", type(name))
print("is_student:", type(is_student))

print("-" * 40)

# -----------------------------
# 3. Arithmetic Operations
# -----------------------------

total = age + 5
discounted_price = price - 10.5
product = age * 2
division = price / 2

print("Arithmetic Operations:")
print("Total:", total)
print("Discounted Price:", discounted_price)
print("Product:", product)
print("Division:", division)

print("-" * 40)

# -----------------------------
# 4. Type Conversion (Casting)
# -----------------------------

user_input = input("Enter a number: ")

try:
    # Convert string input to integer
    num_int = int(user_input)
    print("Integer Value:", num_int)

    # Convert string input to float
    num_float = float(user_input)
    print("Float Value:", num_float)

except ValueError:
    print("❌ Invalid input! Please enter a numeric value.")

print("-" * 40)

# -----------------------------
# 5. String and Number Concatenation
# -----------------------------

marks = 85

# Correct way: convert number to string
message = "Marks obtained: " + str(marks)
print(message)

print("-" * 40)

# -----------------------------
# 6. Dynamic Typing Demonstration
# -----------------------------

data = 100
print("data:", data, "Type:", type(data))

data = 99.99
print("data:", data, "Type:", type(data))

data = "Python"
print("data:", data, "Type:", type(data))

print("-" * 40)

print("Program completed successfully!")
