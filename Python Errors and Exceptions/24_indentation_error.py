# Business Purpose: Explain indentation in a delivery status check.
# Error Explained: IndentationError occurs when statements are not aligned in a block.

# Invalid source example:
# if delivery_status == "Shipped":
# print("Tracking available")

# Corrected executable example:
delivery_status = "Shipped"

if delivery_status == "Shipped":
    print("Tracking available")

# Expected Output:
# Tracking available
