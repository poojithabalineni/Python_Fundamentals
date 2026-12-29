# Business Purpose: Explain lookup parent exception classes.
# Error Explained: LookupError is a parent of KeyError and IndexError.

inventory = ["Laptop", "Mouse"]

try:
    selected_product = inventory[5]
except LookupError as error:
    print("Error:", error)
    print("A lookup position or key was not found.")
else:
    print("Selected product:", selected_product)
finally:
    print("Inventory lookup completed.")

# Expected Output:
# Error: list index out of range
# A lookup position or key was not found.
# Inventory lookup completed.
