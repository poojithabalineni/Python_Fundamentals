# Business Purpose: Require each payment provider to implement payment processing.
# Error Explained: NotImplementedError indicates a required method is not implemented.

class PaymentProvider:
    def process_payment(self, amount):
        raise NotImplementedError("Payment processing must be implemented")

provider = PaymentProvider()

try:
    provider.process_payment(500)
except NotImplementedError as error:
    print("Error:", error)
else:
    print("Payment processed.")
finally:
    print("Payment operation completed.")

# Expected Output:
# Error: Payment processing must be implemented
# Payment operation completed.
