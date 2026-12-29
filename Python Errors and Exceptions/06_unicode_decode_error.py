# Business Purpose: Read an employee record stored as UTF-8 text.
# Error Explained: UnicodeDecodeError occurs when bytes are not valid UTF-8 text.

raw_data = b"\xff"

try:
    employee_name = raw_data.decode("utf-8")
except UnicodeDecodeError as error:
    print("Error: The employee record contains invalid text encoding.")
else:
    print("Employee name:", employee_name)
finally:
    print("Employee record read completed.")

# Expected Output:
# Error: The employee record contains invalid text encoding.
# Employee record read completed.
