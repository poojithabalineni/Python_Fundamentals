# Business Purpose: Convert an entered order quantity.
# Error Explained: TypeError occurs when the value has an incompatible type.

quantities = [5]

try:
    quantity = int(quantities)
except TypeError as error:
    print("Error:", error)
    print("Enter one quantity, not a list.")
else:
    print("Quantity:", quantity)
finally:
    print("Quantity validation completed.")

# Expected Output:
# Error: int() argument must be a string, a bytes-like object or a real number, not 'list'
# Enter one quantity, not a list.
# Quantity validation completed.
