# Business Purpose: Add a product position to an order.
# Error Explained: TypeError occurs when a list index is not an integer or slice.

inventory = ["Laptop", "Mouse", "Keyboard"]
position = "first"

try:
    selected_product = inventory[position]
except TypeError as error:
    print("Error:", error)
    print("Use a number such as 0 or 1 for the product position.")
else:
    print("Selected product:", selected_product)
finally:
    print("Product selection completed.")

# Expected Output:
# Error: list indices must be integers or slices, not str
# Use a number such as 0 or 1 for the product position.
# Product selection completed.
