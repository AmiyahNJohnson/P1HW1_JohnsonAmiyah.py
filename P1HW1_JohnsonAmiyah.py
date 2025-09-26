# Amiyah Johnson
# 09/22/2025
# P1HW1
# This program asks the user for integers to perform exponentiation, addition, and subtraction.
# It then displays the results in a formatted way.

# ----Calculating Exponents----
print("-----Calculating Exponenets----\n")

# Get user input for exponent calculation
base = int(input("Enter an integer as the base value: "))
exponent = int(input("Enter an integer as the exponent: "))

# Calculate exponent
result = base ** exponent

# Display result
print(f"\n{base} raised to the power of {exponent} is {result} !!\n")

# ----Addition and Subtraction----
print("-----Addition and Subtraction----\n")

# Get user input for addition/subtraction
start_num = int(input("Enter a starting integer: "))
add_num = int(input("Enter an integer to add: "))
subtract_num = int(input("Enter an integer to subtract: "))

# Perform calculation
final_result = start_num + add_num - subtract_num

# Display result
print(f"\n{start_num} + {add_num} - {subtract_num} is equal to {final_result}")
