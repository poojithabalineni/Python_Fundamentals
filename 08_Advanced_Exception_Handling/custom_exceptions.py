# Custom exception classes for clearer domain-specific errors.


class InsufficientBalanceError(Exception):
    """Raised when an account does not have enough money."""


class InvalidProductError(LookupError):
    """Raised when a product is not available in the catalog."""


def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Withdrawal amount must be positive")
    if amount > balance:
        raise InsufficientBalanceError(
            "Cannot withdraw " + str(amount) + "; balance is " + str(balance)
        )
    return balance - amount


def find_product(catalog, product_name):
    if product_name not in catalog:
        raise InvalidProductError("Product '" + product_name + "' is unavailable")
    return catalog[product_name]


try:
    print("Balance after withdrawal:", withdraw(300, 50))
    print("Balance after withdrawal:", withdraw(300, 500))
except InsufficientBalanceError as error:
    print("Banking error:", error)
except ValueError as error:
    print("Input error:", error)

try:
    print("Tea price:", find_product({"tea": 2.5}, "tea"))
    print("Rice price:", find_product({"tea": 2.5}, "rice"))
except InvalidProductError as error:
    print("Shopping error:", error)

# Expected output:
# Balance after withdrawal: 250
# Banking error: Cannot withdraw 500; balance is 300
# Tea price: 2.5
# Shopping error: Product 'rice' is unavailable
