# Advanced else and finally use, including success and error paths.


def calculate_discount(price_text, percent_text):
    """Use else only for successful work and finally for every outcome."""
    try:
        price = float(price_text)
        percent = float(percent_text)
        discount = price * percent / 100
        final_price = price - discount
    except (ValueError, TypeError):
        print("Price and discount must be numeric.")
    except ZeroDivisionError:
        print("This calculation cannot divide by zero.")
    else:
        # The else block runs only when no exception is raised.
        print("Discount:", discount)
        print("Final price:", final_price)
    finally:
        # This cleanup-style message runs after success or a handled error.
        print("Calculation attempt complete.")


calculate_discount("100", "20")
calculate_discount("unknown", "20")

# Expected output:
# Discount: 20.0
# Final price: 80.0
# Calculation attempt complete.
# Price and discount must be numeric.
# Calculation attempt complete.


def process_transaction(balance, amount):
    """Show that finally is useful for closing a transaction check."""
    try:
        if amount > balance:
            raise ValueError("Insufficient balance")
        print("Transaction approved:", balance - amount)
    except ValueError as error:
        print("Transaction rejected:", error)
    else:
        print("Transaction recorded.")
    finally:
        print("Transaction check ended.")


process_transaction(300, 50)
process_transaction(300, 500)

# Expected output:
# Transaction approved: 250
# Transaction recorded.
# Transaction check ended.
# Transaction rejected: Insufficient balance
# Transaction check ended.
