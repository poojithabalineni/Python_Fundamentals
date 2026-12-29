# Business Purpose: Verify that an order quantity is positive.
# Error Explained: AssertionError occurs when an assert condition is false.

quantity = -2

try:
    assert quantity > 0, "Quantity must be greater than zero"
except AssertionError as error:
    print("Error:", error)
else:
    print("Quantity accepted:", quantity)
finally:
    print("Order validation completed.")

# Expected Output:
# Error: Quantity must be greater than zero
# Order validation completed.
