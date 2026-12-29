# Business Purpose: Stop an order operation after an invalid application state.
# Error Explained: RuntimeError occurs for an application problem not covered by another exception.

order_status = "Cancelled"

try:
    if order_status == "Cancelled":
        raise RuntimeError("Cannot ship a cancelled order")
except RuntimeError as error:
    print("Error:", error)
    print("Update the order status before shipping.")
else:
    print("Order shipped.")
finally:
    print("Shipping operation completed.")

# Expected Output:
# Error: Cannot ship a cancelled order
# Update the order status before shipping.
# Shipping operation completed.
