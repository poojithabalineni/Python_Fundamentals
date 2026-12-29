# Business Purpose: Explain a parent class for arithmetic failures.
# Error Explained: ArithmeticError is a parent of ZeroDivisionError and OverflowError.

try:
    result = 100 / 0
except ArithmeticError as error:
    print("Error:", type(error).__name__, "-", error)
else:
    print("Result:", result)
finally:
    print("Financial calculation completed.")

# Expected Output:
# Error: ZeroDivisionError - division by zero
# Financial calculation completed.
