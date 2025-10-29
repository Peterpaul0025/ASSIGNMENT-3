# Function to calculate factorial using recursion
def factorial(n):
    # Base case: factorial of 0 or 1 is 1
    if n == 0 or n == 1:
        return 1
    else:
        # Recursive case
        return n * factorial(n - 1)
# Calling the function with a sample number
num = 4
result = factorial(num)
# Displaying the result
print(f"The factorial of {num} is {result}")
