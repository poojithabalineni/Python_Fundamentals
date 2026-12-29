# Business Purpose: Process a payment API connection failure.
# Error Explained: ConnectionError is raised when a network connection fails.
# Specific connection exceptions inherit from ConnectionError.

try:
    raise ConnectionError("Payment server could not be reached")
except ConnectionError as error:
    print("Error:", error)
    print("Check the network and retry the payment.")
else:
    print("Payment connected.")
finally:
    print("Payment connection operation completed.")

# Expected Output:
# Error: Payment server could not be reached
# Check the network and retry the payment.
# Payment connection operation completed.
