# Business Purpose: Export a product name using the ASCII format.
# Error Explained: UnicodeEncodeError occurs when text cannot fit an encoding.

product_name = "Tea \u00a3"

try:
    encoded_name = product_name.encode("ascii")
except UnicodeEncodeError as error:
    print("Error:", error)
    print("Use UTF-8 or remove unsupported characters.")
else:
    print("Encoded product name:", encoded_name)
finally:
    print("Product export completed.")

# Expected Output:
# Error: 'ascii' codec can't encode character '\xa3' in position 4
# Use UTF-8 or remove unsupported characters.
# Product export completed.
