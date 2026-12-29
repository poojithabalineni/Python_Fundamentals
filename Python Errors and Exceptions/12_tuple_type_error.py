# Business Purpose: Read a department name using a valid position.
# Error Explained: TypeError occurs when the tuple index is the wrong type.

departments = ("Sales", "HR", "Finance")
position = "first"

try:
    department = departments[position]
except TypeError as error:
    print("Error:", error)
    print("Department position must be a whole number.")
else:
    print("Department:", department)
finally:
    print("Department lookup completed.")

# Expected Output:
# Error: tuple indices must be integers or slices, not str
# Department position must be a whole number.
# Department lookup completed.
