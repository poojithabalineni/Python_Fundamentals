# Business Purpose: Process a financial floating-point calculation.
# Error Explained: FloatingPointError is a floating-point operation error.
# Plain Python usually does not raise it automatically. External numeric libraries
# such as NumPy may raise it when floating-point error handling is configured.

try:
    raise FloatingPointError("Floating-point operation failed")
except FloatingPointError as error:
    print("Error:", error)
else:
    print("Floating-point calculation completed successfully.")
finally:
    print("Financial calculation operation completed.")

# Expected Output:
# Error: Floating-point operation failed
# Financial calculation operation completed.
