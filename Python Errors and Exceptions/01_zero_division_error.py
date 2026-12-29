# Business Purpose: Calculate an employee's salary for each working day.
# Error Explained: ZeroDivisionError occurs when a number is divided by zero.

monthly_salary = 50000
working_days = 0

try:
    daily_salary = monthly_salary / working_days
except ZeroDivisionError as error:
    print("Error:", error)
    print("Working days must be greater than zero.")
else:
    print("Daily salary:", daily_salary)
finally:
    print("Salary calculation completed.")

# Expected Output:
# Error: division by zero
# Working days must be greater than zero.
# Salary calculation completed.
