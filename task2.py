# Importing the math module
import math

# Asking the user to enter a number
num = float(input("Enter a number: "))

# Calculating square root, natural logarithm, and sine
square_root = math.sqrt(num)
natural_log = math.log(num)
sine_value = math.sin(num)

# Displaying the results
print(f"Square root of {num} = {square_root}")
print(f"Natural logarithm of {num} = {natural_log}")
print(f"Sine of {num} (in radians) = {sine_value}")
