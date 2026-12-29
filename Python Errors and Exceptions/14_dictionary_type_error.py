# Business Purpose: Look up a product using a product identifier.
# Error Explained: TypeError occurs when an unhashable list is used as a key.

products = {"P101": "Laptop"}
product_id = ["P101"]

try:
    product_name = products[product_id]
except TypeError as error:
    print("Error:", error)
    print("Use a text or number as the product ID.")
else:
    print("Product:", product_name)
finally:
    print("Product lookup completed.")

# Expected Output:
# Error: unhashable type: 'list'
# Use a text or number as the product ID.
# Product lookup completed.
