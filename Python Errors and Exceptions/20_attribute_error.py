# Business Purpose: Send an order update using a customer object.
# Error Explained: AttributeError occurs when an object has no requested attribute.

customer_id = 101

try:
    notification = customer_id.send_notification()
except AttributeError as error:
    print("Error:", error)
    print("Customer notifications require a customer object.")
else:
    print("Notification:", notification)
finally:
    print("Notification operation completed.")

# Expected Output:
# Error: 'int' object has no attribute 'send_notification'
# Customer notifications require a customer object.
# Notification operation completed.
