# Business Purpose: Open an employee records file for payroll.
# Error Explained: FileNotFoundError occurs when the requested file does not exist.

file_name = "missing_employee_records.txt"

try:
    employee_file = open(file_name, "r")
except FileNotFoundError as error:
    print("Error:", error)
    print("Check the file name or create the employee records file.")
else:
    print("File opened:", employee_file.name)
    employee_file.close()
finally:
    print("Payroll file operation completed.")

# Expected Output:
# Error: [Errno 2] No such file or directory: 'missing_employee_records.txt'
# Check the file name or create the employee records file.
# Payroll file operation completed.
