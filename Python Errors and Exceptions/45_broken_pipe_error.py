# Business Purpose: Send delivery status data to a disconnected service.
# Error Explained: BrokenPipeError occurs when output is written to a closed pipe or socket.

try:
    raise BrokenPipeError("Delivery service closed the connection")
except BrokenPipeError as error:
    print("Error:", error)
    print("Reconnect and resend the delivery status.")
else:
    print("Delivery status sent.")
finally:
    print("Delivery status operation completed.")

# Expected Output:
# Error: Delivery service closed the connection
# Reconnect and resend the delivery status.
# Delivery status operation completed.
