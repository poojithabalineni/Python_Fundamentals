# Business Purpose: Explain the parent class for Unicode conversion failures.
# Error Explained: UnicodeError covers encoding and decoding conversion errors.

try:
    employee_name = b"\xff".decode("utf-8")
except UnicodeError as error:
    print("Error:", type(error).__name__, "-", error)
else:
    print("Employee name:", employee_name)
finally:
    print("Employee text operation completed.")

# Expected Output:
# Error: UnicodeDecodeError - 'utf-8' codec can't decode byte 0xff in position 0:
# invalid start byte
# Employee text operation completed.
