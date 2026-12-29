# Business Purpose: Select a product from an inventory list.
# Error Explained: IndexError occurs when a list position does not exist.

inventory = ["Laptop", "Mouse", "Keyboard"]

try:
    selected_product = inventory[5]
    print("Selected product:", selected_product)
except IndexError as error:
    print("Error:", error)
    print("Please select a product from the available inventory.")
else:
    print("Product selection completed.")
finally:
    print("Inventory operation completed.")

# Expected Output:
# Error: list index out of range
# Please select a product from the available inventory.
# Inventory operation completed.
